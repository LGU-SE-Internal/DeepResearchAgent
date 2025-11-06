#!/usr/bin/env python3
"""
示例：使用 python_interpreter_tool 读取和处理文件

这个脚本展示了如何使用 python_interpreter_tool 来：
1. 读取 Parquet 文件
2. 读取 CSV 文件
3. 读取 JSON 文件
4. 处理和分析数据
5. 写入文件
"""

import asyncio
from pathlib import Path
from src.tools.python_interpreter import PythonInterpreterTool


async def example_read_parquet():
    """示例 1：读取 Parquet 文件"""
    print("=" * 80)
    print("示例 1：读取 Parquet 文件")
    print("=" * 80)

    tool = PythonInterpreterTool()

    code = """
import pandas as pd
from pathlib import Path

# 读取 parquet 文件
parquet_file = Path("/path/to/your/file.parquet")
if parquet_file.exists():
    df = pd.read_parquet(parquet_file)
    print(f"数据形状: {df.shape}")
    print(f"列名: {list(df.columns)}")
    print(f"前 5 行:\\n{df.head()}")
else:
    print(f"文件不存在: {parquet_file}")
"""

    result = await tool.forward(code)
    print(f"输出:\n{result.output}")
    if result.error:
        print(f"错误: {result.error}")


async def example_read_csv():
    """示例 2：读取 CSV 文件"""
    print("\n" + "=" * 80)
    print("示例 2：读取 CSV 文件")
    print("=" * 80)

    tool = PythonInterpreterTool()

    code = """
import pandas as pd
from pathlib import Path

# 读取 CSV 文件
csv_file = Path("/path/to/your/file.csv")
if csv_file.exists():
    df = pd.read_csv(csv_file)
    print(f"数据形状: {df.shape}")
    print(f"数据类型:\\n{df.dtypes}")
    print(f"统计信息:\\n{df.describe()}")
else:
    print(f"文件不存在: {csv_file}")
"""

    result = await tool.forward(code)
    print(f"输出:\n{result.output}")
    if result.error:
        print(f"错误: {result.error}")


async def example_data_analysis():
    """示例 3：数据分析"""
    print("\n" + "=" * 80)
    print("示例 3：数据分析")
    print("=" * 80)

    tool = PythonInterpreterTool()

    code = """
import pandas as pd
import numpy as np

# 创建示例数据
data = {
    'name': ['Alice', 'Bob', 'Charlie', 'David', 'Eve'],
    'age': [25, 30, 35, 40, 28],
    'salary': [50000, 60000, 75000, 80000, 55000]
}
df = pd.DataFrame(data)

# 数据分析
print("数据概览:")
print(df)
print(f"\\n平均年龄: {df['age'].mean():.2f}")
print(f"平均薪资: {df['salary'].mean():.2f}")
print(f"\\n按年龄排序:")
print(df.sort_values('age'))
"""

    result = await tool.forward(code)
    print(f"输出:\n{result.output}")
    if result.error:
        print(f"错误: {result.error}")


async def example_write_file():
    """示例 4：写入文件"""
    print("\n" + "=" * 80)
    print("示例 4：写入文件")
    print("=" * 80)

    tool = PythonInterpreterTool()

    code = """
import pandas as pd
import json
from pathlib import Path

# 创建数据
data = {
    'name': ['Alice', 'Bob', 'Charlie'],
    'age': [25, 30, 35],
    'city': ['New York', 'London', 'Paris']
}
df = pd.DataFrame(data)

# 写入 CSV
csv_path = Path("output.csv")
df.to_csv(csv_path, index=False)
print(f"CSV 文件已写入: {csv_path}")

# 写入 JSON
json_path = Path("output.json")
with open(json_path, 'w') as f:
    json.dump(data, f, indent=2)
print(f"JSON 文件已写入: {json_path}")

# 写入 Parquet
parquet_path = Path("output.parquet")
df.to_parquet(parquet_path, index=False)
print(f"Parquet 文件已写入: {parquet_path}")
"""

    result = await tool.forward(code)
    print(f"输出:\n{result.output}")
    if result.error:
        print(f"错误: {result.error}")


async def example_file_operations():
    """示例 5：文件系统操作"""
    print("\n" + "=" * 80)
    print("示例 5：文件系统操作")
    print("=" * 80)

    tool = PythonInterpreterTool()

    code = """
from pathlib import Path
import os

# 列出目录中的文件
data_dir = Path("./data")
if data_dir.exists():
    print(f"目录 {data_dir} 中的文件:")
    for file in data_dir.glob("*"):
        print(f"  - {file.name} ({file.stat().st_size} bytes)")
else:
    print(f"目录不存在: {data_dir}")

# 获取当前工作目录
cwd = Path.cwd()
print(f"\\n当前工作目录: {cwd}")

# 检查文件是否存在
test_file = Path("test.txt")
print(f"\\n文件 {test_file} 存在: {test_file.exists()}")
"""

    result = await tool.forward(code)
    print(f"输出:\n{result.output}")
    if result.error:
        print(f"错误: {result.error}")


async def example_parquet_with_filtering():
    """示例 6：读取和过滤 Parquet 文件"""
    print("\n" + "=" * 80)
    print("示例 6：读取和过滤 Parquet 文件")
    print("=" * 80)

    tool = PythonInterpreterTool()

    code = """
import pandas as pd
from pathlib import Path

# 创建示例 parquet 文件
data = {
    'id': [1, 2, 3, 4, 5],
    'name': ['Alice', 'Bob', 'Charlie', 'David', 'Eve'],
    'score': [85, 92, 78, 88, 95],
    'department': ['Sales', 'IT', 'HR', 'IT', 'Sales']
}
df = pd.DataFrame(data)

# 保存为 parquet
parquet_file = Path("sample.parquet")
df.to_parquet(parquet_file, index=False)
print(f"已创建示例文件: {parquet_file}")

# 读取 parquet 文件
df_read = pd.read_parquet(parquet_file)
print(f"\\n原始数据 ({len(df_read)} 行):")
print(df_read)

# 过滤数据
high_score = df_read[df_read['score'] > 85]
print(f"\\n分数 > 85 的记录:")
print(high_score)

# 按部门分组统计
print(f"\\n按部门统计:")
print(df_read.groupby('department')['score'].agg(['mean', 'count']))
"""

    result = await tool.forward(code)
    print(f"输出:\n{result.output}")
    if result.error:
        print(f"错误: {result.error}")


async def main():
    """运行所有示例"""
    print("\n")
    print("╔" + "=" * 78 + "╗")
    print("║" + " " * 78 + "║")
    print("║" + "Python Interpreter Tool 使用示例".center(78) + "║")
    print("║" + " " * 78 + "║")
    print("╚" + "=" * 78 + "╝")

    # 运行示例
    await example_data_analysis()
    await example_write_file()
    await example_file_operations()
    await example_parquet_with_filtering()

    print("\n" + "=" * 80)
    print("所有示例完成！")
    print("=" * 80)


if __name__ == "__main__":
    asyncio.run(main())
