"""
run_tests.py — Bateria automatizada de pruebas
Ejecuta todos los casos validos e invalidos y reporta resultados.
"""
import subprocess
import sys
from pathlib import Path


ROOT        = Path(__file__).resolve().parent
VALID_DIR   = ROOT / "tests" / "valid"
INVALID_DIR = ROOT / "tests" / "invalid"


def run_case(path: Path, should_pass: bool) -> tuple[bool, str, str]:
    result = subprocess.run(
        [sys.executable, str(ROOT / "main.py"), str(path)],
        capture_output=True,
        encoding="utf-8",
        errors="replace",
    )
    passed = (result.returncode == 0) == should_pass
    return passed, result.stdout.strip(), result.stderr.strip()


def run_suite(directory: Path, should_pass: bool) -> list:
    files = sorted(directory.glob("*.txt"))
    results = []
    for fp in files:
        ok, out, err = run_case(fp, should_pass)
        results.append((fp.name, ok, out, err))
    return results


def print_report(title: str, results: list) -> int:
    failures = 0
    print(f"\n== {title} ==")
    for name, ok, out, err in results:
        tag = "OK" if ok else "FAIL"
        print(f"  [{tag}] {name}")
        if not ok:
            failures += 1
            combined = out or err
            if combined:
                # Mostrar solo la primera linea del error para mayor legibilidad
                first_line = combined.splitlines()[0] if combined else ""
                print(f"         {first_line}")
    return failures


def main():
    print("Ejecutando bateria de pruebas del compilador domotico...")

    valid_results   = run_suite(VALID_DIR,   should_pass=True)
    invalid_results = run_suite(INVALID_DIR, should_pass=False)

    fails  = print_report("VALIDOS  (deben compilar sin error)", valid_results)
    fails += print_report("INVALIDOS (deben detectar error)", invalid_results)

    total = len(valid_results) + len(invalid_results)
    ok    = total - fails
    print(f"\nResultado: {ok}/{total} correctos")
    print("TODO CORRECTO" if fails == 0 else f"HAY {fails} FALLA(S)")
    sys.exit(0 if fails == 0 else 1)


if __name__ == "__main__":
    main()
