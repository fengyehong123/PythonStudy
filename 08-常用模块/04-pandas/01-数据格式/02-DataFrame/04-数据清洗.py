import pandas as pd
from pathlib import Path

# ⏹读取csv文件, 获取员工数据, 创建DataFrame对象
emp_df1_path = Path(__file__).parent / "data" / "emp_df1.csv"
emp_df1 = pd.read_csv(emp_df1_path, index_col='eno')
print(emp_df1)
"""
     ename   job     mgr   sal    comm   dno
eno
1359   胡一刀   销售员  3344.0  1800   200.0  30.0
2056    乔峰   分析师  7800.0  5000  1500.0  20.0
3088   李莫愁   设计师  2056.0  3500   800.0  20.0
3211   张无忌   程序员  2056.0  3200     NaN  20.0
3233   丘处机   程序员  2056.0  3400     NaN  20.0
3244   欧阳锋   程序员  3088.0  3200     NaN  20.0
3251   张翠山   程序员  2056.0  4000     NaN  20.0
3344    黄蓉  销售主管  7800.0  3000   800.0  30.0
3577    杨过    会计  5566.0  2200     NaN  10.0
3588   朱九真    会计  5566.0  2500     NaN  10.0
4466   苗人凤   销售员  3344.0  2500     NaN   NaN
"""
print('\033[91m===================================================\033[0m')

"""
    ⏹通常, 我们从 Excel、CSV 或数据库中获取到的数据并不是非常完美的，里面可能因为系统或人为的原因混入了重复值或异常值，也可能在某些字段上存在缺失值；
    再者, DataFrame中的数据也可能存在格式不统一、量纲不统一等各种问题。
    因此, 在开始数据分析之前，对数据进行清洗就显得特别重要。
"""
# ⏹可以使用DataFrame对象的 isnull 或 isna 方法来找出数据表中的缺失值
# 缺失值会被标记为 True, 非空的值会被标记为 False
print(emp_df1.isnull())
"""
      ename    job    mgr    sal   comm    dno
eno
1359  False  False  False  False  False  False
2056  False  False  False  False  False  False
3088  False  False  False  False  False  False
3211  False  False  False  False   True  False
3233  False  False  False  False   True  False
3244  False  False  False  False   True  False
3251  False  False  False  False   True  False
3344  False  False  False  False  False  False
3577  False  False  False  False   True  False
3588  False  False  False  False   True  False
4466  False  False  False  False   True   True
"""
print('\033[91m===================================================\033[0m')

# ⏹notnull和notna方法可以将非空的值标记为True。
print(emp_df1.notnull())
"""
      ename   job   mgr   sal   comm    dno
eno
1359   True  True  True  True   True   True
2056   True  True  True  True   True   True
3088   True  True  True  True   True   True
3211   True  True  True  True  False   True
3233   True  True  True  True  False   True
3244   True  True  True  True  False   True
3251   True  True  True  True  False   True
3344   True  True  True  True   True   True
3577   True  True  True  True  False   True
3588   True  True  True  True  False   True
4466   True  True  True  True  False  False
"""
print('\033[91m===================================================\033[0m')

"""
    ⏹如果想要删除空值的话, 可以使用 DataFrame对象 的dropna方法
    该方法的axis参数可以指定当遇到空值的时候, 删除整行还是整列
    默认情况下是删除整行

    💥注意💥
    DataFrame对象的很多方法都有一个名为inplace的参数, 该参数的默认值为False, 表示我们的操作不会修改原来的DataFrame对象
    而是将处理后的结果通过一个新的DataFrame对象返回。
    如果将该参数的值设置为True, 那么我们的操作就会在原来的DataFrame上面直接修改, 方法的返回值为None。
    例如, 下面的操作并没有修改emp_df, 而是返回了一个新的DataFrame对象。
"""
print(emp_df1.dropna())
"""
     ename   job     mgr   sal    comm   dno
eno
1359   胡一刀   销售员  3344.0  1800   200.0  30.0
2056    乔峰   分析师  7800.0  5000  1500.0  20.0
3088   李莫愁   设计师  2056.0  3500   800.0  20.0
3344    黄蓉  销售主管  7800.0  3000   800.0  30.0
"""
print('\033[91m===================================================\033[0m')

# ⏹指定当遇到空值的时候, 手动指定删除整列
print(emp_df1.dropna(axis=1))
"""
     ename   job     mgr   sal
eno
1359   胡一刀   销售员  3344.0  1800
2056    乔峰   分析师  7800.0  5000
3088   李莫愁   设计师  2056.0  3500
3211   张无忌   程序员  2056.0  3200
3233   丘处机   程序员  2056.0  3400
3244   欧阳锋   程序员  3088.0  3200
3251   张翠山   程序员  2056.0  4000
3344    黄蓉  销售主管  7800.0  3000
3577    杨过    会计  5566.0  2200
3588   朱九真    会计  5566.0  2500
4466   苗人凤   销售员  3344.0  2500
"""
print('\033[91m===================================================\033[0m')

"""
    在某些特定的场景下, 我们可以对空值进行填充, 对应的方法是fillna
    填充空值时可以使用指定的值 (通过value参数进行指定)
    也可以用表格中前一个单元格 (通过设置参数method=ffill) 或后一个单元格(通过设置参数method=bfill)的值进行填充
"""
print(emp_df1.fillna(value='-'))
"""
     ename   job     mgr   sal    comm   dno
eno
1359   胡一刀   销售员  3344.0  1800   200.0  30.0
2056    乔峰   分析师  7800.0  5000  1500.0  20.0
3088   李莫愁   设计师  2056.0  3500   800.0  20.0
3211   张无忌   程序员  2056.0  3200       -  20.0
3233   丘处机   程序员  2056.0  3400       -  20.0
3244   欧阳锋   程序员  3088.0  3200       -  20.0
3251   张翠山   程序员  2056.0  4000       -  20.0
3344    黄蓉  销售主管  7800.0  3000   800.0  30.0
3577    杨过    会计  5566.0  2200       -  10.0
3588   朱九真    会计  5566.0  2500       -  10.0
4466   苗人凤   销售员  3344.0  2500       -     -
"""