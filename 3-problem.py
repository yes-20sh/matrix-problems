# Calculate the Sum of Each Row and Each Column in a Matrix

rows = int(input("Enter the row : "))
columns = int(input("Enter the column : "))

matrix = [list(map(int, input().split())) for _ in range(rows)]

print("Sum of each rows : ")

for i in range(rows):
    total = 0
    for j in range(columns):
        total += matrix[i][j]
    print(f"row {i} : {total}")

print("Sum of each columns : ")

for j in range(columns):
    total = 0
    for i in range(rows):
        total += matrix[i][j]
    print(f"column {i} : {total}")
