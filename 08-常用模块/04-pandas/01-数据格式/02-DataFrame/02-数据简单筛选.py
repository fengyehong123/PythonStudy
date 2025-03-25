import pandas as pd
# SQLAlchemy 是 Python 的一个 SQL 工具包 和 ORM(对象关系映射)库, 用于与数据库进行交互。
from sqlalchemy import create_engine

# ⏹通过 SQLAlchemy 的ORM框架连接数据库
mysqlEngine = create_engine('mysql+pymysql://root:mysql@localhost:3306/myblog')

# 读取表中的数据
tb_website = pd.read_sql_table('tb_website', mysqlEngine, index_col='id')
# 通过 .info() 方法来帮助了解 DataFrame 的相关信息
tb_website.info()
"""
<class 'pandas.core.frame.DataFrame'>
Index: 4 entries, 1 to 4
Data columns (total 5 columns):
 #   Column           Non-Null Count  Dtype
---  ------           --------------  -----
 0   cate_id          4 non-null      int64
 1   name             4 non-null      object
 2   update_time      4 non-null      datetime64[ns]
 3   website          4 non-null      object
 4   web_category_id  4 non-null      int64
dtypes: datetime64[ns](1), int64(2), object(2)
memory usage: 192.0+ bytes
"""
print('\033[91m===================================================\033[0m')

# ⏹查看头部的数据, 默认显示5条, 此处指定显示4条
print(tb_website.head(4))
"""
    cate_id  name         update_time                         website  web_category_id
id
1         2   大眼仔 2019-10-03 14:45:50         http://www.dayanzai.me/                2
2         2   萝卜周 2019-10-03 14:45:51     http://www.carrotchou.blog/                2
3         3  正版中国 2019-10-03 14:45:52           https://getitfree.cn/                3
4         3  低价软件 2019-10-03 14:45:53  https://win10app.vector.co.jp/                3
"""
print('\033[91m===================================================\033[0m')

# ⏹也有 tail 方法
# print(tb_website.tail(4))

# ⏹获取 DataFrame 的指定列, 获取到的实际上是一个 Series对象
# 事实上, DataFrame对象就是将多个Series对象组合到一起的结果。
print(tb_website['website'])
"""
id
1           http://www.dayanzai.me/
2       http://www.carrotchou.blog/
3             https://getitfree.cn/
4    https://win10app.vector.co.jp/
5                 https://cctv.com/
6             http://www.nri.co.jp/
Name: website, dtype: object
"""
print('\033[91m===================================================\033[0m')

# 获取DataFrame的某一行, 可以使用整数索引或我们自定义设置的索引, 此处使用整数索引
print(tb_website.iloc[1])
"""
cate_id                                      2
name                                       萝卜周
update_time                2019-10-03 14:45:51
website            http://www.carrotchou.blog/
web_category_id                              2
Name: 2, dtype: object
"""
print('\033[91m===================================================\033[0m')

# 获取多个列
print(tb_website[['name', 'website']])
"""
    name                         website
id
1    大眼仔         http://www.dayanzai.me/
2    萝卜周     http://www.carrotchou.blog/
3   正版中国           https://getitfree.cn/
4   低价软件  https://win10app.vector.co.jp/
5   CCTV               https://cctv.com/
6    NRI           http://www.nri.co.jp/
"""
print('\033[91m===================================================\033[0m')

# 获取多个行
print(tb_website.iloc[[1, 3]])
"""
    cate_id  name         update_time                         website  web_category_id
id
2         2   萝卜周 2019-10-03 14:45:51     http://www.carrotchou.blog/                2
4         3  低价软件 2019-10-03 14:45:53  https://win10app.vector.co.jp/                3
"""
print('\033[91m===================================================\033[0m')

# 如果要获取或修改DataFrame 对象某个单元格的数据，需要同时指定行和列的索引
# 获取索引为2的行的name列的数据
print(tb_website.loc[2, 'name'])  # 萝卜周
print('\033[91m===================================================\033[0m')

# 可以通过指定行索引和列名的方式修改指定单元格的数据
tb_website.loc[2, 'name'] = '贾飞天'
print(tb_website.loc[2])
"""
cate_id                                      2
name                                       贾飞天
update_time                2019-10-03 14:45:51
website            http://www.carrotchou.blog/
web_category_id                              2
Name: 2, dtype: object
"""
print('\033[91m===================================================\033[0m')

# 通过切片的方式来获取多行多列
print(tb_website.iloc[2:4])
"""
    cate_id  name         update_time                         website  web_category_id
id
3         3  正版中国 2019-10-03 14:45:52           https://getitfree.cn/                3
4         3  低价软件 2019-10-03 14:45:53  https://win10app.vector.co.jp/                3
"""
print('\033[91m===================================================\033[0m')

# 跟ndarray和Series一样，我们可以通过布尔索引对DataFrame对象进行数据筛选
print(tb_website[tb_website.cate_id > 2])
"""
    cate_id  name         update_time                         website  web_category_id
id
3         3  正版中国 2019-10-03 14:45:52           https://getitfree.cn/                3
4         3  低价软件 2019-10-03 14:45:53  https://win10app.vector.co.jp/                3
5         3  CCTV 2025-03-12 07:44:15               https://cctv.com/                2
6         3   NRI 2025-02-26 07:45:01           http://www.nri.co.jp/                3
"""
print('\033[91m===================================================\033[0m')

# 还可以组合多个条件来进行数据筛选
filterConditionBool = (tb_website.cate_id > 2) & (tb_website.web_category_id > 2)
print(tb_website[filterConditionBool])
"""
    cate_id  name         update_time                         website  web_category_id
id
3         3  正版中国 2019-10-03 14:45:52           https://getitfree.cn/                3
4         3  低价软件 2019-10-03 14:45:53  https://win10app.vector.co.jp/                3
6         3   NRI 2025-02-26 07:45:01           http://www.nri.co.jp/                3
"""
print('\033[91m===================================================\033[0m')

"""
    除了使用布尔索引, DataFrame对象的query方法也可以实现数据筛选, query方法的参数是一个字符串
    它代表了筛选数据使用的表达式, 而且更符合 Python 程序员的使用习惯。
"""
filterConditionStr = 'cate_id > 2 and web_category_id > 2'
print(tb_website.query(filterConditionStr))
"""
    cate_id  name         update_time                         website  web_category_id
id
3         3  正版中国 2019-10-03 14:45:52           https://getitfree.cn/                3
4         3  低价软件 2019-10-03 14:45:53  https://win10app.vector.co.jp/                3
6         3   NRI 2025-02-26 07:45:01           http://www.nri.co.jp/                3
"""

# 可通过下面的方式关闭与数据库的连接
mysqlEngine.connect().close()