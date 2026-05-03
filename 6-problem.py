# Print the Upper Triangle and Lower Triangle of a Matrix


matrixSize = int(input("Enter the size of matrix : "))

matrix = [list(map(int, input().split())) for _ in range(matrixSize)]

print("Upper triangle : ")
for i in range(matrixSize):
    for j in range(matrixSize):
        if j >= i:
           print(f"{matrix[i][j]:2}", end=" ")
        else:
            print("  ", end=" ")
    print()

print("Lower triangle : ")
for i in range(matrixSize):
    for j in range(matrixSize):
        if i >= j:
          print(f"{matrix[i][j]:2}", end=" ")
        else:
            print("  ", end=" ")
    print()

