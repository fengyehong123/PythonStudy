# 参考资料: https://github.com/jackfrued/Python-100-Days/blob/master/Day66-80/73.深入浅出pandas-2.md
"""
    如果使用 pandas 做数据分析, 那么DataFrame一定是被使用得最多的类型, 它可以用来保存和处理异质的二维数据。
    这里所谓的【异质】是指DataFrame中每个列的数据类型不需要相同, 这也是它区别于 NumPy 二维数组的地方。
    DataFrame提供了极为丰富的属性和方法,
    可以帮助我们实现对数据的重塑、清洗、预处理、透视、呈现等一系列操作。
"""
# 通过二维数组创建DataFrame对象
import numpy as np
import pandas as pd
from pathlib import Path

# 导入MySql驱动模块
import pymysql
# SQLAlchemy 是 Python 的一个 SQL 工具包 和 ORM(对象关系映射)库, 用于与数据库进行交互。
from sqlalchemy import create_engine

"""
    ⏹np.random.randint(low, high, size): 生成指定范围内的随机整数数组
        low=60: 生成的随机数最小值是 60【包含 60】
        high=101: 生成的随机数最大值是 100【high 是开区间，不包含 101】
        size=(5, 3)：生成一个 5x3 的二维数组【5 行 3 列】，表示 5 名学生的 3 门课程成绩。
"""
scores = np.random.randint(60, 101, (5, 3))
print(scores)
""""
[[65 85 67]
 [87 72 60]
 [82 86 98]
 [69 90 91]
 [79 80 61]]
"""

# ⏹np.arange(start, stop) 生成一个从 start 到 stop-1 的整数序列。
stu_ids = np.arange(1001, 1006)
courses = ['语文', '数学', '英语']

# 创建DataFrame对象
dataFrame1 = pd.DataFrame(data=scores, columns=courses, index=stu_ids)
print(dataFrame1)
"""
      语文  数学  英语
1001  65  85  67
1002  87  72  60
1003  82  86  98
1004  69  90  91
1005  79  80  61
"""

# ⏹通过字典创建DataFrame对象
scores = {
    '语文': [62, 72, 93, 88, 93],
    '数学': [95, 65, 86, 66, 87],
    '英语': [66, 75, 82, 69, 82],
}
stu_ids = np.arange(1001, 1006)
dataFrame2 = pd.DataFrame(data=scores, index=stu_ids)
print(dataFrame2)

# ⏹读取csv文件创建DataFrame对象
# Path(__file__).parent 代表当前 Python 文件所在的目录
csvFilePath = Path(__file__).parent / "data" / "2018年北京积分落户数据.csv"
# 指定id列作为索引列
dataFrame3 = pd.read_csv(csvFilePath, index_col='id')
print(dataFrame3)

# ⏹读取Excel文件创建DataFrame对象
excelFilePath = Path(__file__).parent / "data" / "2022年股票数据.xlsx"
# 读取Excel的功能依赖 openpyxl 模块，需要手动安装
# Excel文件有多个Sheet页的话，需要手动指定读取的Sheet页
dataFrame4 = pd.read_excel(excelFilePath, sheet_name='AMZN', index_col='Date')
print(dataFrame4)

"""
    ⏹通过 pymysql 模块创建一个MySQL数据库的连接对象
    💥注意: 虽然也能连接, 但是 pandas 更推荐使用 【SQLAlchemy】的ORM库去连接
"""
conn = pymysql.connect(
    host='localhost', port=3306,
    user='root', password='mysql',
    database='myblog', charset='utf8mb4'
)
# 通过SQL从数据库二维表读取数据创建DataFrame
dataFrame5 = pd.read_sql('select * from tb_website', conn, index_col='id')
print(dataFrame5)

# ⏹通过 SQLAlchemy 的ORM框架连接数据库
mysqlEngine = create_engine('mysql+pymysql://root:mysql@localhost:3306/myblog')
# 直接通过表名加载整张表的数据
dataFrame6 = pd.read_sql('tb_website', mysqlEngine, index_col='id')
print(dataFrame6)
print('\033[91m===================================================\033[0m')

# 可通过下面的方式关闭与数据库的连接
mysqlEngine.connect().close()