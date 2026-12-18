import re

NUMBER = re.compile(r"(?:\d+(?:\.\d*)?|\.\d+)")
PRIORITY = {"+": 1, "-": 1, "*": 2, "/": 2, "u+": 3, "u-": 3, "^": 4}


def tokenize(expression):
    tokens = []
    position = 0

    while position < len(expression):
        char = expression[position]

        if char.isspace():
            position += 1
            continue
        match = NUMBER.match(expression, position)
        if match:
            tokens.append(match.group())
            position = match.end()
        elif char in "+-*/^()":
            tokens.append(char)
            position += 1
        else:
            raise ValueError(f"Недопустимый символ: {char}")

    if not tokens:
        raise ValueError("Пустое выражение")
    return tokens


def to_rpn(expression):
    output = []
    operators = []
    expect_number = True

    for token in tokenize(expression):
        if NUMBER.fullmatch(token):
            if not expect_number:
                raise ValueError("Между числами нужен оператор")
            output.append(token)
            expect_number = False
        elif token == "(":
            if not expect_number:
                raise ValueError("Перед '(' нужен оператор")
            operators.append(token)
        elif token == ")":
            if expect_number:
                raise ValueError("Некорректная скобка")
            while operators and operators[-1] != "(":
                output.append(operators.pop())
            if not operators:
                raise ValueError("Лишняя закрывающая скобка")
            operators.pop()
        elif expect_number:
            if token not in ("+", "-"):
                raise ValueError("Ожидалось число")
            operators.append("u" + token)
        else:
            while operators and operators[-1] != "(":
                top = operators[-1]
                if PRIORITY[top] < PRIORITY[token] or (
                    PRIORITY[top] == PRIORITY[token] and token == "^"
                ):
                    break
                output.append(operators.pop())
            operators.append(token)
            expect_number = True
    if expect_number:
        raise ValueError("Выражение не закончено")

    while operators:
        operator = operators.pop()
        if operator == "(":
            raise ValueError("Не закрыта скобка")
        output.append(operator)
    return output


def power(base, exponent):
    if not exponent.is_integer():
        raise ValueError("Степень должна быть целым числом")
    exponent = int(exponent)
    if base == 0 and exponent < 0:
        raise ValueError("Ноль нельзя возвести в отрицательную степень")
    if exponent < 0:
        base = 1 / base
        exponent = -exponent
    result = 1.0
    while exponent > 0:
        result *= base
        exponent -= 1
    return result


def calculate_rpn(tokens):
    stack = []
    for token in tokens:
        if NUMBER.fullmatch(token):
            stack.append(float(token))
        elif token in ("u+", "u-"):
            if not stack:
                raise ValueError("Недостаточно операндов")
            number = stack.pop()
            if token == "u-":
                number = -number
            stack.append(number)
        else:
            if len(stack) < 2:
                raise ValueError("Недостаточно операндов")
            right = stack.pop()
            left = stack.pop()

            if token == "+":
                result = left + right
            elif token == "-":
                result = left - right
            elif token == "*":
                result = left * right
            elif token == "/":
                if right == 0:
                    raise ValueError("Деление на ноль")
                result = left / right
            elif token == "^":
                result = power(left, right)
            else:
                raise ValueError("Неизвестная операция")
            stack.append(result)

    if len(stack) != 1:
        raise ValueError("Некорректное выражение")
    return stack[0]


def main():
    try:
        expression = input("Введите выражение: ")
        rpn = to_rpn(expression)
        result = calculate_rpn(rpn)
        print("ОПЗ:", " ".join(rpn))
        print("Ответ:", f"{result:g}")
    except ValueError as error:
        print("Ошибка:", error)


if __name__ == "__main__":
    main()
