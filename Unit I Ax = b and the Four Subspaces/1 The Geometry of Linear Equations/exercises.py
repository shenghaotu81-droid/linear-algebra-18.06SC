# prob 1.2
import numpy as np
# 内层列表是一行，向量一维不分行列
A = np.array([[1, 2, 0], [2, 0, 3], [4, 1, 1]])
x = np.array([3, -2, 1])
print(A @ x)
