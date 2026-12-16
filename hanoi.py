def hanoi(n, fromm, to, help):
    if n == 1:
        print(f"{fromm} -> {to}")
        return
    hanoi(n-1, fromm, help, to)
    print(f"{fromm} -> {to}")
    hanoi(n-1, help, to, fromm)
print(hanoi(7, "a", "c", "b"))