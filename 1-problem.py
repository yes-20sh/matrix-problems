# Print a Matrix Row-Wise and Column-Wise

rows = int(input("Enter the row : "))
columns = int(input("Enter the column  : "))

matrix = [list(map(int, input().split())) for _ in range(rows)]

print("Row wise : ")
for i in range(rows):
    for j in range(columns):
        print(matrix[i][j], end=" ")
    print()

print("Column wise : ")
for j in range(columns):
    for i in range(rows):
        print(matrix[i][j], end=" ")
    print()