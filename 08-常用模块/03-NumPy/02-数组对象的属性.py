import numpy as np

# ⏹获取数组元素的个数
array1 = np.arange(1, 100, 2)
print(array1.size)  # 50
# 产生 [0,1) 范围的随机小数构成的 3 行 4 列的二维数组
array2 = np.random.rand(3, 4)
print(array2.size)  # 12
print('\033[91m-----------------------------------------------\033[0m')

# ⏹获取数组的形状
# 50个元素的1维数组
print(array1.shape)  # (50,)
# 3行4列的2维数组
print(array2.shape)  # (3, 4)
print('\033[91m-----------------------------------------------\033[0m')

# ⏹获取数组元素的数据类型
print(array1.dtype)  # int64
print(array2.dtype)  # float64
print('\033[91m-----------------------------------------------\033[0m')

# ⏹获取数组的维度
# 1维数组
print(array1.ndim)  # 1
# 2维数组
print(array2.ndim)  # 2
print('\033[91m-----------------------------------------------\033[0m')

# ⏹获取数组所有元素占用内存空间的字节数
print(array1.nbytes)  # 400
print(array1.nbytes)  # 400