import numpy as np

array1 = np.arange(1, 10)

"""
布尔索引就是通过保存布尔值的数组充当一个数组的索引, 布尔值为True的元素保留, 布尔值为False的元素不会被选中。
布尔值的数组可以手动构造, 也可以通过关系运算来产生。
"""
# 通过布尔索引来获取数组的值
print(array1[[True, True, False, False, True, False, False, True, True]])  # [1 2 5 8 9]

# 关系运算
print(array1 > 5)  # [False False False False False True True True True]

# 关系运算还可以取反
print(~(array1 > 5))  # [True True True True True False False False False]

# 配合关系运算符获取值
print(array1[array1 > 5])  # [6 7 8 9]
print(array1[array1 % 2 == 0])  # [2 4 6 8]
print(array1[array1 % 2 != 0])  # [1 3 5 7 9]

# and 和 or 的使用
print(array1[(array1 > 5) & (array1 % 2 == 0)])  # [6 8]
print(array1[(array1 > 5) | (array1 % 2 == 0)])  # [2 4 6 7 8 9]
