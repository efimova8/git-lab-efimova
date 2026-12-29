import math


print('1)')

def f(a,b,c,x,y):
    k = sorted([a, b, c])
    o = sorted([x, y])
    if k[0] <= o[0] and k[1] <= o[1]:
        return True
    return False

a = float(input('Введите длину кирпича a: '))
b = float(input('Введите ширину кирпича b: '))
c = float(input('Введите высоту кирпича c: '))
x = float(input('Введите ширину отверстия x: '))
y = float(input('Введите высоту отверстия y: '))

if f(a,b,c,x,y):
    print('Кирпич пройдет в отверстие.')
else:
    print('Кирпич не пройдет в отверстие.')



print('2)')

x = float(input('Введите зачение x: '))
m = float(input('Введите параметр m: '))
n = float(input('Введите параметр n: '))
k = float(input('Введите парамерт k: '))

sq = x**2
su = m + n

if sq > su:
        a = abs(m * x + n)
        if a == 0:
            y = 'Ошибка: выражение под log равно нулю.'
        else:
            y = math.log(a)
elif sq == su:
    y = math.exp(math.cos(abs(m * x - n)))
else:
    y = (k**2 + (math.cos(x))**2)**(1/3)

print(f'Результат y = {y}')
