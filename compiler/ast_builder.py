from generated.gramaticaVisitor import gramaticaVisitor

from compiler.ast_nodes import (
    AdjustAction,
    AndCondition,
    DeviceAction,
    DeviceDecl,
    OrCondition,
    PrintAction,
    Program,
    Rule,
    SimpleCondition,
    WaitAction,
)

#Aqui se aplica el patron Visitor
class ASTBuilder(gramaticaVisitor):
    """Construye el AST desde el árbol de parseo ANTLR4."""

    # ── Programa ────────────────────────────────────────────
    def visitProgram(self, ctx):
        statements = [self.visit(s) for s in ctx.statement()]
        return Program(statements=statements)

    def visitStatement(self, ctx):
        if ctx.deviceDecl():
            return self.visit(ctx.deviceDecl())
        return self.visit(ctx.ruleStmt())

    # ── Declaraciones ───────────────────────────────────────
    def visitLuzDecl(self, ctx):
        return DeviceDecl(kind="luz", name=ctx.ID().getText())

    def visitSensorDecl(self, ctx):
        return DeviceDecl(kind="sensor", name=ctx.ID().getText())

    def visitSensorDeclInit(self, ctx):
        return DeviceDecl(kind="sensor", name=ctx.ID().getText(), initial_value=ctx.NUMBER().getText())

    # ── Regla cuando ────────────────────────────────────────
    def visitWhenRule(self, ctx):
        condition = self.visit(ctx.condition())
        actions = self.visit(ctx.actionBlock())
        return Rule(condition=condition, actions=actions)

    # ── Condiciones ─────────────────────────────────────────
    def visitSimpleCondition(self, ctx):
        return SimpleCondition(
            sensor=ctx.ID().getText(),
            comparator=self.visit(ctx.comparator()),
            value=ctx.NUMBER().getText(),
        )

    def visitAndCondition(self, ctx):
        return AndCondition(
            left=self.visit(ctx.condition(0)),
            right=self.visit(ctx.condition(1)),
        )

    def visitOrCondition(self, ctx):
        return OrCondition(
            left=self.visit(ctx.condition(0)),
            right=self.visit(ctx.condition(1)),
        )

    def visitParenCondition(self, ctx):
        return self.visit(ctx.condition(0))

    # ── Bloque de acciones ──────────────────────────────────
    def visitActionBlock(self, ctx):
        return [self.visit(a) for a in ctx.action()]

    # ── Acciones individuales ───────────────────────────────
    def visitEncenderAction(self, ctx):
        return DeviceAction(action="encender", target=ctx.ID().getText())

    def visitApagarAction(self, ctx):
        return DeviceAction(action="apagar", target=ctx.ID().getText())

    def visitEsperarAction(self, ctx):
        return WaitAction(seconds=ctx.NUMBER().getText())

    def visitAjustarAction(self, ctx):
        return AdjustAction(target=ctx.ID().getText(), percentage=ctx.NUMBER().getText())

    def visitPrintAction(self, ctx):
        return PrintAction(message=ctx.STRING().getText())

    # ── Comparadores ────────────────────────────────────────
    def visitLtComp(self, ctx):  return "<"
    def visitGtComp(self, ctx):  return ">"
    def visitEqComp(self, ctx):  return "=="
    def visitLteComp(self, ctx): return "<="
    def visitGteComp(self, ctx): return ">="
    def visitNeqComp(self, ctx): return "!="
