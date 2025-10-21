import re

class Lexer:
    def __init__(self, code):
        self.code = code
        self.token_specification = [
            ('NUMBER',   r'\d+'),
            ('RELOP',    r'<=|>=|==|!=|>|<'),
            ('ASSIGN',   r'='),
            ('END',      r';'),
            ('ID',       r'[A-Za-z_][A-Za-z0-9_]*'),
            ('LPAREN',   r'\('), ('RPAREN',   r'\)'),
            ('LBRACE',   r'{'), ('RBRACE',   r'}'),
            ('OP',       r'[+\-*/]'),
            ('SKIP',     r'[ \t\n]+'),
            ('MISMATCH', r'.'),
        ]
        self.keywords = {'let', 'if', 'else', 'while', 'print'}
        self.token_regex = '|'.join('(?P<%s>%s)' % pair for pair in self.token_specification)

    def tokenize(self):
        tokens = []
        for mo in re.finditer(self.token_regex, self.code):
            kind, value = mo.lastgroup, mo.group()
            
            if kind == 'SKIP':
                continue
            
            if self.code[mo.start():].startswith('//'):
                try:
                    newline_pos = self.code.index('\n', mo.start())                  
                    continue
                except ValueError:
                    break

            if kind == 'MISMATCH':
                raise RuntimeError(f'Unexpected character: {value}')
            if kind == 'ID' and value in self.keywords:
                kind = value.upper()
                
            tokens.append((kind, value))
            
        return tokens