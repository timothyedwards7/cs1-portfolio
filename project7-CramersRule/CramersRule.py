#CramersRule.py

"""
This program will take a system of 3 linear equations from the user and uses
Cramers rule to solve it.
"""

def det3(matrix):
    determinant = matrix[0][0] * (matrix[1][1] * matrix[2][2] - matrix[1][2] * matrix[2][1])
    determinant -= matrix[0][1] * (matrix[1][0] * matrix[2][2] - matrix[1][2] * matrix[2][0])
    determinant += matrix[0][2] * (matrix[1][0] * matrix[2][1] - matrix[1][1] * matrix[2][0])
    return determinant


print("""This program uses Cramer\'s Rule to solve a linear system.
Enter each of the 3 linear equations as four integers separated by space.
For example, x - 2y + 3z = 4 should be entered as 1 -2 3 4.\n""")
coef_matrix = []
const_matrix = []
count = 1
while count <= 3:
    coef1, coef2, coef3, coef4 = input(f"Enter equation {count}: ").split()
    coef1 = int(coef1)
    coef2 = int(coef2)
    coef3 = int(coef3)
    coef4 = int(coef4)
    coef_matrix.append([coef1, coef2, coef3])
    const_matrix.append([coef4])
    count += 1

if det3(coef_matrix) == 0:
    print("\nThe system does not have a unique solution because the determinant is 0.")
else:
    solution = []
    for count in range(3):
        temp_matrix = [[0,0,0],[0,0,0],[0,0,0]]
        for column in range(3):
            for row in range(3):
                if column == count:
                    temp_matrix[row][column] = const_matrix[row][0]
                else:
                    temp_matrix[row][column] = coef_matrix[row][column]
                    
        solution.append(str(det3(temp_matrix) / det3(coef_matrix)))
    
    print(f"\nThe system has unique solution ({solution[0]},{solution[1]},{solution[2]})")
            
        

