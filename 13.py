'''write a program to check given number is poitive, if number is positive to check given number is even or odd'''

num = int(input("Enter a number: "))
if num > 0:
    if num % 2 == 0:
        print(f"{num} is positive") 
        print(f"{num} is even.")
    else:
        print(f"{num} is positive") 
        print(f"{num} is odd.")
elif num == 0:
    print(f"{num} is base num.")
else:
    print(f"{num} is negative.")