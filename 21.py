even_sum = 0
even_list = []
for n in range(1, 20+1):
    if n % 2 == 0:
        even_sum += n
        even_list.append(n)
print("\nEven numbers (1 - 20):", even_list)