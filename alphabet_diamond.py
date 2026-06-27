rows = int(input("Enter number of rows: "))

for i in range(rows):
    print(" " * (rows - i - 1), end="")
    for j in range(i + 1):
        print(chr(65 + j), end=" ")
    print()

for i in range(rows - 2, -1, -1):
    print(" " * (rows - i - 1), end="")
    for j in range(i + 1):
        print(chr(65 + j), end=" ")
    print()