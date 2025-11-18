from antlr4 import *
from SpreadsheetLexer import SpreadsheetLexer
from SpreadsheetParser import SpreadsheetParser
from evaluator import Evaluator
from syntax_error_listener import SyntaxErrorListener
import re

class Cell:
    def __init__(self):
        self.expression = ""      # Рядок формули (наприклад: "=A1+B2*3")
        self.value = None         # Обчислене значення (число, або текст помилки)
        self.dependencies = set() # Множина посилань типу "A1", "B5" тощо

    def set_expression(self, expression, spreadsheet):
        # --- НОВА ПЕРЕВІРКА: якщо вираз порожній — просто очищаємо клітинку ---
        expression = expression.strip()
        if not expression:
            print(f"Cell cleared (empty expression)")
            self.expression = ""
            self.value = None
            self.dependencies.clear()
            return

        print(f"Processing expression: {expression}")
        self.expression = expression
        self.dependencies.clear()

        try:
            lexer = SpreadsheetLexer(InputStream(expression))
            stream = CommonTokenStream(lexer)
            parser = SpreadsheetParser(stream)
            error_listener = SyntaxErrorListener()
            parser.removeErrorListeners()
            parser.addErrorListener(error_listener)
            tree = parser.prog()

            # Якщо є синтаксичні помилки — показуємо їх
            if error_listener.errors:
                error_msg = error_listener.errors[0]
                self.value = f"Error: {error_msg}"
                print(f"Syntax error detected: {self.value}")
                self.dependencies = self._extract_dependencies(expression)
                return

            # Нормальне обчислення
            result = Evaluator(spreadsheet).visit(tree)
            if result is not None:
                self.value = result
                print(f"Evaluation successful → {result}")
            else:
                self.value = "Error: Computation failed"
                print("Warning: Evaluator returned None")

            # Витягуємо залежності навіть при помилці (щоб правильно оновлювати)
            self.dependencies = self._extract_dependencies(expression)

        except Exception as e:
            self.value = f"Error: {str(e)}"
            print(f"Exception during evaluation: {str(e)}")
            self.dependencies = self._extract_dependencies(expression)

    def _extract_dependencies(self, expression):
        """Повертає множину всіх посилань на клітинки типу A1, Z99 тощо"""
        return set(re.findall(r'[A-Z]+[0-9]+', expression.upper()))

    def get_value(self):
        """Повертає значення для відображення (використовується в GUI)"""
        return self.value if self.value is not None else ""

    def recalculate(self, spreadsheet):
        """Переобчислює значення клітинки (використовується при зміні залежностей)"""
        if not self.expression.strip():
            self.value = None
            return

        try:
            lexer = SpreadsheetLexer(InputStream(self.expression))
            stream = CommonTokenStream(lexer)
            parser = SpreadsheetParser(stream)
            error_listener = SyntaxErrorListener()
            parser.removeErrorListeners()
            parser.addErrorListener(error_listener)
            tree = parser.prog()

            if not error_listener.errors:
                result = Evaluator(spreadsheet).visit(tree)
                if result is not None:
                    self.value = result
                else:
                    self.value = "Error: computation failed"
            else:
                self.value = f"Error: {error_listener.errors[0]}"
        except Exception as e:
            self.value = f"Error: {str(e)}"