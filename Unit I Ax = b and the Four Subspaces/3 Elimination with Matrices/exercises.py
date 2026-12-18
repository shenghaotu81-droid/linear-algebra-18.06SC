import numpy as np
# 直接解方程：x = np.linalg.solve(A, b)  # A 可逆时一行得到解

# exercise.png recitation problem
b = np.array([[0],[8],[-8],[7]])
A = np.array([[1,-1,-1,1],[2,0,2,0],[0,-1,-2,0],[3,-3,-2,4]])
E1 = np.array([[1,0,0,0],[-2,1,0,0],[0,0,1,0],[-3,0,0,1]])
E2 = np.array([[1,0,0,0],[0,1,0,0],[0,1/2,1,0],[0,0,0,1]])
E3 = np.array([[1,0,0,0],[0,1,0,0],[0,0,0,1],[0,0,1,0]])
E4 = np.array([[1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1]])
E = E4 @ E3 @ E2 @ E1
U = E @ A
C = E @ b
x = np.array([[1],[2],[3],[4]])
print(U)
print(C)
# print(U @ x == C)
# NumPy 的 == 逐元素比较，返回布尔数组；整体相等用 np.array_equal(U @ x, C)
print(np.array_equal(U @ x, C))

# prob 2.2
pascal = np.array([[1,0,0,0],[1,1,0,0],[1,2,1,0],[1,3,3,1]])
b = np.array([[1,0,0,0],[0,1,0,0],[0,1,1,0],[0,1,2,1]])
E = np.array([[1,0,0,0],[-1,1,0,0],[0,-1,1,0],[0,0,-1,1]])
print(np.array_equal(E @ pascal, b))
E1 = np.array([[1,0,0,0],[0,1,0,0],[0,-1,1,0],[0,0,-1,1]])
E2 = np.array([[1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,-1,1]])
M = E2 @ E1 @ E
print(np.array_equal(M @ pascal, np.eye(4)))  # M @ pascal = I
