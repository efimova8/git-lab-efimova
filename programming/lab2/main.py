import random


#1. Создание словаря
files = {f'file_{i}.txt': random.randint(10, 500) for i in range(1, 8)}

kl = list(files.keys())
print(f'1. Список ключей: {kl}')

#2. Поиск по запросу
print('\n2.')
for n, s in files.items():
    print(f'{n}: {s}')

#3. Инвертирование словаря
q = input('Введите имя файла для поиска: ')
if q in files:
    print(f'Файл "{q}" найден. Его размер: {files[q]} КБ')
else:
    print(f'Файла "{q}" в словаре нет.')

n_f = {}
for k, v in files.items():
    n_f[v] = n_f.get(v, []) + [k]
print('\n3. Новый словарь: ', n_f)
