print("\n print numbers from 1 to 20, skippping 9 and 19")
for n in range(1, 21):
    if n == 9 or n == 19:
        continue
    print(n, end=" ")
print()