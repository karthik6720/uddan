'''write a program to check employeement performance report use elif statement if the target is greater than 100 outstanding , if target 75,greater than 50 less than 75 print good
if target is greatet than 50 less than 35 print average if the target is less than 35 print better if the target is less than 15 employee is termineted
'''


target = int(input("Enter the employee's target score: "))
if target > 100:
    print("Outstanding")
elif target >= 75 and target < 100:
    print("Good")
elif target >= 50 and target < 75:
    print("Average")
elif target >= 35 and target < 50:
    print("Better")
elif target < 15:
    print("Employee is terminated")