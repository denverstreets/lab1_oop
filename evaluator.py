from antlr4 import *
from SpreadsheetParser import SpreadsheetParser
from SpreadsheetVisitor import ParseTreeVisitor

class Evaluator(ParseTreeVisitor):
    def __init__(self, spreadsheet):
        self.spreadsheet = spreadsheet

    def visitProg(self, ctx):
        results = []
        for stat in ctx.stat():
            results.append(self.visit(stat))
        return results[-1] if results else None

    def visitAssign(self, ctx):
        print(f"Visiting assign: {ctx.getText()}")
        # Повертаємо результат виразу, який присвоюється
        return self.visit(ctx.expr())

    def visitPowerExpr(self, ctx):
        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))
        print(f"PowerExpr: {left} ^ {right} = {left ** right}")
        return left ** right

    def visitMulDivExpr(self, ctx):
        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))
        op = ctx.getChild(1).getText()
        if op == '*':
            result = left * right
            print(f"MulDivExpr: {left} * {right} = {result}")
            return result
        if op == '/':
            if right != 0:
                result = left / right
                print(f"MulDivExpr: {left} / {right} = {result}")
                return result
            else:
                print(f"MulDivExpr: Division by zero error")
                return "Error: Division by zero"

    def visitAddSubExpr(self, ctx):
        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))
        op = ctx.getChild(1).getText()
        if op == '+':
            result = left + right
            print(f"AddSubExpr: {left} + {right} = {result}")
            return result
        if op == '-':
            result = left - right
            print(f"AddSubExpr: {left} - {right} = {result}")
            return result

    def visitCompareExpr(self, ctx):
        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))
        op = ctx.getChild(1).getText()
        if op == '=': 
            result = 1 if left == right else 0
            print(f"CompareExpr: {left} = {right} = {result}")
            return result
        if op == '<>': 
            result = 1 if left != right else 0
            print(f"CompareExpr: {left} <> {right} = {result}")
            return result
        if op == '<': 
            result = 1 if left < right else 0
            print(f"CompareExpr: {left} < {right} = {result}")
            return result
        if op == '>': 
            result = 1 if left > right else 0
            print(f"CompareExpr: {left} > {right} = {result}")
            return result
        if op == '<=': 
            result = 1 if left <= right else 0
            print(f"CompareExpr: {left} <= {right} = {result}")
            return result
        if op == '>=': 
            result = 1 if left >= right else 0
            print(f"CompareExpr: {left} >= {right} = {result}")
            return result

    def visitNotExpr(self, ctx):
        value = self.visit(ctx.expr())
        result = 1 if not value else 0
        print(f"NotExpr: NOT {value} = {result}")
        return result

    def visitParenExpr(self, ctx):
        result = self.visit(ctx.expr())
        print(f"ParenExpr: ({result})")
        return result

    def visitFuncExpr(self, ctx):
        func = ctx.FUNCTION().getText()
        args = [self.visit(expr) for expr in ctx.expr()]
        if func == 'SUM':
            result = sum(args)
            print(f"FuncExpr: SUM({args}) = {result}")
            return result
        elif func == 'AVG':
            result = sum(args) / len(args) if args else 0
            print(f"FuncExpr: AVG({args}) = {result}")
            return result
        elif func == 'IF':
            result = args[1] if args[0] else args[2]
            print(f"FuncExpr: IF({args[0]}, {args[1]}, {args[2]}) = {result}")
            return result
        elif func == 'FOR':
            result = 0
            for i in range(int(args[0]), int(args[1])):
                result += args[2]
            print(f"FuncExpr: FOR({args[0]}, {args[1]}, {args[2]}) = {result}")
            return result

    def visitCellRef(self, ctx):
        cell_ref = ctx.ID().getText()
        col = ord(cell_ref[0]) - ord('A')
        row = int(cell_ref[1:]) - 1
        cell = self.spreadsheet.cells.get((row, col))
        result = cell.value if cell and cell.value is not None else 0
        print(f"CellRef: {cell_ref} = {result}")
        return result

    def visitNumber(self, ctx):
        result = int(ctx.NUMBER().getText())
        print(f"Number: {result}")
        return result