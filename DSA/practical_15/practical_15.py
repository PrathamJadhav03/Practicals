"""
DSA Practical 15: Convert Postfix Expression to Infix Expression
"""


class Stack:
    def __init__(self):
        self._items = []

    def is_empty(self):
        return len(self._items) == 0

    def push(self, item):
        self._items.append(item)

    def pop(self):
        if self.is_empty():
            raise ValueError("Invalid postfix expression: insufficient operands.")
        return self._items.pop()

    def size(self):
        return len(self._items)

    def __str__(self):
        return " | ".join(self._items) if self._items else "Empty"


OPERATORS = {"+", "-", "*", "/", "%", "^"}


def tokenize_postfix(expression):
    """
    Tokenize postfix expression:
    - If whitespace-separated (e.g. '10 20 + 3 *'), split by whitespace.
    - Otherwise treat each character as a token (e.g. 'AB+CD-*').
    """
    stripped = expression.strip()
    if not stripped:
        raise ValueError("Expression cannot be empty.")

    if " " in stripped:
        return stripped.split()
    return list(stripped)


def postfix_to_infix(expression, show_trace=True):
    """Convert a valid postfix expression to parenthesized infix expression."""
    tokens = tokenize_postfix(expression)
    stack = Stack()

    if show_trace:
        print(f"\n{'Symbol':<10} | {'Stack'}")
        print("-" * 45)

    for token in tokens:
        if token in OPERATORS:
            right = stack.pop()
            left = stack.pop()
            combined = f"({left} {token} {right})"
            stack.push(combined)
        elif token.isalnum() or "_" in token:
            stack.push(token)
        else:
            raise ValueError(f"Unsupported token in expression: '{token}'")

        if show_trace:
            print(f"{token:<10} | {stack}")

    if stack.size() != 1:
        raise ValueError("Invalid postfix expression: leftover operands on stack.")

    return stack.pop()


def main():
    expr = input("Enter postfix expression [AB+CD-*]: ").strip()
    if not expr:
        expr = "AB+CD-*"

    try:
        infix = postfix_to_infix(expr, show_trace=True)
        print(f"\nPostfix Expression: {expr}")
        print(f"Infix Expression  : {infix}")
    except ValueError as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
