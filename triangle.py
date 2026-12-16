def triangle(size, sign):
    for i in range(1, size // 2 + 1):
        print(sign * i)
    if size % 2 == 1:
        print(sign * (size // 2 + 1))
    for i in range(size // 2, 0, -1):
        print(sign * i)
size = int(input("введите количество строк: "))
sign = input("введите символ: ")

print(triangle(size, sign))