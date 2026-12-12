# File Handling in Python: Count Lines Not Starting with 'T'

## 🎯 Aim
To write a Python program that counts the number of lines in a text file `story.txt` that do **not** start with the alphabet `'T'`.

## 🧠 Algorithm
1. Open the file `story.txt` in **read mode**.
2. Initialize a counter `count` to zero.
3. Iterate through each line of the file:
   - Check if the first character of the line is **not** `'T'`.
   - If the line does not start with `'T'`, increment the `count` by 1.
4. After processing all lines, print the `count` value, which represents the number of lines that do not start with `'T'`.

## 🧾 Program

```
#File Handling in Python: Count Lines Not Starting with 'T'
with open("story.txt") as file:
    count = 0
    for line in file:
        if not line.startswith('T'):
            count += 1
print(count)
```

## Output
<img width="550" height="199" alt="image" src="https://github.com/user-attachments/assets/44387570-da76-4392-9bbf-f3ba831f4287" />
<img width="1391" height="123" alt="image" src="https://github.com/user-attachments/assets/af103135-a4b7-4319-95d8-76804d71edc9" />

## Result
A Python program that counts the number of lines in a text file `story.txt` that do **not** start with the alphabet `'T'` is written successfully.
