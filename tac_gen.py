
from parser_ast import *

class TACGenerator:
    def __init__(self): self.tac = []; self.temp_count = 0; self.label_count = 0
    def new_temp(self): self.temp_count += 1; return f't{self.temp_count}'
    def new_label(self): self.label_count += 1; return f'L{self.label_count}'
    def generate(self, node): self.visit(node); return self.tac
    def visit(self, node):
        method_name = f'visit_{type(node).__name__}'
        return getattr(self, method_name)(node)
    def visit_BlockNode(self, node): [self.visit(stmt) for stmt in node.statements]
    def visit_LetNode(self, node):
        if node.expr_node: self.tac.append(('assign', node.var_node.name, self.visit(node.expr_node)))
    def visit_AssignNode(self, node): self.tac.append(('assign', node.left.name, self.visit(node.right)))
    def visit_BinOpNode(self, node):
        temp = self.new_temp(); self.tac.append((node.op, temp, self.visit(node.left), self.visit(node.right))); return temp
    def visit_IdNode(self, node): return node.name
    def visit_NumberNode(self, node): return node.value
    def visit_IfNode(self, node):
        L_else, L_end = self.new_label(), self.new_label()
        self.tac.append(('if_false', self.visit(node.condition), L_else)); self.visit(node.if_block)
        if node.else_block: self.tac.append(('goto', L_end))
        self.tac.append(('label', L_else))
        if node.else_block: self.visit(node.else_block); self.tac.append(('label', L_end))
    def visit_WhileNode(self, node):
        L_start, L_end = self.new_label(), self.new_label()
        self.tac.append(('label', L_start)); self.tac.append(('if_false', self.visit(node.condition), L_end))
        self.visit(node.body); self.tac.append(('goto', L_start)); self.tac.append(('label', L_end))
    def visit_PrintNode(self, node): self.tac.append(('print', self.visit(node.expr)))