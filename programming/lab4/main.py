def f(sentence):
    w = sentence.split()
    return len(w)

t = 'Пример для проверки.'
r = f(t)

print(f'1) Количесто слов в предложении: {r}')

def ff(s, s0):
    l = s.rfind(s0)

    if l != -1:
        return s[:l] + s[l + len(s0):]
    return s

t = 'один два три четыре два пять'
v = 'два'

rr = ff(t, v)
print(f'2) Результат: {rr}')

import keyword


def c(w):
    if not w:
        return 'Ошибка: пустая строка'
    elif keyword.iskeyword(w) or not w.isidentifier():
        return f"Слово '{w}' не соответствует правилам."
    else:
        return f"Слово '{w}' прошло проверку"

a = input('3) Введите слово для проверки: ')
print(c(a))

import random


def f(n):
    h = hex(n)
    c = h[2:]
    return c.upper()

u = random.randint(1, 500)
rrr = f(u)

print(f'4) Случайное число: {u}')
print(f'В 16 системе: {rrr}')


e = input('Введите выражение типа d1-d2+d3: ')
q = int(e[0])

for i in range(1, len(e), 2):
    w = e[i]
    d = int(e[i+1])

    if w == '+':
        q += d
    else:
        q -= d
print(f'5) Результат вычисления: {q}')
