# Generated from C:\Users\Javier\Desktop\Mini - Compilador\gramatica.g4 by ANTLR 4.9.2
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
    from typing import TextIO
else:
    from typing.io import TextIO



def serializedATN():
    with StringIO() as buf:
        buf.write("\3\u608b\ua72a\u8133\ub9ed\u417c\u3be7\u7786\u5964\2 ")
        buf.write("\u00d8\b\1\4\2\t\2\4\3\t\3\4\4\t\4\4\5\t\5\4\6\t\6\4\7")
        buf.write("\t\7\4\b\t\b\4\t\t\t\4\n\t\n\4\13\t\13\4\f\t\f\4\r\t\r")
        buf.write("\4\16\t\16\4\17\t\17\4\20\t\20\4\21\t\21\4\22\t\22\4\23")
        buf.write("\t\23\4\24\t\24\4\25\t\25\4\26\t\26\4\27\t\27\4\30\t\30")
        buf.write("\4\31\t\31\4\32\t\32\4\33\t\33\4\34\t\34\4\35\t\35\4\36")
        buf.write("\t\36\4\37\t\37\3\2\3\2\3\3\3\3\3\4\3\4\3\5\3\5\3\5\3")
        buf.write("\5\3\6\3\6\3\6\3\6\3\6\3\6\3\6\3\7\3\7\3\7\3\7\3\7\3\7")
        buf.write("\3\7\3\b\3\b\3\b\3\b\3\b\3\b\3\b\3\b\3\b\3\t\3\t\3\t\3")
        buf.write("\t\3\t\3\t\3\t\3\n\3\n\3\n\3\n\3\n\3\n\3\n\3\n\3\13\3")
        buf.write("\13\3\13\3\13\3\13\3\13\3\13\3\13\3\f\3\f\3\f\3\f\3\f")
        buf.write("\3\f\3\r\3\r\3\16\3\16\3\17\3\17\3\20\3\20\3\21\3\21\3")
        buf.write("\21\3\22\3\22\3\22\3\23\3\23\3\23\3\24\3\24\3\25\3\25")
        buf.write("\3\26\3\26\3\26\3\27\3\27\3\30\3\30\3\31\3\31\3\32\6\32")
        buf.write("\u009d\n\32\r\32\16\32\u009e\3\32\3\32\6\32\u00a3\n\32")
        buf.write("\r\32\16\32\u00a4\5\32\u00a7\n\32\3\33\3\33\7\33\u00ab")
        buf.write("\n\33\f\33\16\33\u00ae\13\33\3\33\3\33\3\34\3\34\7\34")
        buf.write("\u00b4\n\34\f\34\16\34\u00b7\13\34\3\35\6\35\u00ba\n\35")
        buf.write("\r\35\16\35\u00bb\3\35\3\35\3\36\3\36\3\36\3\36\7\36\u00c4")
        buf.write("\n\36\f\36\16\36\u00c7\13\36\3\36\3\36\3\37\3\37\3\37")
        buf.write("\3\37\7\37\u00cf\n\37\f\37\16\37\u00d2\13\37\3\37\3\37")
        buf.write("\3\37\3\37\3\37\3\u00d0\2 \3\3\5\4\7\5\t\6\13\7\r\b\17")
        buf.write("\t\21\n\23\13\25\f\27\r\31\16\33\17\35\20\37\21!\22#\23")
        buf.write("%\24\'\25)\26+\27-\30/\31\61\32\63\33\65\34\67\359\36")
        buf.write(";\37= \3\2\b\3\2\62;\5\2\f\f\17\17$$\5\2C\\aac|\6\2\62")
        buf.write(";C\\aac|\5\2\13\f\17\17\"\"\4\2\f\f\17\17\2\u00df\2\3")
        buf.write("\3\2\2\2\2\5\3\2\2\2\2\7\3\2\2\2\2\t\3\2\2\2\2\13\3\2")
        buf.write("\2\2\2\r\3\2\2\2\2\17\3\2\2\2\2\21\3\2\2\2\2\23\3\2\2")
        buf.write("\2\2\25\3\2\2\2\2\27\3\2\2\2\2\31\3\2\2\2\2\33\3\2\2\2")
        buf.write("\2\35\3\2\2\2\2\37\3\2\2\2\2!\3\2\2\2\2#\3\2\2\2\2%\3")
        buf.write("\2\2\2\2\'\3\2\2\2\2)\3\2\2\2\2+\3\2\2\2\2-\3\2\2\2\2")
        buf.write("/\3\2\2\2\2\61\3\2\2\2\2\63\3\2\2\2\2\65\3\2\2\2\2\67")
        buf.write("\3\2\2\2\29\3\2\2\2\2;\3\2\2\2\2=\3\2\2\2\3?\3\2\2\2\5")
        buf.write("A\3\2\2\2\7C\3\2\2\2\tE\3\2\2\2\13I\3\2\2\2\rP\3\2\2\2")
        buf.write("\17W\3\2\2\2\21`\3\2\2\2\23g\3\2\2\2\25o\3\2\2\2\27w\3")
        buf.write("\2\2\2\31}\3\2\2\2\33\177\3\2\2\2\35\u0081\3\2\2\2\37")
        buf.write("\u0083\3\2\2\2!\u0085\3\2\2\2#\u0088\3\2\2\2%\u008b\3")
        buf.write("\2\2\2\'\u008e\3\2\2\2)\u0090\3\2\2\2+\u0092\3\2\2\2-")
        buf.write("\u0095\3\2\2\2/\u0097\3\2\2\2\61\u0099\3\2\2\2\63\u009c")
        buf.write("\3\2\2\2\65\u00a8\3\2\2\2\67\u00b1\3\2\2\29\u00b9\3\2")
        buf.write("\2\2;\u00bf\3\2\2\2=\u00ca\3\2\2\2?@\7*\2\2@\4\3\2\2\2")
        buf.write("AB\7+\2\2B\6\3\2\2\2CD\7u\2\2D\b\3\2\2\2EF\7n\2\2FG\7")
        buf.write("w\2\2GH\7|\2\2H\n\3\2\2\2IJ\7u\2\2JK\7g\2\2KL\7p\2\2L")
        buf.write("M\7u\2\2MN\7q\2\2NO\7t\2\2O\f\3\2\2\2PQ\7e\2\2QR\7w\2")
        buf.write("\2RS\7c\2\2ST\7p\2\2TU\7f\2\2UV\7q\2\2V\16\3\2\2\2WX\7")
        buf.write("g\2\2XY\7p\2\2YZ\7e\2\2Z[\7g\2\2[\\\7p\2\2\\]\7f\2\2]")
        buf.write("^\7g\2\2^_\7t\2\2_\20\3\2\2\2`a\7c\2\2ab\7r\2\2bc\7c\2")
        buf.write("\2cd\7i\2\2de\7c\2\2ef\7t\2\2f\22\3\2\2\2gh\7g\2\2hi\7")
        buf.write("u\2\2ij\7r\2\2jk\7g\2\2kl\7t\2\2lm\7c\2\2mn\7t\2\2n\24")
        buf.write("\3\2\2\2op\7c\2\2pq\7l\2\2qr\7w\2\2rs\7u\2\2st\7v\2\2")
        buf.write("tu\7c\2\2uv\7t\2\2v\26\3\2\2\2wx\7r\2\2xy\7t\2\2yz\7k")
        buf.write("\2\2z{\7p\2\2{|\7v\2\2|\30\3\2\2\2}~\7c\2\2~\32\3\2\2")
        buf.write("\2\177\u0080\7\'\2\2\u0080\34\3\2\2\2\u0081\u0082\7{\2")
        buf.write("\2\u0082\36\3\2\2\2\u0083\u0084\7q\2\2\u0084 \3\2\2\2")
        buf.write("\u0085\u0086\7>\2\2\u0086\u0087\7?\2\2\u0087\"\3\2\2\2")
        buf.write("\u0088\u0089\7@\2\2\u0089\u008a\7?\2\2\u008a$\3\2\2\2")
        buf.write("\u008b\u008c\7#\2\2\u008c\u008d\7?\2\2\u008d&\3\2\2\2")
        buf.write("\u008e\u008f\7>\2\2\u008f(\3\2\2\2\u0090\u0091\7@\2\2")
        buf.write("\u0091*\3\2\2\2\u0092\u0093\7?\2\2\u0093\u0094\7?\2\2")
        buf.write("\u0094,\3\2\2\2\u0095\u0096\7?\2\2\u0096.\3\2\2\2\u0097")
        buf.write("\u0098\7=\2\2\u0098\60\3\2\2\2\u0099\u009a\7<\2\2\u009a")
        buf.write("\62\3\2\2\2\u009b\u009d\t\2\2\2\u009c\u009b\3\2\2\2\u009d")
        buf.write("\u009e\3\2\2\2\u009e\u009c\3\2\2\2\u009e\u009f\3\2\2\2")
        buf.write("\u009f\u00a6\3\2\2\2\u00a0\u00a2\7\60\2\2\u00a1\u00a3")
        buf.write("\t\2\2\2\u00a2\u00a1\3\2\2\2\u00a3\u00a4\3\2\2\2\u00a4")
        buf.write("\u00a2\3\2\2\2\u00a4\u00a5\3\2\2\2\u00a5\u00a7\3\2\2\2")
        buf.write("\u00a6\u00a0\3\2\2\2\u00a6\u00a7\3\2\2\2\u00a7\64\3\2")
        buf.write("\2\2\u00a8\u00ac\7$\2\2\u00a9\u00ab\n\3\2\2\u00aa\u00a9")
        buf.write("\3\2\2\2\u00ab\u00ae\3\2\2\2\u00ac\u00aa\3\2\2\2\u00ac")
        buf.write("\u00ad\3\2\2\2\u00ad\u00af\3\2\2\2\u00ae\u00ac\3\2\2\2")
        buf.write("\u00af\u00b0\7$\2\2\u00b0\66\3\2\2\2\u00b1\u00b5\t\4\2")
        buf.write("\2\u00b2\u00b4\t\5\2\2\u00b3\u00b2\3\2\2\2\u00b4\u00b7")
        buf.write("\3\2\2\2\u00b5\u00b3\3\2\2\2\u00b5\u00b6\3\2\2\2\u00b6")
        buf.write("8\3\2\2\2\u00b7\u00b5\3\2\2\2\u00b8\u00ba\t\6\2\2\u00b9")
        buf.write("\u00b8\3\2\2\2\u00ba\u00bb\3\2\2\2\u00bb\u00b9\3\2\2\2")
        buf.write("\u00bb\u00bc\3\2\2\2\u00bc\u00bd\3\2\2\2\u00bd\u00be\b")
        buf.write("\35\2\2\u00be:\3\2\2\2\u00bf\u00c0\7\61\2\2\u00c0\u00c1")
        buf.write("\7\61\2\2\u00c1\u00c5\3\2\2\2\u00c2\u00c4\n\7\2\2\u00c3")
        buf.write("\u00c2\3\2\2\2\u00c4\u00c7\3\2\2\2\u00c5\u00c3\3\2\2\2")
        buf.write("\u00c5\u00c6\3\2\2\2\u00c6\u00c8\3\2\2\2\u00c7\u00c5\3")
        buf.write("\2\2\2\u00c8\u00c9\b\36\2\2\u00c9<\3\2\2\2\u00ca\u00cb")
        buf.write("\7\61\2\2\u00cb\u00cc\7,\2\2\u00cc\u00d0\3\2\2\2\u00cd")
        buf.write("\u00cf\13\2\2\2\u00ce\u00cd\3\2\2\2\u00cf\u00d2\3\2\2")
        buf.write("\2\u00d0\u00d1\3\2\2\2\u00d0\u00ce\3\2\2\2\u00d1\u00d3")
        buf.write("\3\2\2\2\u00d2\u00d0\3\2\2\2\u00d3\u00d4\7,\2\2\u00d4")
        buf.write("\u00d5\7\61\2\2\u00d5\u00d6\3\2\2\2\u00d6\u00d7\b\37\2")
        buf.write("\2\u00d7>\3\2\2\2\13\2\u009e\u00a4\u00a6\u00ac\u00b5\u00bb")
        buf.write("\u00c5\u00d0\3\b\2\2")
        return buf.getvalue()


class gramaticaLexer(Lexer):

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    T__0 = 1
    T__1 = 2
    T__2 = 3
    LUZ = 4
    SENSOR = 5
    CUANDO = 6
    ENCENDER = 7
    APAGAR = 8
    ESPERAR = 9
    AJUSTAR = 10
    PRINT = 11
    A = 12
    PORCENTAJE = 13
    AND = 14
    OR = 15
    LTE = 16
    GTE = 17
    NEQ = 18
    LT = 19
    GT = 20
    EQ = 21
    ASSIGN = 22
    SEMI = 23
    COLON = 24
    NUMBER = 25
    STRING = 26
    ID = 27
    WS = 28
    COMMENT = 29
    BLOCK_COMMENT = 30

    channelNames = [ u"DEFAULT_TOKEN_CHANNEL", u"HIDDEN" ]

    modeNames = [ "DEFAULT_MODE" ]

    literalNames = [ "<INVALID>",
            "'('", "')'", "'s'", "'luz'", "'sensor'", "'cuando'", "'encender'", 
            "'apagar'", "'esperar'", "'ajustar'", "'print'", "'a'", "'%'", 
            "'y'", "'o'", "'<='", "'>='", "'!='", "'<'", "'>'", "'=='", 
            "'='", "';'", "':'" ]

    symbolicNames = [ "<INVALID>",
            "LUZ", "SENSOR", "CUANDO", "ENCENDER", "APAGAR", "ESPERAR", 
            "AJUSTAR", "PRINT", "A", "PORCENTAJE", "AND", "OR", "LTE", "GTE", 
            "NEQ", "LT", "GT", "EQ", "ASSIGN", "SEMI", "COLON", "NUMBER", 
            "STRING", "ID", "WS", "COMMENT", "BLOCK_COMMENT" ]

    ruleNames = [ "T__0", "T__1", "T__2", "LUZ", "SENSOR", "CUANDO", "ENCENDER", 
                  "APAGAR", "ESPERAR", "AJUSTAR", "PRINT", "A", "PORCENTAJE", 
                  "AND", "OR", "LTE", "GTE", "NEQ", "LT", "GT", "EQ", "ASSIGN", 
                  "SEMI", "COLON", "NUMBER", "STRING", "ID", "WS", "COMMENT", 
                  "BLOCK_COMMENT" ]

    grammarFileName = "gramatica.g4"

    def __init__(self, input=None, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.9.2")
        self._interp = LexerATNSimulator(self, self.atn, self.decisionsToDFA, PredictionContextCache())
        self._actions = None
        self._predicates = None


