# Generated from Spreadsheet.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .SpreadsheetParser import SpreadsheetParser
else:
    from SpreadsheetParser import SpreadsheetParser

# This class defines a complete generic visitor for a parse tree produced by SpreadsheetParser.

class SpreadsheetVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by SpreadsheetParser#prog.
    def visitProg(self, ctx:SpreadsheetParser.ProgContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SpreadsheetParser#stat.
    def visitStat(self, ctx:SpreadsheetParser.StatContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SpreadsheetParser#assign.
    def visitAssign(self, ctx:SpreadsheetParser.AssignContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SpreadsheetParser#PowerExpr.
    def visitPowerExpr(self, ctx:SpreadsheetParser.PowerExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SpreadsheetParser#MulDivExpr.
    def visitMulDivExpr(self, ctx:SpreadsheetParser.MulDivExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SpreadsheetParser#Number.
    def visitNumber(self, ctx:SpreadsheetParser.NumberContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SpreadsheetParser#CompareExpr.
    def visitCompareExpr(self, ctx:SpreadsheetParser.CompareExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SpreadsheetParser#NotExpr.
    def visitNotExpr(self, ctx:SpreadsheetParser.NotExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SpreadsheetParser#ParenExpr.
    def visitParenExpr(self, ctx:SpreadsheetParser.ParenExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SpreadsheetParser#FuncExpr.
    def visitFuncExpr(self, ctx:SpreadsheetParser.FuncExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SpreadsheetParser#AddSubExpr.
    def visitAddSubExpr(self, ctx:SpreadsheetParser.AddSubExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SpreadsheetParser#CellRef.
    def visitCellRef(self, ctx:SpreadsheetParser.CellRefContext):
        return self.visitChildren(ctx)



del SpreadsheetParser