# Add and Subtract Two Matrices

print("Matrix 1 ")
rows1 = int(input("Enter the row : "))
columns1 = int(input("Enter the column : "))

matrix1 = [list(map(int, input().split())) for _ in range(rows1)]


print("Matrix 2 ")
rows2 = int(input("Enter the row : "))
columns2 = int(input("Enter the column : "))

matrix2 = [list(map(int, input().split())) for _ in range(rows2)]

addMatrix = []
subtractMatrix = []

for i in range(rows1):
    for j in range(columns1):
        addMatrix.append(matrix1[i][j] + matrix2[i][j])
        subtractMatrix.append(matrix1[i][j] - matrix2[i][j])

print(f"Add matrix : {addMatrix}")
print(f"Subtract matrix : {subtractMatrix}")

