"""
DSA Practical 14: Convert Infix Expression to Postfix Expression
"""

import re


class Stack:
    def __init__(self):
        self._items = []

    def is_empty(self):
        return len(self._items) == 0

    def push(self, item):
        self._items.append(item)

    def pop(self):
        if self.is_empty():
            raise IndexError("Stack underflow.")
        return self._items.pop()

    def peek(self):
        if self.is_empty():
            return None
        return self._items[-1]

    def __str__(self):
        return " ".join(self._items) if self._items else "Empty"


PRECEDENCE = {
    "+": 1,
    "-": 1,
    "*": 2,
    "/": 2,
    "%": 2,
    "^": 3,
}
RIGHT_ASSOCIATIVE = {"^"}


def is_operand(token):
    return token.isalnum() or "_" in token


def tokenize_infix(expression):
    """Tokenize an infix expression into operands, operators, and parentheses."""
    no_space = re.sub(r"\s+", "", expression)
    if not no_space:
        raise ValueError("Expression cannot be empty.")

    tokens = re.findall(r"[A-Za-z0-9_]+|[+\-*/%^()]", expression)
    if "".join(tokens) != no_space:
        raise ValueError("Expression contains unsupported characters.")

    for idx in range(len(tokens) - 1):
        if is_operand(tokens[idx]) and is_operand(tokens[idx + 1]):
            raise ValueError(
                f"Missing operator between '{tokens[idx]}' and '{tokens[idx + 1]}'."
            )
    return tokens


def infix_to_postfix(expression, show_trace=True):
    """Convert a valid infix expression to postfix (RPN) using a stack."""
    tokens = tokenize_infix(expression)
    stack = Stack()
    output = []

    if show_trace:
        print(f"\n{'Symbol':<10} | {'Stack':<20} | {'Postfix Output'}")
        print("-" * 55)

    for token in tokens:
        if is_operand(token):
            output.append(token)
        elif token == "(":
            stack.push(token)
        elif token == ")":
            while not stack.is_empty() and stack.peek() != "(":
                output.append(stack.pop())
            if stack.is_empty():
                raise ValueError("Mismatched parentheses: unexpected ')'.")
            stack.pop()  # Discard '('
        elif token in PRECEDENCE:
            while not stack.is_empty() and stack.peek() in PRECEDENCE:
                top = stack.peek()
                if (
                    (token not in RIGHT_ASSOCIATIVE and PRECEDENCE[top] >= PRECEDENCE[token])
                    or (token in RIGHT_ASSOCIATIVE and PRECEDENCE[top] > PRECEDENCE[token])
                ):
                    output.append(stack.pop())
                else:
                    break
            stack.push(token)

        if show_trace:
            print(f"{token:<10} | {str(stack):<20} | {' '.join(output)}")

    while not stack.is_empty():
        top = stack.pop()
        if top == "(":
            raise ValueError("Mismatched parentheses: unclosed '('.")
        output.append(top)
        if show_trace:
            print(f"{'EOF':<10} | {str(stack):<20} | {' '.join(output)}")

    compact = all(len(tok) == 1 for tok in output)
    return "".join(output) if compact else " ".join(output)


def main():
    expr = input("Enter infix expression [A+B*(C^D-E)^(F+G*H)-I]: ").strip()
    if not expr:
        expr = "A+B*(C^D-E)^(F+G*H)-I"

    try:
        postfix = infix_to_postfix(expr, show_trace=True)
        print(f"\nInfix Expression  : {expr}")
        print(f"Postfix Expression: {postfix}")
    except ValueError as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
