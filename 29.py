def multiply(a,b):
    return a * b
multiply = lambda a, b: a * b

students = [{"name": "Ana", "grade": 91}, {"name": "Bo", "grade": 80}]
students.sort(key = lambda s: s["grade"], reverse=True)

nums = [1, 2, 3, 4, 5]
squares = list(map(lambda x : x ** 2, nums))
evens = list(filter(lambda x: x%2 == 0, nums))
print(squares)
print(evens)