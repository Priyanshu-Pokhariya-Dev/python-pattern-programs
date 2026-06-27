num = int(input("Enter the limit: "))

print("Cubes of Odd Numbers")

for i in range(1, num + 1):
    if i % 2 != 0:
        print(f"{i} = {i ** 3}")