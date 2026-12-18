print("\nLoop control (skip 3, stop at 6):")
n = 0
while n < 10:
    n += 1
    if n == 3:
        continue
    if n == 6:
        break
    print(n, end=" ")
print()