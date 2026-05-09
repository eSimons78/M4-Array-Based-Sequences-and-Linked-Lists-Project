from stack import Stack


class PostfixEvaluator:
    def __init__(self, expression):
        self.expression = expression

    def evaluate(self):
        stack = Stack()
        tokens = self.expression.split()

        for token in tokens:
            if token in ["+", "-", "*", "/"]:
                right = stack.pop()
                left = stack.pop()

                if token == "+":
                    result = left + right
                elif token == "-":
                    result = left - right
                elif token == "*":
                    result = left * right
                elif token == "/":
                    result = left / right

                stack.push(result)
            else:
                stack.push(int(token))

        return stack.pop()