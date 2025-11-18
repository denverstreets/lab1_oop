# Generated from Spreadsheet.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .SpreadsheetParser import SpreadsheetParser
else:
    from SpreadsheetParser import SpreadsheetParser

# This class defines a complete listener for a parse tree produced by SpreadsheetParser.
class SpreadsheetListener(ParseTreeListener):

    # Enter a parse tree produced by SpreadsheetParser#prog.
    def enterProg(self, ctx:SpreadsheetParser.ProgContext):
        pass

    # Exit a parse tree produced by SpreadsheetParser#prog.
    def exitProg(self, ctx:SpreadsheetParser.ProgContext):
        pass


    # Enter a parse tree produced by SpreadsheetParser#stat.
    def enterStat(self, ctx:SpreadsheetParser.StatContext):
        pass

    # Exit a parse tree produced by SpreadsheetParser#stat.
    def exitStat(self, ctx:SpreadsheetParser.StatContext):
        pass


    # Enter a parse tree produced by SpreadsheetParser#assign.
    def enterAssign(self, ctx:SpreadsheetParser.AssignContext):
        pass

    # Exit a parse tree produced by SpreadsheetParser#assign.
    def exitAssign(self, ctx:SpreadsheetParser.AssignContext):
        pass


    # Enter a parse tree produced by SpreadsheetParser#PowerExpr.
    def enterPowerExpr(self, ctx:SpreadsheetParser.PowerExprContext):
        pass

    # Exit a parse tree produced by SpreadsheetParser#PowerExpr.
    def exitPowerExpr(self, ctx:SpreadsheetParser.PowerExprContext):
        pass


    # Enter a parse tree produced by SpreadsheetParser#MulDivExpr.
    def enterMulDivExpr(self, ctx:SpreadsheetParser.MulDivExprContext):
        pass

    # Exit a parse tree produced by SpreadsheetParser#MulDivExpr.
    def exitMulDivExpr(self, ctx:SpreadsheetParser.MulDivExprContext):
        pass


    # Enter a parse tree produced by SpreadsheetParser#Number.
    def enterNumber(self, ctx:SpreadsheetParser.NumberContext):
        pass

    # Exit a parse tree produced by SpreadsheetParser#Number.
    def exitNumber(self, ctx:SpreadsheetParser.NumberContext):
        pass


    # Enter a parse tree produced by SpreadsheetParser#CompareExpr.
    def enterCompareExpr(self, ctx:SpreadsheetParser.CompareExprContext):
        pass

    # Exit a parse tree produced by SpreadsheetParser#CompareExpr.
    def exitCompareExpr(self, ctx:SpreadsheetParser.CompareExprContext):
        pass


    # Enter a parse tree produced by SpreadsheetParser#NotExpr.
    def enterNotExpr(self, ctx:SpreadsheetParser.NotExprContext):
        pass

    # Exit a parse tree produced by SpreadsheetParser#NotExpr.
    def exitNotExpr(self, ctx:SpreadsheetParser.NotExprContext):
        pass


    # Enter a parse tree produced by SpreadsheetParser#ParenExpr.
    def enterParenExpr(self, ctx:SpreadsheetParser.ParenExprContext):
        pass

    # Exit a parse tree produced by SpreadsheetParser#ParenExpr.
    def exitParenExpr(self, ctx:SpreadsheetParser.ParenExprContext):
        pass


    # Enter a parse tree produced by SpreadsheetParser#FuncExpr.
    def enterFuncExpr(self, ctx:SpreadsheetParser.FuncExprContext):
        pass

    # Exit a parse tree produced by SpreadsheetParser#FuncExpr.
    def exitFuncExpr(self, ctx:SpreadsheetParser.FuncExprContext):
        pass


    # Enter a parse tree produced by SpreadsheetParser#AddSubExpr.
    def enterAddSubExpr(self, ctx:SpreadsheetParser.AddSubExprContext):
        pass

    # Exit a parse tree produced by SpreadsheetParser#AddSubExpr.
    def exitAddSubExpr(self, ctx:SpreadsheetParser.AddSubExprContext):
        pass


    # Enter a parse tree produced by SpreadsheetParser#CellRef.
    def enterCellRef(self, ctx:SpreadsheetParser.CellRefContext):
        pass

    # Exit a parse tree produced by SpreadsheetParser#CellRef.
    def exitCellRef(self, ctx:SpreadsheetParser.CellRefContext):
        pass



del SpreadsheetParser