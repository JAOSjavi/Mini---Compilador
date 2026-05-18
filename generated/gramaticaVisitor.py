# Generated from C:\Users\Javier\Desktop\Mini - Compilador\gramatica.g4 by ANTLR 4.9.2
from antlr4 import *
if __name__ is not None and "." in __name__:
    from .gramaticaParser import gramaticaParser
else:
    from gramaticaParser import gramaticaParser

# This class defines a complete generic visitor for a parse tree produced by gramaticaParser.

class gramaticaVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by gramaticaParser#program.
    def visitProgram(self, ctx:gramaticaParser.ProgramContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#statement.
    def visitStatement(self, ctx:gramaticaParser.StatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#luzDecl.
    def visitLuzDecl(self, ctx:gramaticaParser.LuzDeclContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#sensorDecl.
    def visitSensorDecl(self, ctx:gramaticaParser.SensorDeclContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#sensorDeclInit.
    def visitSensorDeclInit(self, ctx:gramaticaParser.SensorDeclInitContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#whenRule.
    def visitWhenRule(self, ctx:gramaticaParser.WhenRuleContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#orCondition.
    def visitOrCondition(self, ctx:gramaticaParser.OrConditionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#simpleCondition.
    def visitSimpleCondition(self, ctx:gramaticaParser.SimpleConditionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#andCondition.
    def visitAndCondition(self, ctx:gramaticaParser.AndConditionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#parenCondition.
    def visitParenCondition(self, ctx:gramaticaParser.ParenConditionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#actionBlock.
    def visitActionBlock(self, ctx:gramaticaParser.ActionBlockContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#encenderAction.
    def visitEncenderAction(self, ctx:gramaticaParser.EncenderActionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#apagarAction.
    def visitApagarAction(self, ctx:gramaticaParser.ApagarActionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#esperarAction.
    def visitEsperarAction(self, ctx:gramaticaParser.EsperarActionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#ajustarAction.
    def visitAjustarAction(self, ctx:gramaticaParser.AjustarActionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#printAction.
    def visitPrintAction(self, ctx:gramaticaParser.PrintActionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#ltComp.
    def visitLtComp(self, ctx:gramaticaParser.LtCompContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#gtComp.
    def visitGtComp(self, ctx:gramaticaParser.GtCompContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#eqComp.
    def visitEqComp(self, ctx:gramaticaParser.EqCompContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#lteComp.
    def visitLteComp(self, ctx:gramaticaParser.LteCompContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#gteComp.
    def visitGteComp(self, ctx:gramaticaParser.GteCompContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#neqComp.
    def visitNeqComp(self, ctx:gramaticaParser.NeqCompContext):
        return self.visitChildren(ctx)



del gramaticaParser