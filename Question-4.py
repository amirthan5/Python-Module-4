#Exception Handling in Python: Avoiding Index Errors
list1 = [10, 20, 30, 40]
try:
    element = list1[5]
    print(element)
except IndexError:
    print("You're out of list range")