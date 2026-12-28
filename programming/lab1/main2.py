def f(t, **kwargs):
    '''Заменяет символы в строке согласно переданным парам ключ=значение.'''
    for old, new in kwargs.items():
        t = t.replace(old, new)
    return t
print(f('abracadabra', a = '0', b = 'B'))
