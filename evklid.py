def evklid(a, b):
    while b != 0:
        a, b = b, a % b
    return a
print(evklid(36, 84))