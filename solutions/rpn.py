def evaluate_rpn(expression: str) -> float:
    operators = {'+', '-', '*', '/', '**'}
    stack = []
    for token in expression.split():
        if token in operators:
            if len(stack) < 2:
                raise ValueError("Invalid expression")
            b = stack.pop()
            a = stack.pop()
            if token == '+':
                stack.append(a + b)
            elif token == '-':
                stack.append(a - b)
            elif token == '*':
                stack.append(a * b)
            elif token == '/':
                if b == 0:
                    raise ZeroDivisionError("division by zero")
                stack.append(a / b)
            elif token == '**':
                stack.append(a ** b)
        else:
            try:
                stack.append(float(token))
            except ValueError:
                raise ValueError(f"Unknown token: {token}")
    if len(stack) != 1:
        raise ValueError("Invalid expression")
    return float(stack[0])


def infix_to_rpn(expression: str) -> str:
    precedence = {'+': 1, '-': 1, '*': 2, '/': 2, '**': 3}
    right_assoc = {'**'}
    output = []
    ops = []
    for token in expression.split():
        if token == '(':
            ops.append(token)
        elif token == ')':
            while ops and ops[-1] != '(':
                output.append(ops.pop())
            if ops:
                ops.pop()
        elif token in precedence:
            while (ops and ops[-1] != '(' and ops[-1] in precedence and
                   (precedence[ops[-1]] > precedence[token] or
                    (precedence[ops[-1]] == precedence[token] and token not in right_assoc))):
                output.append(ops.pop())
            ops.append(token)
        else:
            output.append(token)
    while ops:
        output.append(ops.pop())
    return ' '.join(output)
