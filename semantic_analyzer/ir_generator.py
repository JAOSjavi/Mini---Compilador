from compiler.ast_nodes import (
    AdjustAction,
    AndCondition,
    DeviceAction,
    DeviceDecl,
    OrCondition,
    PrintAction,
    Rule,
    SimpleCondition,
    WaitAction,
)


class IRGenerator:
    """Genera código intermedio (IR/TAC) a partir del AST."""

    def generate(self, program) -> list:
        ir = []
        for stmt in program.statements:
            if isinstance(stmt, DeviceDecl):
                ir.append(("DECLARE", stmt.kind, stmt.name, stmt.initial_value))
            elif isinstance(stmt, Rule):
                cond_str = self._condition_to_str(stmt.condition)
                ir.append(("RULE_START", cond_str))
                for action in stmt.actions:
                    if isinstance(action, DeviceAction):
                        ir.append(("ACT", action.action, action.target))
                    elif isinstance(action, WaitAction):
                        ir.append(("WAIT", action.seconds))
                    elif isinstance(action, AdjustAction):
                        ir.append(("ADJUST", action.target, action.percentage))
                    elif isinstance(action, PrintAction):
                        ir.append(("PRINT", action.message))
                ir.append(("RULE_END",))
        return ir

    # ── Traducción de condiciones a expresión Python ─────────
    def _condition_to_str(self, cond) -> str:
        if isinstance(cond, SimpleCondition):
            return f"{cond.sensor} {cond.comparator} {cond.value}"
        if isinstance(cond, AndCondition):
            return (
                f"({self._condition_to_str(cond.left)})"
                f" and "
                f"({self._condition_to_str(cond.right)})"
            )
        if isinstance(cond, OrCondition):
            return (
                f"({self._condition_to_str(cond.left)})"
                f" or "
                f"({self._condition_to_str(cond.right)})"
            )
        raise TypeError(f"Condición desconocida: {type(cond)}")
