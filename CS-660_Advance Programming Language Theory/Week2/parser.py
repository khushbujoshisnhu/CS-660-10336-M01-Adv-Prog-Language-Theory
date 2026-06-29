"""
Simple Arithmetic Interpreter
"""

class ASTNode:
    pass


class NumberNode(ASTNode):
    def __init__(self, value):
        self.value = int(value)


class BinaryOpNode(ASTNode):
    def __init__(self, left, op, right):
        self.left = left
        self.op = op
        self.right = right


class Parser:
    def __init__(self, expression):
        self.expr = expression.replace(' ', '')
        self.pos = 0
        self.current_char = self.expr[0] if self.expr else None

    def advance(self):
        self.pos += 1
        if self.pos < len(self.expr):
            self.current_char = self.expr[self.pos]
        else:
            self.current_char = None

    def parse_number(self):
        num = ''
        while self.current_char is not None and self.current_char.isdigit():
            num += self.current_char
            self.advance()
        return NumberNode(num)

    def parse_factor(self):
        if self.current_char.isdigit():
            return self.parse_number()
        elif self.current_char == '(':
            self.advance()
            node = self.parse_expression()
            self.advance() 
            return node

    def parse_term(self):
        node = self.parse_factor()
        while self.current_char == '*':
            op = self.current_char
            self.advance()
            right = self.parse_factor()
            node = BinaryOpNode(node, op, right)
        return node

    def parse_expression(self):
        node = self.parse_term()
        while self.current_char in ('+', '-'):
            op = self.current_char
            self.advance()
            right = self.parse_term()
            node = BinaryOpNode(node, op, right)
        return node


def evaluate(node):
    if isinstance(node, NumberNode):
        return node.value

    elif isinstance(node, BinaryOpNode):
        if node.op == '+':
            return evaluate(node.left) + evaluate(node.right)
        elif node.op == '-':
            return evaluate(node.left) - evaluate(node.right)
        elif node.op == '*':
            return evaluate(node.left) * evaluate(node.right)

def interpret(expression):
    parser = Parser(expression)
    ast = parser.parse_expression()
    return evaluate(ast)

# Test cases
if __name__ == "__main__":
    test_expressions = [
        "42",
        "2 + 3",
        "10 - 4",
        "3 * 7",
        "2 + 3 * 4",
        "(2 + 3) * 4",
        "1 + 2 + 3",
        "10 - 5 - 2",
        "((1 + 2) * 3) - 4"
    ]

    print("Khushbu Joshi")
    print("Arithmetic Interpreter Test")

    for expr in test_expressions:
        try:
            result = interpret(expr)
            print(f"{expr} = {result}")
        except Exception as e:
            print(f"Error interpreting '{expr}': {e}")