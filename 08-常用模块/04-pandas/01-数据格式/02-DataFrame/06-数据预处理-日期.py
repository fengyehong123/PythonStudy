import pandas as pd
from pathlib import Path

# 读取Excel文件
sales_df = pd.read_excel(
    Path(__file__).parent / "data" / "2020年销售数据.xlsx",
    usecols=['销售日期', '销售区域', '销售渠道', '品牌', '销售额']
)
sales_df.info()
print('\033[91m===================================================\033[0m')

"""
    在 sales_df['销售日期'].dt.month 中, dt 代表 datetime 访问器 (.dt accessor), 用于对 datetime 类型的列 进行操作。
    
    ⏹dt 的作用
    前提: sales_df['销售日期'] 必须是 datetime 类型(datetime64)。
    dt 访问器 提供了一些常见的日期/时间属性，比如：
        .dt.year → 获取年份
        .dt.month → 获取月份(1-12)
        .dt.day → 获取日期(1-31)
        .dt.weekday → 获取星期(0=星期一, 6=星期日)
        .dt.hour → 获取小时数
        .dt.minute → 获取分钟数
        .dt.second → 获取秒数
"""
# 获取销售日期所属的月份
print(sales_df['销售日期'].dt.month)
"""
0        1
1        1
2        1
3        1
4        1
        ..
1940    12
1941    12
1942    12
1943    12
1944    12
Name: 销售日期, Length: 1945, dtype: int32
"""
print('\033[91m===================================================\033[0m')

# 添加指定的 【月份】【季度】【星期】 列
sales_df['月份'] = sales_df['销售日期'].dt.month
sales_df['季度'] = sales_df['销售日期'].dt.quarter
sales_df['星期'] = sales_df['销售日期'].dt.weekday
"""
    ⏹日期时间类型的Series对象的dt 属性, 获得一个访问日期时间的对象, 通过该对象的year、month、quarter、hour等属性
    就可以获取到年、月、季度、小时等时间信息, 获取到的仍然是一个Series对象, 它包含了一组时间信息
    所以我们通常也将这个dt属性称为【日期时间向量】
"""
print(sales_df.head(5))
"""
        销售日期 销售区域 销售渠道   品牌    销售额  月份  季度  星期
0 2020-01-01   上海  拼多多  八匹马   8217   1   1   2
1 2020-01-01   上海   抖音  八匹马   6351   1   1   2
2 2020-01-01   上海   天猫  八匹马  14365   1   1   2
3 2020-01-01   上海   天猫  八匹马   2366   1   1   2
4 2020-01-01   上海   天猫  皮皮虾  15189   1   1   2
"""