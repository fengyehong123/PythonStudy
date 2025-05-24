import numpy as np

# 创建一个数组
arr1 = np.arange(1, 10)
print(arr1)  # [1 2 3 4 5 6 7 8 9]

"""
花式索引是用保存整数的数组充当一个数组的索引
这里所说的数组可以是 NumPy 的ndarray
也可以是 Python 中list、tuple等可迭代类型
可以使用正向或负向索引。
"""
index_list = [0, 1, 1, -1, 4, -1]
print(arr1[index_list])  # [1 2 2 9 5 9]

# 创建一个2维数组
arr2 = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
# 通过索引list来获取2维数组的元素
print(arr2[[0, 2]])
"""
[[1 2 3]
 [7 8 9]]
"""
print(arr2[[0, 2], 1])  # [2 8]