#File Handling in Python: Count Lines Not Starting with 'T'
with open("story.txt") as file:
    count = 0
    for line in file:
        if not line.startswith('T'):
            count += 1
print(count)