# Generated from C:\Users\Javier\Desktop\Mini - Compilador\gramatica.g4 by ANTLR 4.9.2
from antlr4 import *
if __name__ is not None and "." in __name__:
    from .gramaticaParser import gramaticaParser
else:
    from gramaticaParser import gramaticaParser

# This class defines a complete listener for a parse tree produced by gramaticaParser.
class gramaticaListener(ParseTreeListener):

    # Enter a parse tree produced by gramaticaParser#program.
    def enterProgram(self, ctx:gramaticaParser.ProgramContext):
        pass

    # Exit a parse tree produced by gramaticaParser#program.
    def exitProgram(self, ctx:gramaticaParser.ProgramContext):
        pass


    # Enter a parse tree produced by gramaticaParser#statement.
    def enterStatement(self, ctx:gramaticaParser.StatementContext):
        pass

    # Exit a parse tree produced by gramaticaParser#statement.
    def exitStatement(self, ctx:gramaticaParser.StatementContext):
        pass


    # Enter a parse tree produced by gramaticaParser#luzDecl.
    def enterLuzDecl(self, ctx:gramaticaParser.LuzDeclContext):
        pass

    # Exit a parse tree produced by gramaticaParser#luzDecl.
    def exitLuzDecl(self, ctx:gramaticaParser.LuzDeclContext):
        pass


    # Enter a parse tree produced by gramaticaParser#sensorDecl.
    def enterSensorDecl(self, ctx:gramaticaParser.SensorDeclContext):
        pass

    # Exit a parse tree produced by gramaticaParser#sensorDecl.
    def exitSensorDecl(self, ctx:gramaticaParser.SensorDeclContext):
        pass


    # Enter a parse tree produced by gramaticaParser#sensorDeclInit.
    def enterSensorDeclInit(self, ctx:gramaticaParser.SensorDeclInitContext):
        pass

    # Exit a parse tree produced by gramaticaParser#sensorDeclInit.
    def exitSensorDeclInit(self, ctx:gramaticaParser.SensorDeclInitContext):
        pass


    # Enter a parse tree produced by gramaticaParser#whenRule.
    def enterWhenRule(self, ctx:gramaticaParser.WhenRuleContext):
        pass

    # Exit a parse tree produced by gramaticaParser#whenRule.
    def exitWhenRule(self, ctx:gramaticaParser.WhenRuleContext):
        pass


    # Enter a parse tree produced by gramaticaParser#orCondition.
    def enterOrCondition(self, ctx:gramaticaParser.OrConditionContext):
        pass

    # Exit a parse tree produced by gramaticaParser#orCondition.
    def exitOrCondition(self, ctx:gramaticaParser.OrConditionContext):
        pass


    # Enter a parse tree produced by gramaticaParser#simpleCondition.
    def enterSimpleCondition(self, ctx:gramaticaParser.SimpleConditionContext):
        pass

    # Exit a parse tree produced by gramaticaParser#simpleCondition.
    def exitSimpleCondition(self, ctx:gramaticaParser.SimpleConditionContext):
        pass


    # Enter a parse tree produced by gramaticaParser#andCondition.
    def enterAndCondition(self, ctx:gramaticaParser.AndConditionContext):
        pass

    # Exit a parse tree produced by gramaticaParser#andCondition.
    def exitAndCondition(self, ctx:gramaticaParser.AndConditionContext):
        pass


    # Enter a parse tree produced by gramaticaParser#parenCondition.
    def enterParenCondition(self, ctx:gramaticaParser.ParenConditionContext):
        pass

    # Exit a parse tree produced by gramaticaParser#parenCondition.
    def exitParenCondition(self, ctx:gramaticaParser.ParenConditionContext):
        pass


    # Enter a parse tree produced by gramaticaParser#actionBlock.
    def enterActionBlock(self, ctx:gramaticaParser.ActionBlockContext):
        pass

    # Exit a parse tree produced by gramaticaParser#actionBlock.
    def exitActionBlock(self, ctx:gramaticaParser.ActionBlockContext):
        pass


    # Enter a parse tree produced by gramaticaParser#encenderAction.
    def enterEncenderAction(self, ctx:gramaticaParser.EncenderActionContext):
        pass

    # Exit a parse tree produced by gramaticaParser#encenderAction.
    def exitEncenderAction(self, ctx:gramaticaParser.EncenderActionContext):
        pass


    # Enter a parse tree produced by gramaticaParser#apagarAction.
    def enterApagarAction(self, ctx:gramaticaParser.ApagarActionContext):
        pass

    # Exit a parse tree produced by gramaticaParser#apagarAction.
    def exitApagarAction(self, ctx:gramaticaParser.ApagarActionContext):
        pass


    # Enter a parse tree produced by gramaticaParser#esperarAction.
    def enterEsperarAction(self, ctx:gramaticaParser.EsperarActionContext):
        pass

    # Exit a parse tree produced by gramaticaParser#esperarAction.
    def exitEsperarAction(self, ctx:gramaticaParser.EsperarActionContext):
        pass


    # Enter a parse tree produced by gramaticaParser#ajustarAction.
    def enterAjustarAction(self, ctx:gramaticaParser.AjustarActionContext):
        pass

    # Exit a parse tree produced by gramaticaParser#ajustarAction.
    def exitAjustarAction(self, ctx:gramaticaParser.AjustarActionContext):
        pass


    # Enter a parse tree produced by gramaticaParser#printAction.
    def enterPrintAction(self, ctx:gramaticaParser.PrintActionContext):
        pass

    # Exit a parse tree produced by gramaticaParser#printAction.
    def exitPrintAction(self, ctx:gramaticaParser.PrintActionContext):
        pass


    # Enter a parse tree produced by gramaticaParser#ltComp.
    def enterLtComp(self, ctx:gramaticaParser.LtCompContext):
        pass

    # Exit a parse tree produced by gramaticaParser#ltComp.
    def exitLtComp(self, ctx:gramaticaParser.LtCompContext):
        pass


    # Enter a parse tree produced by gramaticaParser#gtComp.
    def enterGtComp(self, ctx:gramaticaParser.GtCompContext):
        pass

    # Exit a parse tree produced by gramaticaParser#gtComp.
    def exitGtComp(self, ctx:gramaticaParser.GtCompContext):
        pass


    # Enter a parse tree produced by gramaticaParser#eqComp.
    def enterEqComp(self, ctx:gramaticaParser.EqCompContext):
        pass

    # Exit a parse tree produced by gramaticaParser#eqComp.
    def exitEqComp(self, ctx:gramaticaParser.EqCompContext):
        pass


    # Enter a parse tree produced by gramaticaParser#lteComp.
    def enterLteComp(self, ctx:gramaticaParser.LteCompContext):
        pass

    # Exit a parse tree produced by gramaticaParser#lteComp.
    def exitLteComp(self, ctx:gramaticaParser.LteCompContext):
        pass


    # Enter a parse tree produced by gramaticaParser#gteComp.
    def enterGteComp(self, ctx:gramaticaParser.GteCompContext):
        pass

    # Exit a parse tree produced by gramaticaParser#gteComp.
    def exitGteComp(self, ctx:gramaticaParser.GteCompContext):
        pass


    # Enter a parse tree produced by gramaticaParser#neqComp.
    def enterNeqComp(self, ctx:gramaticaParser.NeqCompContext):
        pass

    # Exit a parse tree produced by gramaticaParser#neqComp.
    def exitNeqComp(self, ctx:gramaticaParser.NeqCompContext):
        pass



del gramaticaParser