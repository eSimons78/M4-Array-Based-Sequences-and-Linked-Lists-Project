from postfix_evaluator import PostfixEvaluator
from infix_converter import InfixToPostfixConverter


def test_postfix():
    postfix = [
        "5 3 +",
        "8 2 - 3 +",
        "5 3 8 * +",
        "6 2 / 3 +",
        "5 8 + 3 -",
        "5 3 + 8 *",
        "8 2 3 * + 6 -",
        "5 3 8 * + 2 /",
        "8 2 + 3 6 * -",
        "5 3 + 8 2 / -"
    ]

    print("----- Postfix Evaluator -----")

    for expression in postfix:
        evaluator = PostfixEvaluator(expression)
        result = evaluator.evaluate()
        print(f"[{expression}] = {result}")


def test_infix():
    infix = [
        "A + B",
        "A + B * C",
        "( A + B ) * C",
        "A * B + C / D",
        "( A + B ) * ( C - D )",
        "A + B * C - D / E",
        "A * ( B + C ) / D",
        "( A + B * C ) / ( D - E )",
        "A + ( B - C ) * D",
        "( A + B * ( C - D ) ) / E"
    ]

    print()
    print("----- Infix to Postfix Converter -----")

    for expression in infix:
        converter = InfixToPostfixConverter(expression)
        result = converter.convert()
        print(f"[{expression}] -> [{result}]")


def main():
    test_postfix()
    test_infix()


if __name__ == "__main__":
    main()