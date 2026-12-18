check = "python programming is awesome"
vowels = ('a', 'e', 'i', 'o', 'u')
for vowel in vowels:
    if vowel in check:
        print(f"'{vowel}' is present in the string")
    else:
        print(f"'{vowel}' is not present in the string")
vowel_count = 0
for char in check:
    if char in vowels:
        vowel_count += 1
print(f"Total number of vowels in the string: {vowel_count}")
