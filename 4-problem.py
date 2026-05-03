# Find the Maximum and Minimum Values in Each Row of a Matrix

rows = int(input("Enter the row : "))
columns = int(input("Enter the column : "))

matrix = [list(map(int, input().split())) for _ in range(rows)]

maximum = matrix[0][0] 
minimum  = matrix[0][0]

for i in range(rows):
    for j in range(columns):
        element = matrix[i][j]
        if maximum <= element:
            maximum = element
        elif minimum >= element:
            minimum = element

print(f"Maximum : {maximum} and  Minimum : {minimum}")