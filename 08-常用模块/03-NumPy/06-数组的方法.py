import numpy as np

# 创建整数数组
arr1 = np.array([66, 13, 91, 46, 56, 36, 14, 5, 51, 76])
print(arr1)  # [66 13 91 46 56 36 14  5 51 76]

# 求和
print(arr1.sum())  # 454
print(np.sum(arr1))  # 454

# 获取平均值
print(arr1.mean())  # 45.4
print(np.mean(arr1))  # 45.4

# 最大值和最小值
print(arr1.max())  # 91
print(arr1.min())  # 5

# .dump()方法可以保存数据到二进制文件中(二进制文件会保存到当前目录下)
arr1.dump('arr1-data')
# 然后可以通过load()函数从保存的文件中加载数据创建数组
arr2 = np.load('arr1-data', allow_pickle=True)
print(arr2)  # [66 13 91 46 56 36 14  5 51 76]

# 创建一个2维数组
arr3 = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
# 通过flatten()方法, 将多维数组扁平化为一维数组。
print(arr3.flatten())  # [1 2 3 4 5 6 7 8 9]

# tolist()方法：将数组转成 Python 中的list
print(arr1.tolist())  # [66, 13, 91, 46, 56, 36, 14, 5, 51, 76]
print(type(arr1.tolist()))  # <class 'list'>
