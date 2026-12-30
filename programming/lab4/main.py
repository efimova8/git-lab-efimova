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
