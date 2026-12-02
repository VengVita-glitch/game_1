import random
print("Тут будет игра")
print('Мое дз')
points = {
    'comp': 0,
    'player': 0
}
print("Угадай действие! Вводи +, -, *, /. Для выхода напиши 'выход'.\n")
while True:
    a = random.randint(1, 100)
    b = random.randint(1, 100)
    op = random.choice(['+', '-', '*', '/'])
    if op == '+':
        res = a + b
    if op == '-':
        res = a - b
    if op == '*':
        res = a * b
    if op == '/':
        res = a / b

