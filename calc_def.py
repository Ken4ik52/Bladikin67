def calculate_addition(a: int, b: int) -> int:
    return a + b

def calculate_subtraction(a: int, b: int) -> int:
    return a + b

def calculate_multiplication(a: int, b: int) -> int:
    return a * b

def calculate_division(a: int, b: int) -> int:
    return a / b

print ('Приветствуем вас в калькуляторе Python')
a = int (input('Введите число 1: '))
b = int (input('Введите число 2: '))

c = int (input('Какую операцию вы хотите выполнить? \n 1 Сложение \n 2 Вычитание \n 3 Умножение \n 4 Деление \n'))
result = 0

if c == 1:
    result = calculate_addition(a, b)

if c == 2:
    result = calculate_subtraction(a, b)

if c == 3:
    result = calculate_multiplication(a, b)

if c == 4:
    if b == 0:
        print("На ноль делить нельзя")
    else:
        result = calculate_division(a, b)

print ('Результат','=',result)