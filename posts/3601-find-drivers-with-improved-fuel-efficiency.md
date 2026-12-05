---
title: "3601. 寻找燃油效率提升的驾驶员"
problem_id: "3601"
slug: "find-drivers-with-improved-fuel-efficiency"
difficulty: "中等"
category: "数据库"
tags: ["数据库"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-drivers-with-improved-fuel-efficiency/"
generated: "2026-12-05"
---

# 3601. 寻找燃油效率提升的驾驶员

> **难度**：中等　**主题**：数据库　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-drivers-with-improved-fuel-efficiency/)

## 一、题意与约束

表：`drivers`

```
+-------------+---------+
| Column Name | Type |
+-------------+---------+
| driver_id | int |
| driver_name | varchar |
+-------------+---------+
driver_id 是这张表的唯一主键。
每一行都包含一个司机的信息。
```

表：`trips`

```
+---------------+---------+
| Column Name | Type |
+---------------+---------+
| trip_id | int |
| driver_id | int |
| trip_date | date |
| distance_km | decimal |
| fuel_consumed | decimal |
+---------------+---------+
trip_id 是这张表的唯一主键。
每一行表示一名司机完成的一次行程，包括该次行程行驶的距离和消耗的燃油量。
```

编写一个解决方案，通过 <strong>比较</strong> 司机在 <strong>上半年</strong> 和 <strong>下半年</strong> 的 <strong>平均燃油效率</strong> 来找出 <strong>燃油效率有所提高</strong> 的司机。

- 通过 `distance_km / fuel_consumed` 计算 <strong>每次</strong> 行程的 <strong>燃油效率</strong>。

- <strong>上半年：</strong>一月到六月，<strong>下半年：</strong>七月到十二月

- 只包含在上半年和下半年都有行程的司机

- 通过（`second_half_avg - first_half_avg`）计算 <strong>提升效率</strong>。

- 将所有结果 <strong>四舍五入</strong> 到小数点后 `2` 位

返回结果表按提升效率 <strong>降序</strong> 排列，然后按司机姓名 <strong>升序</strong> 排列。

结果格式如下所示。

<strong>示例：</strong>

<strong>输入：</strong>

drivers 表：

```
+-----------+---------------+
| driver_id | driver_name |
+-----------+---------------+
| 1 | Alice Johnson |
| 2 | Bob Smith |
| 3 | Carol Davis |
| 4 | David Wilson |
| 5 | Emma Brown |
+-----------+---------------+
```

trips 表：

```
+---------+-----------+------------+-------------+---------------+
| trip_id | driver_id | trip_date | distance_km | fuel_consumed |
+---------+-----------+------------+-------------+---------------+
| 1 | 1 | 2023-02-15 | 120.5 | 10.2 |
| 2 | 1 | 2023-03-20 | 200.0 | 16.5 |
| 3 | 1 | 2023-08-10 | 150.0 | 11.0 |
| 4 | 1 | 2023-09-25 | 180.0 | 12.5 |
| 5 | 2 | 2023-01-10 | 100.0 | 9.0 |
| 6 | 2 | 2023-04-15 | 250.0 | 22.0 |
| 7 | 2 | 2023-10-05 | 200.0 | 15.0 |
| 8 | 3 | 2023-03-12 | 80.0 | 8.5 |
| 9 | 3 | 2023-05-18 | 90.0 | 9.2 |
| 10 | 4 | 2023-07-22 | 160.0 | 12.8 |
| 11 | 4 | 2023-11-30 | 140.0 | 11.0 |
| 12 | 5 | 2023-02-28 | 110.0 | 11.5 |
+---------+-----------+------------+-------------+---------------+
```

<strong>输出：</strong>

```
+-----------+---------------+------------------+-------------------+------------------------+
| driver_id | driver_name | first_half_avg | second_half_avg | efficiency_improvement |
+-----------+---------------+------------------+-------------------+------------------------+
| 2 | Bob Smith | 11.24 | 13.33 | 2.10 |
| 1 | Alice Johnson | 11.97 | 14.02 | 2.05 |
+-----------+---------------+------------------+-------------------+------------------------+
```

<strong>解释：</strong>

- <strong>Alice Johnson (driver_id = 1):</strong>

- 上半年行程（一月到六月）：Feb 15 (120.5/10.2 = 11.81), Mar 20 (200.0/16.5 = 12.12)

- 上半年平均效率：(11.81 + 12.12) / 2 = 11.97

- 下半年行程（七月到十二月）：Aug 10 (150.0/11.0 = 13.64), Sep 25 (180.0/12.5 = 14.40)

- 下半年平均效率：(13.64 + 14.40) / 2 = 14.02

- 效率提升：14.02 - 11.97 = 2.05

- <strong>Bob Smith (driver_id = 2):</strong>

- 上半年行程：Jan 10 (100.0/9.0 = 11.11), Apr 15 (250.0/22.0 = 11.36)

- 上半年平均效率：(11.11 + 11.36) / 2 = 11.24

- 下半年行程：Oct 5 (200.0/15.0 = 13.33)

- 下半年平均效率：13.33

- 效率提升：13.33 - 11.24 = 2.10（舍入到 2 位小数）

- <strong>未包含的司机：</strong>

- Carol Davis (driver_id = 3)：只有上半年的行程（三月，五月）

- David Wilson (driver_id = 4)：只有下半年的行程（七月，十一月）

- Emma Brown (driver_id = 5)：只有上半年的行程（二月）

输出表按提升效率降序排列，然后按司机名字升序排列。

## 二、思考过程

先抓住题目的对象与目标：**寻找燃油效率提升的驾驶员**。它被标记为「数据库」，难度为「中等」。

第一层思考：先把业务条件翻译成关系代数：选择（WHERE）、连接（JOIN）、分组（GROUP BY）、聚合（SUM/COUNT）。再用窗口函数处理组内顺序。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **数据库**。形式化建模如下：

把查询写成关系代数：选择 $\sigma$、投影 $\pi$、连接 $\bowtie$、分组聚合 $\gamma$。窗口函数在分区 $P$ 内按序 $O$ 编号：
$$rank_i=1+\#\lbrace j\in P: o_j\prec o_i\rbrace.$$
它避免自连接，把组内排名降到一次排序。

![数据库结构示意图](../assets/diagrams/database.svg)

*图：分组与窗口：同键行归约，窗口函数保留行。*

## 四、算法设计

1. 筛选行
2. 连接/分组
3. 窗口排名或聚合
4. 排序输出

## 五、代码实现

```python3
import pandas as pd
from decimal import Decimal, ROUND_HALF_UP

def r2(x):
    return float(Decimal(str(x)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP))

def find_improved_efficiency_drivers(drivers: pd.DataFrame, trips: pd.DataFrame) -> pd.DataFrame:
    t = trips.copy()
    t['trip_date'] = pd.to_datetime(t['trip_date'])
    t['eff'] = t['distance_km']/t['fuel_consumed']
    t['half'] = t['trip_date'].dt.month.apply(lambda x: 1 if x<=6 else 2)
    g = t.groupby(['driver_id','half'])['eff'].mean().unstack().dropna(subset=[1,2])
    g['first_raw'] = g[1]; g['second_raw'] = g[2]
    g['improve_raw'] = g['second_raw']-g['first_raw']
    r = drivers.merge(g.reset_index(), on='driver_id')
    r = r[r['improve_raw']>0]
    r = r.sort_values(['improve_raw','driver_name'], ascending=[False,True])
    r['first_half_avg'] = r['first_raw'].apply(r2)
    r['second_half_avg'] = r['second_raw'].apply(r2)
    r['efficiency_improvement'] = r['improve_raw'].apply(r2)
    return r[['driver_id','driver_name','first_half_avg','second_half_avg','efficiency_improvement']].reset_index(drop=True)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 没有显式循环，逻辑由常数次分支或库函数完成 |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 5 行 `return float(Decimal(str(x)).quantize(Decimal('0.01'), rounding=`；第 21 行 `return r[['driver_id','driver_name','first_half_avg','second_hal` |

代码的骨架是“维护 数据库 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

GROUP BY 将同键行放入同一组，聚合函数对组内全部行归约；窗口函数不折叠行，只追加组内排名。

## 八、复杂度分析

- **时间**：取决于表规模、索引与连接方式；目标为一次扫描/一次分组
- **空间**：结果集大小

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- NULL 与空串
- 分组键的重复
- 并列名次的处理

## 十、算法地图

```mermaid
flowchart LR
    A["读题：寻找燃油效率提升的驾驶员"] --> B["抽象：数据库"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数据库** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

