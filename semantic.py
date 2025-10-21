
from parser_ast import *

class SymbolTable:
    def __init__(self): self.symbols = set()
    def define(self, name):
        if name in self.symbols: raise Exception(f"Semantic Error: Variable '{name}' already declared.")
        self.symbols.add(name)
    def lookup(self, name):
        if name not in self.symbols: raise Exception(f"Semantic Error: Variable '{name}' not declared.")

class SemanticAnalyzer:
    def __init__(self): self.symbol_table = SymbolTable()
    def visit(self, node):
        if node is None: return
        method_name = f'visit_{type(node).__name__}'
        visitor = getattr(self, method_name, self.generic_visit)
        visitor(node)
    def generic_visit(self, node): pass
    def visit_BlockNode(self, node): [self.visit(stmt) for stmt in node.statements]
    def visit_LetNode(self, node): self.symbol_table.define(node.var_node.name); self.visit(node.expr_node)
    def visit_AssignNode(self, node): self.symbol_table.lookup(node.left.name); self.visit(node.right)
    def visit_IdNode(self, node): self.symbol_table.lookup(node.name)
    def visit_BinOpNode(self, node): self.visit(node.left); self.visit(node.right)
    def visit_IfNode(self, node): self.visit(node.condition); self.visit(node.if_block); self.visit(node.else_block)
    def visit_WhileNode(self, node): self.visit(node.condition); self.visit(node.body)
    def visit_PrintNode(self, node): self.visit(node.expr)
    def analyze(self, ast_root): self.visit(ast_root)