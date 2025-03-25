import numpy as np
import pandas as pd
from pathlib import Path

# 读取Csv文件
jobs_df = pd.read_csv(
    Path(__file__).parent / "data" / "某招聘网站招聘数据.csv",
    usecols=['city', 'companyFullName', 'positionName', 'salary']
)
jobs_df.info()
"""
<class 'pandas.core.frame.DataFrame'>
RangeIndex: 3140 entries, 0 to 3139
Data columns (total 4 columns):
 #   Column           Non-Null Count  Dtype
---  ------           --------------  -----
 0   city             3140 non-null   object
 1   companyFullName  3140 non-null   object
 2   positionName     3140 non-null   object
 3   salary           3140 non-null   object
dtypes: object(4)
memory usage: 98.3+ KB
"""
print('\033[91m===================================================\033[0m')

# 查看前5条数据
print(jobs_df.head())
"""
  city companyFullName positionName   salary
0   北京  达疆网络科技（上海）有限公司        数据分析岗  15k-30k
1   北京    北京音娱时光科技有限公司         数据分析  10k-18k
2   北京   北京千喜鹤餐饮管理有限公司         数据分析  20k-30k
3   北京   吉林省海生电子商务有限公司         数据分析  33k-50k
4   北京  韦博网讯科技（北京）有限公司         数据分析  10k-15k
"""
print('\033[91m===================================================\033[0m')

"""
    1. 上面的数据表一共有3千多条数据, 但并非所有的职位都是 数据分析 的岗位
    如果要筛选出数据分析的岗位, 可以通过检查positionName字段是否包含 数据分析 这个关键词, 这里需要模糊匹配, 应该如何实现呢?
    2. 我们可以先获取positionName列, 因为这个Series对象的dtype是字符串, 所以可以通过str属性获取对应的字符串向量
    然后就可以利用我们熟悉的字符串的方法来对其进行操作
"""
jobs_df = jobs_df[jobs_df.positionName.str.contains('数据分析')]
# 筛选之后的数据一共有1515条, 一共有4列
print(jobs_df.shape)  # (1515, 4)
print('\033[91m===================================================\033[0m')

# 然后我们进一步增加需求, 统计所有岗位的平均工资
# 现在我们首先需要将用范围表示的工资处理成其中间值
print(jobs_df.salary.str.extract(r'(\d+)[kK]?-(\d+)[kK]?'))
"""
       0   1
0     15  30
1     10  18
2     20  30
3     33  50
4     10  15
...   ..  ..
3065   8  10
3069   6  10
3070   2   4
3071   6  12
3088   8  12

[1515 rows x 2 columns]
"""
print('\033[91m===================================================\033[0m')

# 我们获取出来的2列数据都是字符串类型的数据，需要将其转换为int类型才能计算平均值
# 可以使用 DataFrame.map() 方法来实现
temp_df = jobs_df.salary.str.extract(r'(\d+)[kK]?-(\d+)[kK]?').map(int)
# np.mean() 是 NumPy 提供的 均值（平均值）计算函数，用于计算 数组 或 列表 中所有元素的平均值。
print(temp_df.apply(np.mean, axis=1))
"""
0       22.5
1       14.0
2       25.0
3       41.5
4       12.5
        ...
3065     9.0
3069     8.0
3070     3.0
3071     9.0
3088    10.0
Length: 1515, dtype: float64
"""
print('\033[91m===================================================\033[0m')

# 增加一个新的列来表示职位对应的工资
jobs_df['平均工资'] = temp_df.apply(np.mean, axis=1)
print(jobs_df.head())
"""
  city companyFullName positionName   salary  平均工资
0   北京  达疆网络科技（上海）有限公司        数据分析岗  15k-30k  22.5
1   北京    北京音娱时光科技有限公司         数据分析  10k-18k  14.0
2   北京   北京千喜鹤餐饮管理有限公司         数据分析  20k-30k  25.0
3   北京   吉林省海生电子商务有限公司         数据分析  33k-50k  41.5
4   北京  韦博网讯科技（北京）有限公司         数据分析  10k-15k  12.5
"""