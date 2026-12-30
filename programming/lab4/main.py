def f(sentence):
    w = sentence.split()
    return len(w)

t = 'Пример для проверки.'
r = f(t)

print(f'1) Количесто слов в предложении: {r}')


