import random


files = {f'file_{i}.txt': random.randint(10, 500) for i in range(1, 8)}

kl = list(files.keys())
print(f'1. Список ключей: {kl}')