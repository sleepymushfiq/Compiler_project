class NumberNode:
    def __init__(self, token): self.value = int(token[1])
class IdNode:
    def __init__(self, token): self.name = token[1]
class BinOpNode:
    def __init__(self, left, op, right): self.left, self.op, self.right = left, op[1], right
class LetNode:
    def __init__(self, var_node, expr_node=None): self.var_node, self.expr_node = var_node, expr_node
class AssignNode:
    def __init__(self, left, right): self.left, self.right = left, right
class IfNode:
    def __init__(self, condition, if_block, else_block=None): self.condition, self.if_block, self.else_block = condition, if_block, else_block
class WhileNode:
    def __init__(self, condition, body): self.condition, self.body = condition, body
class PrintNode:
    def __init__(self, expr): self.expr = expr
class BlockNode:
    def __init__(self, statements): self.statements = statements

class Parser:
    def __init__(self, tokens):
        self.tokens = tokens; self.pos = -1; self.current_token = None; self.advance()
    def advance(self):
        self.pos += 1; self.current_token = self.tokens[self.pos] if self.pos < len(self.tokens) else (None, None)
    def parse(self):
        return BlockNode([self.statement() for _ in iter(lambda: self.current_token[0] is not None, False)])
    def statement(self):
        token_map = {'LET': self.let_declaration, 'ID': self.assignment, 'IF': self.if_statement, 'WHILE': self.while_statement, 'PRINT': self.print_statement}
        if self.current_token[0] in token_map: return token_map[self.current_token[0]]()
        raise Exception(f'Invalid syntax: Unexpected token {self.current_token}')
    def let_declaration(self):
        self.advance(); var_node = IdNode(self.current_token); self.advance(); expr_node = None
        if self.current_token[0] == 'ASSIGN': self.advance(); expr_node = self.expression()
        self.eat('END'); return LetNode(var_node, expr_node)
    def assignment(self):
        left = IdNode(self.current_token); self.advance(); self.eat('ASSIGN'); right = self.expression()
        self.eat('END'); return AssignNode(left, right)
    def if_statement(self):
        self.advance(); self.eat('LPAREN'); condition = self.expression(); self.eat('RPAREN')
        if_block = self.block(); else_block = None
        if self.current_token[0] == 'ELSE': self.advance(); else_block = self.block()
        return IfNode(condition, if_block, else_block)
    def while_statement(self):
        self.advance(); self.eat('LPAREN'); condition = self.expression(); self.eat('RPAREN'); body = self.block()
        return WhileNode(condition, body)
    def print_statement(self):
        self.advance(); self.eat('LPAREN'); expr = self.expression(); self.eat('RPAREN'); self.eat('END')
        return PrintNode(expr)
    def block(self):
        self.eat('LBRACE'); statements = []
        while self.current_token[0] != 'RBRACE': statements.append(self.statement())
        self.eat('RBRACE'); return BlockNode(statements)
    def expression(self):
        node = self.term()
        while self.current_token[0] in ('OP', 'RELOP'):
            op = self.current_token; self.advance(); right = self.term(); node = BinOpNode(node, op, right)
        return node
    def term(self):
        node = self.factor()
        while self.current_token[0] == 'OP' and self.current_token[1] in ('*', '/'):
            op = self.current_token; self.advance(); right = self.factor(); node = BinOpNode(node, op, right)
        return node
    def factor(self):
        token = self.current_token
        if token[0] == 'NUMBER': self.advance(); return NumberNode(token)
        elif token[0] == 'ID': self.advance(); return IdNode(token)
        elif token[0] == 'LPAREN': self.advance(); node = self.expression(); self.eat('RPAREN'); return node
        raise Exception(f'Invalid factor: {token}')
    def eat(self, token_type):
        if self.current_token[0] == token_type: self.advance()
        else: raise Exception(f"Expected token {token_type} but got {self.current_token[0]}")