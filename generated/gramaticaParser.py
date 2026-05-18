# Generated from C:\Users\Javier\Desktop\Mini - Compilador\gramatica.g4 by ANTLR 4.9.2
# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO


def serializedATN():
    with StringIO() as buf:
        buf.write("\3\u608b\ua72a\u8133\ub9ed\u417c\u3be7\u7786\u5964\3 ")
        buf.write("l\4\2\t\2\4\3\t\3\4\4\t\4\4\5\t\5\4\6\t\6\4\7\t\7\4\b")
        buf.write("\t\b\4\t\t\t\3\2\6\2\24\n\2\r\2\16\2\25\3\2\3\2\3\3\3")
        buf.write("\3\5\3\34\n\3\3\4\3\4\3\4\3\4\3\4\3\4\3\4\3\4\3\4\3\4")
        buf.write("\3\4\5\4)\n\4\3\5\3\5\3\5\3\5\3\5\3\6\3\6\3\6\3\6\3\6")
        buf.write("\3\6\3\6\3\6\3\6\5\69\n\6\3\6\3\6\3\6\3\6\3\6\3\6\7\6")
        buf.write("A\n\6\f\6\16\6D\13\6\3\7\6\7G\n\7\r\7\16\7H\3\b\3\b\3")
        buf.write("\b\3\b\3\b\3\b\3\b\3\b\3\b\3\b\3\b\3\b\3\b\3\b\3\b\3\b")
        buf.write("\3\b\3\b\3\b\3\b\3\b\5\b`\n\b\5\bb\n\b\3\t\3\t\3\t\3\t")
        buf.write("\3\t\3\t\5\tj\n\t\3\t\2\3\n\n\2\4\6\b\n\f\16\20\2\2\2")
        buf.write("u\2\23\3\2\2\2\4\33\3\2\2\2\6(\3\2\2\2\b*\3\2\2\2\n8\3")
        buf.write("\2\2\2\fF\3\2\2\2\16a\3\2\2\2\20i\3\2\2\2\22\24\5\4\3")
        buf.write("\2\23\22\3\2\2\2\24\25\3\2\2\2\25\23\3\2\2\2\25\26\3\2")
        buf.write("\2\2\26\27\3\2\2\2\27\30\7\2\2\3\30\3\3\2\2\2\31\34\5")
        buf.write("\6\4\2\32\34\5\b\5\2\33\31\3\2\2\2\33\32\3\2\2\2\34\5")
        buf.write("\3\2\2\2\35\36\7\6\2\2\36\37\7\35\2\2\37)\7\31\2\2 !\7")
        buf.write("\7\2\2!\"\7\35\2\2\")\7\31\2\2#$\7\7\2\2$%\7\35\2\2%&")
        buf.write("\7\30\2\2&\'\7\33\2\2\')\7\31\2\2(\35\3\2\2\2( \3\2\2")
        buf.write("\2(#\3\2\2\2)\7\3\2\2\2*+\7\b\2\2+,\5\n\6\2,-\7\32\2\2")
        buf.write("-.\5\f\7\2.\t\3\2\2\2/\60\b\6\1\2\60\61\7\35\2\2\61\62")
        buf.write("\5\20\t\2\62\63\7\33\2\2\639\3\2\2\2\64\65\7\3\2\2\65")
        buf.write("\66\5\n\6\2\66\67\7\4\2\2\679\3\2\2\28/\3\2\2\28\64\3")
        buf.write("\2\2\29B\3\2\2\2:;\f\6\2\2;<\7\20\2\2<A\5\n\6\7=>\f\5")
        buf.write("\2\2>?\7\21\2\2?A\5\n\6\6@:\3\2\2\2@=\3\2\2\2AD\3\2\2")
        buf.write("\2B@\3\2\2\2BC\3\2\2\2C\13\3\2\2\2DB\3\2\2\2EG\5\16\b")
        buf.write("\2FE\3\2\2\2GH\3\2\2\2HF\3\2\2\2HI\3\2\2\2I\r\3\2\2\2")
        buf.write("JK\7\t\2\2KL\7\35\2\2Lb\7\31\2\2MN\7\n\2\2NO\7\35\2\2")
        buf.write("Ob\7\31\2\2PQ\7\13\2\2QR\7\33\2\2RS\7\5\2\2Sb\7\31\2\2")
        buf.write("TU\7\f\2\2UV\7\35\2\2VW\7\16\2\2WX\7\33\2\2XY\7\17\2\2")
        buf.write("Yb\7\31\2\2Z[\7\r\2\2[\\\7\3\2\2\\]\7\34\2\2]_\7\4\2\2")
        buf.write("^`\7\31\2\2_^\3\2\2\2_`\3\2\2\2`b\3\2\2\2aJ\3\2\2\2aM")
        buf.write("\3\2\2\2aP\3\2\2\2aT\3\2\2\2aZ\3\2\2\2b\17\3\2\2\2cj\7")
        buf.write("\25\2\2dj\7\26\2\2ej\7\27\2\2fj\7\22\2\2gj\7\23\2\2hj")
        buf.write("\7\24\2\2ic\3\2\2\2id\3\2\2\2ie\3\2\2\2if\3\2\2\2ig\3")
        buf.write("\2\2\2ih\3\2\2\2j\21\3\2\2\2\f\25\33(8@BH_ai")
        return buf.getvalue()


class gramaticaParser ( Parser ):

    grammarFileName = "gramatica.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'('", "')'", "'s'", "'luz'", "'sensor'", 
                     "'cuando'", "'encender'", "'apagar'", "'esperar'", 
                     "'ajustar'", "'print'", "'a'", "'%'", "'y'", "'o'", 
                     "'<='", "'>='", "'!='", "'<'", "'>'", "'=='", "'='", 
                     "';'", "':'" ]

    symbolicNames = [ "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "LUZ", "SENSOR", "CUANDO", "ENCENDER", "APAGAR", "ESPERAR", 
                      "AJUSTAR", "PRINT", "A", "PORCENTAJE", "AND", "OR", 
                      "LTE", "GTE", "NEQ", "LT", "GT", "EQ", "ASSIGN", "SEMI", 
                      "COLON", "NUMBER", "STRING", "ID", "WS", "COMMENT", 
                      "BLOCK_COMMENT" ]

    RULE_program = 0
    RULE_statement = 1
    RULE_deviceDecl = 2
    RULE_ruleStmt = 3
    RULE_condition = 4
    RULE_actionBlock = 5
    RULE_action = 6
    RULE_comparator = 7

    ruleNames =  [ "program", "statement", "deviceDecl", "ruleStmt", "condition", 
                   "actionBlock", "action", "comparator" ]

    EOF = Token.EOF
    T__0=1
    T__1=2
    T__2=3
    LUZ=4
    SENSOR=5
    CUANDO=6
    ENCENDER=7
    APAGAR=8
    ESPERAR=9
    AJUSTAR=10
    PRINT=11
    A=12
    PORCENTAJE=13
    AND=14
    OR=15
    LTE=16
    GTE=17
    NEQ=18
    LT=19
    GT=20
    EQ=21
    ASSIGN=22
    SEMI=23
    COLON=24
    NUMBER=25
    STRING=26
    ID=27
    WS=28
    COMMENT=29
    BLOCK_COMMENT=30

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.9.2")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class ProgramContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def EOF(self):
            return self.getToken(gramaticaParser.EOF, 0)

        def statement(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(gramaticaParser.StatementContext)
            else:
                return self.getTypedRuleContext(gramaticaParser.StatementContext,i)


        def getRuleIndex(self):
            return gramaticaParser.RULE_program

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterProgram" ):
                listener.enterProgram(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitProgram" ):
                listener.exitProgram(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitProgram" ):
                return visitor.visitProgram(self)
            else:
                return visitor.visitChildren(self)




    def program(self):

        localctx = gramaticaParser.ProgramContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_program)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 17 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 16
                self.statement()
                self.state = 19 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if not ((((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << gramaticaParser.LUZ) | (1 << gramaticaParser.SENSOR) | (1 << gramaticaParser.CUANDO))) != 0)):
                    break

            self.state = 21
            self.match(gramaticaParser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class StatementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def deviceDecl(self):
            return self.getTypedRuleContext(gramaticaParser.DeviceDeclContext,0)


        def ruleStmt(self):
            return self.getTypedRuleContext(gramaticaParser.RuleStmtContext,0)


        def getRuleIndex(self):
            return gramaticaParser.RULE_statement

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterStatement" ):
                listener.enterStatement(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitStatement" ):
                listener.exitStatement(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitStatement" ):
                return visitor.visitStatement(self)
            else:
                return visitor.visitChildren(self)




    def statement(self):

        localctx = gramaticaParser.StatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_statement)
        try:
            self.state = 25
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [gramaticaParser.LUZ, gramaticaParser.SENSOR]:
                self.enterOuterAlt(localctx, 1)
                self.state = 23
                self.deviceDecl()
                pass
            elif token in [gramaticaParser.CUANDO]:
                self.enterOuterAlt(localctx, 2)
                self.state = 24
                self.ruleStmt()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class DeviceDeclContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return gramaticaParser.RULE_deviceDecl

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class LuzDeclContext(DeviceDeclContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a gramaticaParser.DeviceDeclContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def LUZ(self):
            return self.getToken(gramaticaParser.LUZ, 0)
        def ID(self):
            return self.getToken(gramaticaParser.ID, 0)
        def SEMI(self):
            return self.getToken(gramaticaParser.SEMI, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterLuzDecl" ):
                listener.enterLuzDecl(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitLuzDecl" ):
                listener.exitLuzDecl(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLuzDecl" ):
                return visitor.visitLuzDecl(self)
            else:
                return visitor.visitChildren(self)


    class SensorDeclContext(DeviceDeclContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a gramaticaParser.DeviceDeclContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def SENSOR(self):
            return self.getToken(gramaticaParser.SENSOR, 0)
        def ID(self):
            return self.getToken(gramaticaParser.ID, 0)
        def SEMI(self):
            return self.getToken(gramaticaParser.SEMI, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterSensorDecl" ):
                listener.enterSensorDecl(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitSensorDecl" ):
                listener.exitSensorDecl(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSensorDecl" ):
                return visitor.visitSensorDecl(self)
            else:
                return visitor.visitChildren(self)


    class SensorDeclInitContext(DeviceDeclContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a gramaticaParser.DeviceDeclContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def SENSOR(self):
            return self.getToken(gramaticaParser.SENSOR, 0)
        def ID(self):
            return self.getToken(gramaticaParser.ID, 0)
        def ASSIGN(self):
            return self.getToken(gramaticaParser.ASSIGN, 0)
        def NUMBER(self):
            return self.getToken(gramaticaParser.NUMBER, 0)
        def SEMI(self):
            return self.getToken(gramaticaParser.SEMI, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterSensorDeclInit" ):
                listener.enterSensorDeclInit(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitSensorDeclInit" ):
                listener.exitSensorDeclInit(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSensorDeclInit" ):
                return visitor.visitSensorDeclInit(self)
            else:
                return visitor.visitChildren(self)



    def deviceDecl(self):

        localctx = gramaticaParser.DeviceDeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_deviceDecl)
        try:
            self.state = 38
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,2,self._ctx)
            if la_ == 1:
                localctx = gramaticaParser.LuzDeclContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 27
                self.match(gramaticaParser.LUZ)
                self.state = 28
                self.match(gramaticaParser.ID)
                self.state = 29
                self.match(gramaticaParser.SEMI)
                pass

            elif la_ == 2:
                localctx = gramaticaParser.SensorDeclContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 30
                self.match(gramaticaParser.SENSOR)
                self.state = 31
                self.match(gramaticaParser.ID)
                self.state = 32
                self.match(gramaticaParser.SEMI)
                pass

            elif la_ == 3:
                localctx = gramaticaParser.SensorDeclInitContext(self, localctx)
                self.enterOuterAlt(localctx, 3)
                self.state = 33
                self.match(gramaticaParser.SENSOR)
                self.state = 34
                self.match(gramaticaParser.ID)
                self.state = 35
                self.match(gramaticaParser.ASSIGN)
                self.state = 36
                self.match(gramaticaParser.NUMBER)
                self.state = 37
                self.match(gramaticaParser.SEMI)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class RuleStmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return gramaticaParser.RULE_ruleStmt

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class WhenRuleContext(RuleStmtContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a gramaticaParser.RuleStmtContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def CUANDO(self):
            return self.getToken(gramaticaParser.CUANDO, 0)
        def condition(self):
            return self.getTypedRuleContext(gramaticaParser.ConditionContext,0)

        def COLON(self):
            return self.getToken(gramaticaParser.COLON, 0)
        def actionBlock(self):
            return self.getTypedRuleContext(gramaticaParser.ActionBlockContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterWhenRule" ):
                listener.enterWhenRule(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitWhenRule" ):
                listener.exitWhenRule(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitWhenRule" ):
                return visitor.visitWhenRule(self)
            else:
                return visitor.visitChildren(self)



    def ruleStmt(self):

        localctx = gramaticaParser.RuleStmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_ruleStmt)
        try:
            localctx = gramaticaParser.WhenRuleContext(self, localctx)
            self.enterOuterAlt(localctx, 1)
            self.state = 40
            self.match(gramaticaParser.CUANDO)
            self.state = 41
            self.condition(0)
            self.state = 42
            self.match(gramaticaParser.COLON)
            self.state = 43
            self.actionBlock()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ConditionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return gramaticaParser.RULE_condition

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)


    class OrConditionContext(ConditionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a gramaticaParser.ConditionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def condition(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(gramaticaParser.ConditionContext)
            else:
                return self.getTypedRuleContext(gramaticaParser.ConditionContext,i)

        def OR(self):
            return self.getToken(gramaticaParser.OR, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterOrCondition" ):
                listener.enterOrCondition(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitOrCondition" ):
                listener.exitOrCondition(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitOrCondition" ):
                return visitor.visitOrCondition(self)
            else:
                return visitor.visitChildren(self)


    class SimpleConditionContext(ConditionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a gramaticaParser.ConditionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ID(self):
            return self.getToken(gramaticaParser.ID, 0)
        def comparator(self):
            return self.getTypedRuleContext(gramaticaParser.ComparatorContext,0)

        def NUMBER(self):
            return self.getToken(gramaticaParser.NUMBER, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterSimpleCondition" ):
                listener.enterSimpleCondition(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitSimpleCondition" ):
                listener.exitSimpleCondition(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSimpleCondition" ):
                return visitor.visitSimpleCondition(self)
            else:
                return visitor.visitChildren(self)


    class AndConditionContext(ConditionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a gramaticaParser.ConditionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def condition(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(gramaticaParser.ConditionContext)
            else:
                return self.getTypedRuleContext(gramaticaParser.ConditionContext,i)

        def AND(self):
            return self.getToken(gramaticaParser.AND, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterAndCondition" ):
                listener.enterAndCondition(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitAndCondition" ):
                listener.exitAndCondition(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAndCondition" ):
                return visitor.visitAndCondition(self)
            else:
                return visitor.visitChildren(self)


    class ParenConditionContext(ConditionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a gramaticaParser.ConditionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def condition(self):
            return self.getTypedRuleContext(gramaticaParser.ConditionContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterParenCondition" ):
                listener.enterParenCondition(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitParenCondition" ):
                listener.exitParenCondition(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitParenCondition" ):
                return visitor.visitParenCondition(self)
            else:
                return visitor.visitChildren(self)



    def condition(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = gramaticaParser.ConditionContext(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 8
        self.enterRecursionRule(localctx, 8, self.RULE_condition, _p)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 54
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [gramaticaParser.ID]:
                localctx = gramaticaParser.SimpleConditionContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx

                self.state = 46
                self.match(gramaticaParser.ID)
                self.state = 47
                self.comparator()
                self.state = 48
                self.match(gramaticaParser.NUMBER)
                pass
            elif token in [gramaticaParser.T__0]:
                localctx = gramaticaParser.ParenConditionContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 50
                self.match(gramaticaParser.T__0)
                self.state = 51
                self.condition(0)
                self.state = 52
                self.match(gramaticaParser.T__1)
                pass
            else:
                raise NoViableAltException(self)

            self._ctx.stop = self._input.LT(-1)
            self.state = 64
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,5,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    self.state = 62
                    self._errHandler.sync(self)
                    la_ = self._interp.adaptivePredict(self._input,4,self._ctx)
                    if la_ == 1:
                        localctx = gramaticaParser.AndConditionContext(self, gramaticaParser.ConditionContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_condition)
                        self.state = 56
                        if not self.precpred(self._ctx, 4):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 4)")
                        self.state = 57
                        self.match(gramaticaParser.AND)
                        self.state = 58
                        self.condition(5)
                        pass

                    elif la_ == 2:
                        localctx = gramaticaParser.OrConditionContext(self, gramaticaParser.ConditionContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_condition)
                        self.state = 59
                        if not self.precpred(self._ctx, 3):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 3)")
                        self.state = 60
                        self.match(gramaticaParser.OR)
                        self.state = 61
                        self.condition(4)
                        pass

             
                self.state = 66
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,5,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx


    class ActionBlockContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def action(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(gramaticaParser.ActionContext)
            else:
                return self.getTypedRuleContext(gramaticaParser.ActionContext,i)


        def getRuleIndex(self):
            return gramaticaParser.RULE_actionBlock

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterActionBlock" ):
                listener.enterActionBlock(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitActionBlock" ):
                listener.exitActionBlock(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitActionBlock" ):
                return visitor.visitActionBlock(self)
            else:
                return visitor.visitChildren(self)




    def actionBlock(self):

        localctx = gramaticaParser.ActionBlockContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_actionBlock)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 68 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 67
                self.action()
                self.state = 70 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if not ((((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << gramaticaParser.ENCENDER) | (1 << gramaticaParser.APAGAR) | (1 << gramaticaParser.ESPERAR) | (1 << gramaticaParser.AJUSTAR) | (1 << gramaticaParser.PRINT))) != 0)):
                    break

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ActionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return gramaticaParser.RULE_action

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class EncenderActionContext(ActionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a gramaticaParser.ActionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ENCENDER(self):
            return self.getToken(gramaticaParser.ENCENDER, 0)
        def ID(self):
            return self.getToken(gramaticaParser.ID, 0)
        def SEMI(self):
            return self.getToken(gramaticaParser.SEMI, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterEncenderAction" ):
                listener.enterEncenderAction(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitEncenderAction" ):
                listener.exitEncenderAction(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitEncenderAction" ):
                return visitor.visitEncenderAction(self)
            else:
                return visitor.visitChildren(self)


    class AjustarActionContext(ActionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a gramaticaParser.ActionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def AJUSTAR(self):
            return self.getToken(gramaticaParser.AJUSTAR, 0)
        def ID(self):
            return self.getToken(gramaticaParser.ID, 0)
        def A(self):
            return self.getToken(gramaticaParser.A, 0)
        def NUMBER(self):
            return self.getToken(gramaticaParser.NUMBER, 0)
        def PORCENTAJE(self):
            return self.getToken(gramaticaParser.PORCENTAJE, 0)
        def SEMI(self):
            return self.getToken(gramaticaParser.SEMI, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterAjustarAction" ):
                listener.enterAjustarAction(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitAjustarAction" ):
                listener.exitAjustarAction(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAjustarAction" ):
                return visitor.visitAjustarAction(self)
            else:
                return visitor.visitChildren(self)


    class EsperarActionContext(ActionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a gramaticaParser.ActionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ESPERAR(self):
            return self.getToken(gramaticaParser.ESPERAR, 0)
        def NUMBER(self):
            return self.getToken(gramaticaParser.NUMBER, 0)
        def SEMI(self):
            return self.getToken(gramaticaParser.SEMI, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterEsperarAction" ):
                listener.enterEsperarAction(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitEsperarAction" ):
                listener.exitEsperarAction(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitEsperarAction" ):
                return visitor.visitEsperarAction(self)
            else:
                return visitor.visitChildren(self)


    class ApagarActionContext(ActionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a gramaticaParser.ActionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def APAGAR(self):
            return self.getToken(gramaticaParser.APAGAR, 0)
        def ID(self):
            return self.getToken(gramaticaParser.ID, 0)
        def SEMI(self):
            return self.getToken(gramaticaParser.SEMI, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterApagarAction" ):
                listener.enterApagarAction(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitApagarAction" ):
                listener.exitApagarAction(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitApagarAction" ):
                return visitor.visitApagarAction(self)
            else:
                return visitor.visitChildren(self)


    class PrintActionContext(ActionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a gramaticaParser.ActionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def PRINT(self):
            return self.getToken(gramaticaParser.PRINT, 0)
        def STRING(self):
            return self.getToken(gramaticaParser.STRING, 0)
        def SEMI(self):
            return self.getToken(gramaticaParser.SEMI, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterPrintAction" ):
                listener.enterPrintAction(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitPrintAction" ):
                listener.exitPrintAction(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPrintAction" ):
                return visitor.visitPrintAction(self)
            else:
                return visitor.visitChildren(self)



    def action(self):

        localctx = gramaticaParser.ActionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_action)
        self._la = 0 # Token type
        try:
            self.state = 95
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [gramaticaParser.ENCENDER]:
                localctx = gramaticaParser.EncenderActionContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 72
                self.match(gramaticaParser.ENCENDER)
                self.state = 73
                self.match(gramaticaParser.ID)
                self.state = 74
                self.match(gramaticaParser.SEMI)
                pass
            elif token in [gramaticaParser.APAGAR]:
                localctx = gramaticaParser.ApagarActionContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 75
                self.match(gramaticaParser.APAGAR)
                self.state = 76
                self.match(gramaticaParser.ID)
                self.state = 77
                self.match(gramaticaParser.SEMI)
                pass
            elif token in [gramaticaParser.ESPERAR]:
                localctx = gramaticaParser.EsperarActionContext(self, localctx)
                self.enterOuterAlt(localctx, 3)
                self.state = 78
                self.match(gramaticaParser.ESPERAR)
                self.state = 79
                self.match(gramaticaParser.NUMBER)
                self.state = 80
                self.match(gramaticaParser.T__2)
                self.state = 81
                self.match(gramaticaParser.SEMI)
                pass
            elif token in [gramaticaParser.AJUSTAR]:
                localctx = gramaticaParser.AjustarActionContext(self, localctx)
                self.enterOuterAlt(localctx, 4)
                self.state = 82
                self.match(gramaticaParser.AJUSTAR)
                self.state = 83
                self.match(gramaticaParser.ID)
                self.state = 84
                self.match(gramaticaParser.A)
                self.state = 85
                self.match(gramaticaParser.NUMBER)
                self.state = 86
                self.match(gramaticaParser.PORCENTAJE)
                self.state = 87
                self.match(gramaticaParser.SEMI)
                pass
            elif token in [gramaticaParser.PRINT]:
                localctx = gramaticaParser.PrintActionContext(self, localctx)
                self.enterOuterAlt(localctx, 5)
                self.state = 88
                self.match(gramaticaParser.PRINT)
                self.state = 89
                self.match(gramaticaParser.T__0)
                self.state = 90
                self.match(gramaticaParser.STRING)
                self.state = 91
                self.match(gramaticaParser.T__1)
                self.state = 93
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==gramaticaParser.SEMI:
                    self.state = 92
                    self.match(gramaticaParser.SEMI)


                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ComparatorContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return gramaticaParser.RULE_comparator

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class GteCompContext(ComparatorContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a gramaticaParser.ComparatorContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def GTE(self):
            return self.getToken(gramaticaParser.GTE, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterGteComp" ):
                listener.enterGteComp(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitGteComp" ):
                listener.exitGteComp(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitGteComp" ):
                return visitor.visitGteComp(self)
            else:
                return visitor.visitChildren(self)


    class NeqCompContext(ComparatorContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a gramaticaParser.ComparatorContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def NEQ(self):
            return self.getToken(gramaticaParser.NEQ, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterNeqComp" ):
                listener.enterNeqComp(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitNeqComp" ):
                listener.exitNeqComp(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitNeqComp" ):
                return visitor.visitNeqComp(self)
            else:
                return visitor.visitChildren(self)


    class LtCompContext(ComparatorContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a gramaticaParser.ComparatorContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def LT(self):
            return self.getToken(gramaticaParser.LT, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterLtComp" ):
                listener.enterLtComp(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitLtComp" ):
                listener.exitLtComp(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLtComp" ):
                return visitor.visitLtComp(self)
            else:
                return visitor.visitChildren(self)


    class GtCompContext(ComparatorContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a gramaticaParser.ComparatorContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def GT(self):
            return self.getToken(gramaticaParser.GT, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterGtComp" ):
                listener.enterGtComp(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitGtComp" ):
                listener.exitGtComp(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitGtComp" ):
                return visitor.visitGtComp(self)
            else:
                return visitor.visitChildren(self)


    class EqCompContext(ComparatorContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a gramaticaParser.ComparatorContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def EQ(self):
            return self.getToken(gramaticaParser.EQ, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterEqComp" ):
                listener.enterEqComp(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitEqComp" ):
                listener.exitEqComp(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitEqComp" ):
                return visitor.visitEqComp(self)
            else:
                return visitor.visitChildren(self)


    class LteCompContext(ComparatorContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a gramaticaParser.ComparatorContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def LTE(self):
            return self.getToken(gramaticaParser.LTE, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterLteComp" ):
                listener.enterLteComp(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitLteComp" ):
                listener.exitLteComp(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLteComp" ):
                return visitor.visitLteComp(self)
            else:
                return visitor.visitChildren(self)



    def comparator(self):

        localctx = gramaticaParser.ComparatorContext(self, self._ctx, self.state)
        self.enterRule(localctx, 14, self.RULE_comparator)
        try:
            self.state = 103
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [gramaticaParser.LT]:
                localctx = gramaticaParser.LtCompContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 97
                self.match(gramaticaParser.LT)
                pass
            elif token in [gramaticaParser.GT]:
                localctx = gramaticaParser.GtCompContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 98
                self.match(gramaticaParser.GT)
                pass
            elif token in [gramaticaParser.EQ]:
                localctx = gramaticaParser.EqCompContext(self, localctx)
                self.enterOuterAlt(localctx, 3)
                self.state = 99
                self.match(gramaticaParser.EQ)
                pass
            elif token in [gramaticaParser.LTE]:
                localctx = gramaticaParser.LteCompContext(self, localctx)
                self.enterOuterAlt(localctx, 4)
                self.state = 100
                self.match(gramaticaParser.LTE)
                pass
            elif token in [gramaticaParser.GTE]:
                localctx = gramaticaParser.GteCompContext(self, localctx)
                self.enterOuterAlt(localctx, 5)
                self.state = 101
                self.match(gramaticaParser.GTE)
                pass
            elif token in [gramaticaParser.NEQ]:
                localctx = gramaticaParser.NeqCompContext(self, localctx)
                self.enterOuterAlt(localctx, 6)
                self.state = 102
                self.match(gramaticaParser.NEQ)
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx



    def sempred(self, localctx:RuleContext, ruleIndex:int, predIndex:int):
        if self._predicates == None:
            self._predicates = dict()
        self._predicates[4] = self.condition_sempred
        pred = self._predicates.get(ruleIndex, None)
        if pred is None:
            raise Exception("No predicate with index:" + str(ruleIndex))
        else:
            return pred(localctx, predIndex)

    def condition_sempred(self, localctx:ConditionContext, predIndex:int):
            if predIndex == 0:
                return self.precpred(self._ctx, 4)
         

            if predIndex == 1:
                return self.precpred(self._ctx, 3)
         




