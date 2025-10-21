from lexer import Lexer
from parser_ast import Parser
from semantic import SemanticAnalyzer
from tac_gen import TACGenerator
from asm_gen import AsmGenerator

def main():
    try:
        with open('input.mc', 'r') as f:
            source_code = f.read()

        print("--- 1. Lexical Analysis: Tokens ---")
        lexer = Lexer(source_code)
        tokens = lexer.tokenize()
        for token in tokens: print(token)

        print("\n--- 2. Syntax Analysis: AST ---")
        parser = Parser(tokens)
        ast_root = parser.parse()
        print("AST generated successfully.")

        print("\n--- 3. Semantic Analysis ---")
        semantic_analyzer = SemanticAnalyzer()
        semantic_analyzer.analyze(ast_root)
        print("Semantic analysis passed.")
        
        print("\n--- 4. Intermediate Code: TAC ---")
        tac_gen = TACGenerator()
        tac_code = tac_gen.generate(ast_root)
        for line in tac_code: print(line)

        print("\n--- 5. Target Code: x86 Assembly (NASM) ---")
        asm_gen = AsmGenerator(tac_code, semantic_analyzer.symbol_table)
        assembly_code = asm_gen.generate()
        print(assembly_code)
        
        print("\n--- Compilation Complete ---")
        print("The assembly code above can be compiled with NASM and GCC to create an executable.")

    except Exception as e:
        print(f"\nCompilation Error: {e}")

if __name__ == '__main__':
    main()