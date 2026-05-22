class PythonGenerator:
    """Traduce el IR/TAC a un script Python ejecutable."""

    def generate(self, ir: list) -> str:
        uses_sleep = any(instr[0] == "WAIT" for instr in ir)

        lines = []
        if uses_sleep:
            lines += ["import time", ""]

        # ── Inicialización de variables ────────────────────────
        declared_lights:   set[str] = set()
        declared_sensors:  set[str] = set()
        adjusted_lights:   set[str] = set()   # luces con acción 'ajustar'

        # Pre-scan para saber qué luces tendrán brillo ajustable
        for instr in ir:
            if instr[0] == "ADJUST":
                adjusted_lights.add(instr[1])

        # Declaraciones
        for instr in ir:
            if instr[0] != "DECLARE":
                continue
            kind, name = instr[1], instr[2]
            init_val = instr[3] if len(instr) > 3 and instr[3] is not None else None
            if kind == "sensor" and name not in declared_sensors:
                declared_sensors.add(name)
                val = init_val if init_val is not None else "0"
                lines.append(f"{name} = {val}         # sensor: valor inicial")
            elif kind == "luz" and name not in declared_lights:
                declared_lights.add(name)
                lines.append(f"{name} = False      # luz: apagada por defecto")
                if name in adjusted_lights:
                    lines.append(f"{name}_brillo = 100  # brillo inicial al 100%")

        if declared_lights or declared_sensors:
            lines.append("")

        # ── Reglas ────────────────────────────────────────────
        idx = 0
        while idx < len(ir):
            instr = ir[idx]
            op = instr[0]

            if op == "DECLARE":
                idx += 1
                continue

            if op == "RULE_START":
                _, cond_str = instr
                lines.append(f"if {cond_str}:")
                lines.append(f'    print("[regla activa] condicion: {cond_str}")')
                idx += 1
                while idx < len(ir) and ir[idx][0] != "RULE_END":
                    inner = ir[idx]
                    if inner[0] == "ACT":
                        _, action, target = inner
                        py_val = "True" if action == "encender" else "False"
                        estado = "ON" if action == "encender" else "OFF"
                        lines.append(f"    {target} = {py_val}")
                        lines.append(f'    print("[{action}] {target} -> {estado}")')
                    elif inner[0] == "WAIT":
                        _, secs = inner
                        lines.append(f'    print("[esperar] {secs}s...")')
                        lines.append(f"    time.sleep({secs})")
                    elif inner[0] == "ADJUST":
                        _, target, pct = inner
                        lines.append(f"    {target}_brillo = {pct}")
                        lines.append(f'    print("[ajustar] {target} -> {pct}%")')
                    elif inner[0] == "PRINT":
                        _, msg = inner
                        lines.append(f"    print({msg})")
                    idx += 1
                # blank line after rule block
                lines.append("")
                idx += 1  # skip RULE_END
                continue

            idx += 1

        # strip trailing blank lines and add final newline
        while lines and lines[-1] == "":
            lines.pop()
        return "\n".join(lines) + "\n"
