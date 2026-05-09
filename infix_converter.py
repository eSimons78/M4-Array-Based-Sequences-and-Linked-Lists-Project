from stack import Stack


class InfixToPostfixConverter:
    def __init__(self, expression):
        self.expression = expression

    def precedence(self, operator):
        if operator in ["*", "/"]:
            return 2
        elif operator in ["+", "-"]:
            return 1
        return 0

    def convert(self):
        stack = Stack()
        postfix = []
        tokens = self.expression.split()

        for token in tokens:
            if token.isalnum():
                postfix.append(token)

            elif token == "(":
                stack.push(token)

            elif token == ")":
                while not stack.is_empty() and stack.peek() != "(":
                    postfix.append(stack.pop())
                stack.pop()

            elif token in ["+", "-", "*", "/"]:
                while (
                    not stack.is_empty()
                    and stack.peek() != "("
                    and self.precedence(stack.peek()) >= self.precedence(token)
                ):
                    postfix.append(stack.pop())

                stack.push(token)

        while not stack.is_empty():
            postfix.append(stack.pop())

        return " ".join(postfix)