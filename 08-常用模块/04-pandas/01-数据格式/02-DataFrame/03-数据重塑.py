import pandas as pd
from pathlib import Path

# ⏹获取csv文件的路径对象
emp_df1_path = Path(__file__).parent / "data" / "emp_df1.csv"
emp_df2_path = Path(__file__).parent / "data" / "emp_df2.csv"

# ⏹读取csv文件, 获取员工数据, 创建DataFrame对象
emp_df1 = pd.read_csv(emp_df1_path, index_col='eno')
emp_df2 = pd.read_csv(emp_df2_path, index_col='eno')

"""
    有的时候，我们做数据分析需要的原始数据可能并不是来自一个地方，但实际工作可能需要我们把他们的数据整合到一起。
    例如 emp_df1 和 emp_df2 都是员工数据，而且数据结构完全一致，
    此时可使用 concat函数 实现两个或多个DataFrame的数据拼接
"""
# ⏹合并两个DataFrame
all_emp_df = pd.concat([emp_df1, emp_df2])
# 只打印前4行
print(all_emp_df.head(4))
"""
     ename  job     mgr   sal    comm   dno      
eno                                              
1359   胡一刀  销售员  3344.0  1800   200.0  30.0
2056    乔峰  分析师  7800.0  5000  1500.0  20.0 
3088   李莫愁  设计师  2056.0  3500   800.0  20.0
3211   张无忌  程序员  2056.0  3200     NaN  20.0
"""
print('\033[91m===================================================\033[0m')

# 读取csv文件数据，创建部门的DataFrame
dept_df_path = Path(__file__).parent / "data" / "dept_df.csv"
dept_df = pd.read_csv(dept_df_path, index_col='dno')
print(dept_df)
print('\033[91m===================================================\033[0m')

"""
    我们将emp_df1 和 emp_df2 的员工数据合并到了一起，
    并且获取到了 dept_df 的部门数据
    接下来可以通过 merge函数 将员工表和部门表的数据合并到一个 DataFrame 中
"""
# 先使用reset_index方法重新设置all_emp_df的索引，这样eno 不再是索引而是一个普通列
# reset_index方法的inplace参数设置为True表示，重置索引的操作直接在all_emp_df上执行，而不是返回修改后的新对象。
all_emp_df.reset_index(inplace=True)

# 指定merge对象为 all_emp_df 和 dept_df, 同时指定两个 DataFrame 通过 dno列 进行关联，关联的方式为 inner
# 这种写法和SQL进行内关联的方式很相似
print((pd.merge(all_emp_df, dept_df, how='inner', on='dno')).head(4))
"""
    eno ename  job     mgr   sal    comm   dno dname dloc
0  1359   胡一刀  销售员  3344.0  1800   200.0  30.0   销售部   重庆
1  2056    乔峰  分析师  7800.0  5000  1500.0  20.0   研发部   成都
2  3088   李莫愁  设计师  2056.0  3500   800.0  20.0   研发部   成都
3  3211   张无忌  程序员  2056.0  3200     NaN  20.0   研发部   成都
"""
print('\033[91m===================================================\033[0m')

# 指定使用右连接，因为 all_emp_df 中的数据并没有 dno 为40的数据，所以最后一行前几列都表示为 NaN
print((pd.merge(all_emp_df, dept_df, how='right', on='dno')).tail(4))
"""
       eno ename   job     mgr      sal    comm   dno dname dloc
15  9900.0   陈小刀   分析师  9800.0  10000.0  1200.0  20.0   研发部   成都
16  1359.0   胡一刀   销售员  3344.0   1800.0   200.0  30.0   销售部   重庆
17  3344.0    黄蓉  销售主管  7800.0   3000.0   800.0  30.0   销售部   重庆
18     NaN   NaN   NaN     NaN      NaN     NaN  40.0   运维部   深圳
"""
