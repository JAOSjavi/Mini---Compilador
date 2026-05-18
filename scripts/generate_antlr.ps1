$ErrorActionPreference = "Stop"

$ROOT = Split-Path $PSScriptRoot -Parent
$GRAMMAR = Join-Path $ROOT "gramatica.g4"
$OUTPUT = Join-Path $ROOT "generated"
$JAR = "C:\Users\Javier\.antigravity\extensions\mike-lischke.vscode-antlr4-2.3.1-universal\antlr\antlr-4.9.2-complete.jar"

if (-not (Test-Path $GRAMMAR)) {
    Write-Error "No existe el archivo de gramatica: $GRAMMAR"
    exit 1
}

if (-not (Test-Path $JAR)) {
    Write-Error "JAR de ANTLR4 no encontrado en: $JAR"
    exit 1
}

if (-not (Test-Path $OUTPUT)) {
    New-Item -ItemType Directory -Path $OUTPUT | Out-Null
}

Write-Host "Generando archivos ANTLR4 Python..."
java -jar "$JAR" -Dlanguage=Python3 -visitor -listener -o "$OUTPUT" "$GRAMMAR"

if ($LASTEXITCODE -eq 0) {
    Write-Host "OK: archivos generados en $OUTPUT"
}
else {
    Write-Error "Error al generar archivos ANTLR4 (codigo $LASTEXITCODE)."
    exit 1
}
