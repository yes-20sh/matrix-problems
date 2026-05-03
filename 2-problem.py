# Calculate the Total Sum of Elements in a Matrix

rows = int(input("Enter the row : "))
columns = int(input("Enter the column : "))

matrix = [list(map(int, input().split())) for _ in range(rows)]

total = 0

for i in range(rows):
    for j in range(columns):
        total += matrix[i][j]

print(f"Total sum of elements in a matrix {matrix} : ", total)