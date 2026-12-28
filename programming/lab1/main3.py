def f(n):
    '''Проверяет, является ли число простым.'''
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

def ff(a, b):
    '''Возвращает список всех простых чисел в диапазоне [a, b].'''
    m = [x for x in range(a, b + 1) if f(x)]
    return m
print(ff(1, 20))
print(ff(10, 30))
