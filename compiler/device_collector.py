from antlr4 import ParseTreeWalker
from generated.gramaticaListener import gramaticaListener


class DeviceCollector(gramaticaListener):
    """
    Listener de primer paso: recorre el árbol de parseo reactivamente
    y recolecta todos los dispositivos declarados (luz y sensor).

    ANTLR controla el recorrido y llama a enterXxx / exitXxx
    automáticamente — no es necesario invocar visit() manualmente.
    """

    def __init__(self):
        self.devices: list[tuple[str, str]] = []

    # ANTLR llama este método al ENTRAR a una declaración 'luz'
    def enterLuzDecl(self, ctx):
        self.devices.append(("luz", ctx.ID().getText()))

    # ANTLR llama este método al ENTRAR a una declaración 'sensor' sin valor
    def enterSensorDecl(self, ctx):
        self.devices.append(("sensor", ctx.ID().getText()))

    # ANTLR llama este método al ENTRAR a una declaración 'sensor' con valor inicial
    def enterSensorDeclInit(self, ctx):
        self.devices.append(("sensor", ctx.ID().getText()))


def collect_devices(tree) -> list[tuple[str, str]]:
    """Ejecuta el Listener sobre el árbol de parseo y devuelve los dispositivos."""
    collector = DeviceCollector()
    ParseTreeWalker.DEFAULT.walk(collector, tree)
    return collector.devices
