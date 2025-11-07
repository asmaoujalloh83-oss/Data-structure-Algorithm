class Stack:
    """Simple Stack implementation using a Python list."""
    def _init_(self):
        self.items = []

    def is_empty(self):
        return len(self.items) == 0

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if not self.is_empty():
            return self.items.pop()
        return None

    def peek(self):
        if not self.is_empty():
            return self.items[-1]
        return None

    def _str_(self):
        return str(self.items)


def precedence(op):
    """Return precedence level of the operator."""
    if op in ('+', '-'):
        return 1
    if op in ('*', '/'):
        return 2
    return 0


def apply_op(a, b, op):
    """Apply operator op on operands a and b."""
    if op == '+':
        return a + b
    if op == '-':
        return a - b
    if op == '*':
        return a * b
    if op == '/':
        return a / b  # float division as required by most assignments
    raise ValueError(f"Unknown operator: {op}")


def evaluate_expression(expression):
    """Evaluate a single arithmetic expression using stacks (Shunting Yard)."""
    values = Stack()    # stack for numbers
    operators = Stack() # stack for operators

    i = 0
    while i < len(expression):
        ch = expression[i]

        # Skip whitespace
        if ch.isspace():
            i += 1
            continue

        # Current token is a number
        if ch.isdigit() or ch == '.':
            num = ""
            while i < len(expression) and (expression[i].isdigit() or expression[i] == '.'):
                num += expression[i]
                i += 1
            values.push(float(num))
            continue

        # Opening parenthesis
        if ch == '(':
            operators.push(ch)

        # Closing parenthesis
        elif ch == ')':
            while not operators.is_empty() and operators.peek() != '(':
                op = operators.pop()
                b = values.pop()
                a = values.pop()
                values.push(apply_op(a, b, op))
            operators.pop()  # remove '('

        # Operator
        elif ch in "+-*/":
            while (not operators.is_empty() and
                   operators.peek() != '(' and
                   precedence(operators.peek()) >= precedence(ch)):
                op = operators.pop()
                b = values.pop()
                a = values.pop()
                values.push(apply_op(a, b, op))
            operators.push(ch)

        else:
            raise ValueError(f"Invalid character in expression: {ch}")

        i += 1

    # Process remaining operators
    while not operators.is_empty():
        op = operators.pop()
        b = values.pop()
        a = values.pop()
        values.push(apply_op(a, b, op))

    return values.pop()


def main():
    try:
        with open('input.txt', 'r') as infile:
            lines = infile.readlines()
    except FileNotFoundError:
        print("Error: 'input.txt' not found!")
        return

    results = []
    for line in lines:
        line = line.strip()
        if not line:  # skip empty lines
            continue
        try:
            result = evaluate_expression(line)
            results.append(f"{line} = {result}")
        except Exception as e:
            results.append(f"{line} = ERROR ({e})")

    with open('output.txt', 'w') as outfile:
        for res in results:
            outfile.write(res + "\n")
            print(res)  # also print to console for easy checking

    print("\nEvaluation complete! Results saved to 'output.txt'")


if __name__ == "__main__":
    main()