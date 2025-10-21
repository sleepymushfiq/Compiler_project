class AsmGenerator:
    def __init__(self, tac, symbol_table):
        self.tac = tac
        self.data_section = ["section .data", "    fmt db '%d', 10, 0"]
        self.bss_section = ["section .bss"]
        
        all_vars = set(symbol_table.symbols)
        for instr in tac:
            for item in instr:
                if isinstance(item, str) and (item.startswith('t') or item in symbol_table.symbols):
                    all_vars.add(item)

        for var in sorted(list(all_vars)):
            self.bss_section.append(f"    {var} resd 1")

        self.text_section = ["section .text", "extern printf", "global main", "main:", "    push ebp", "    mov ebp, esp"]
        self.asm_code = []

    def get_val_into_reg(self, val, reg):
        if isinstance(val, int): self.asm_code.append(f"    mov {reg}, {val}")
        else: self.asm_code.append(f"    mov {reg}, [{val}]")

    def generate(self):
        op_map = {'+': 'add', '-': 'sub', '*': 'imul'}
        relop_map = {'==': 'sete', '>': 'setg', '<': 'setl', '!=': 'setne', '<=': 'setle', '>=': 'setge'}

        for instr in self.tac:
            op, args = instr[0], instr[1:]
            if op == 'assign':
                dest, src = args; self.get_val_into_reg(src, "eax"); self.asm_code.append(f"    mov [{dest}], eax")
            elif op in op_map:
                dest, src1, src2 = args; self.get_val_into_reg(src1, "eax"); self.get_val_into_reg(src2, "ebx")
                self.asm_code.append(f"    {op_map[op]} eax, ebx"); self.asm_code.append(f"    mov [{dest}], eax")
            
            elif op == '/':
                dest, src1, src2 = args; self.get_val_into_reg(src1, "eax"); self.get_val_into_reg(src2, "ebx")
                self.asm_code.extend(["    xor edx, edx", "    idiv ebx"]); self.asm_code.append(f"    mov [{dest}], eax")
            
            elif op in relop_map:
                dest, src1, src2 = args; self.get_val_into_reg(src1, "eax"); self.get_val_into_reg(src2, "ebx")
                self.asm_code.extend([f"    cmp eax, ebx", f"    {relop_map[op]} al", "    movzx eax, al", f"    mov [{dest}], eax"])
            elif op == 'label': self.asm_code.append(f"{args[0]}:")
            elif op == 'goto': self.asm_code.append(f"    jmp {args[0]}")
            elif op == 'if_false':
                cond, label = args; self.get_val_into_reg(cond, "eax")
                self.asm_code.extend([f"    cmp eax, 0", f"    je {label}"])
            elif op == 'print':
                val = args[0]; self.get_val_into_reg(val, "eax")
                self.asm_code.extend(["    push eax", "    push dword fmt", "    call printf", "    add esp, 8"])

        self.asm_code.extend(["    mov esp, ebp", "    pop ebp", "    mov eax, 0", "    ret"])
        return '\n'.join(self.data_section + self.bss_section + self.text_section + self.asm_code)