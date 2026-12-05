---
title: "3705. 寻找黄金时段客户"
problem_id: "3705"
slug: "find-golden-hour-customers"
difficulty: "中等"
category: "综合算法"
tags: []
language: "Python 3"
source: "https://leetcode.cn/problems/find-golden-hour-customers/"
generated: "2026-12-05"
---

# 3705. 寻找黄金时段客户

> **难度**：中等　**主题**：算法　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-golden-hour-customers/)

## 一、题意与约束

表：`restaurant_orders`

```
+------------------+----------+
| Column Name | Type | 
+------------------+----------+
| order_id | int |
| customer_id | int |
| order_timestamp | datetime |
| order_amount | decimal |
| payment_method | varchar |
| order_rating | int |
+------------------+----------+
order_id 是这张表的唯一主键。
payment_method 可以是 cash，card 或 app。
order_rating 在 1 到 5 之间，其中 5 是最佳（如果没有评分则是 NULL）。
order_timestamp 同时包含日期和时间信息。
```

编写一个解决方案来寻找 <strong>黄金时间客户</strong> - 高峰时段持续订购且满意度高的客户。客户若满足以下所有条件，则被视为 <strong>黄金时段客户</strong>：

- 进行 <strong>至少</strong> `3` 笔订单。

- 他们有 <strong>至少</strong> `60%` 的订单在 <strong>高峰时间</strong> 中（`11:00`-`14:00` 或 `18:00`-`21:00`）。

- 他们的 <strong>平均评分</strong> 至少为 `4.0`，四舍五入到小数点后 `2` 位。

- 已评价至少 `50%` 的订单。

返回结果表按 `average_rating` <strong>降序</strong> 排序，然后按 `customer_id` <strong>降序</strong>排序。

结果格式如下所示。

<strong>示例：</strong>

<strong>输入：</strong>

restaurant_orders 表：

```
+----------+-------------+---------------------+--------------+----------------+--------------+
| order_id | customer_id | order_timestamp | order_amount | payment_method | order_rating |
+----------+-------------+---------------------+--------------+----------------+--------------+
| 1 | 101 | 2024-03-01 12:30:00 | 25.50 | card | 5 |
| 2 | 101 | 2024-03-02 19:15:00 | 32.00 | app | 4 |
| 3 | 101 | 2024-03-03 13:45:00 | 28.75 | card | 5 |
| 4 | 101 | 2024-03-04 20:30:00 | 41.00 | app | NULL |
| 5 | 102 | 2024-03-01 11:30:00 | 18.50 | cash | 4 |
| 6 | 102 | 2024-03-02 12:00:00 | 22.00 | card | 3 |
| 7 | 102 | 2024-03-03 15:30:00 | 19.75 | cash | NULL |
| 8 | 103 | 2024-03-01 19:00:00 | 55.00 | app | 5 |
| 9 | 103 | 2024-03-02 20:45:00 | 48.50 | app | 4 |
| 10 | 103 | 2024-03-03 18:30:00 | 62.00 | card | 5 |
| 11 | 104 | 2024-03-01 10:00:00 | 15.00 | cash | 3 |
| 12 | 104 | 2024-03-02 09:30:00 | 18.00 | cash | 2 |
| 13 | 104 | 2024-03-03 16:00:00 | 20.00 | card | 3 |
| 14 | 105 | 2024-03-01 12:15:00 | 30.00 | app | 4 |
| 15 | 105 | 2024-03-02 13:00:00 | 35.50 | app | 5 |
| 16 | 105 | 2024-03-03 11:45:00 | 28.00 | card | 4 |
+----------+-------------+---------------------+--------------+----------------+--------------+
```

<strong>输出：</strong>

```
+-------------+--------------+----------------------+----------------+
| customer_id | total_orders | peak_hour_percentage | average_rating |
+-------------+--------------+----------------------+----------------+
| 103 | 3 | 100 | 4.67 |
| 101 | 4 | 100 | 4.67 |
| 105 | 3 | 100 | 4.33 |
+-------------+--------------+----------------------+----------------+
```

<strong>解释：</strong>

- <strong>客户 101：</strong>

- 总订单数：4（至少 3 笔）

- 高峰时间订单：4 笔中有 4 笔（12:30，19:15，13:45 和 20:30 在高峰时间）

- 高峰时间占比：100%（至少 60%）

- 已评分的订单：4 笔中有 3 笔（75% 评分完成率）

- 平均评分：(5+4+5)/3 = 4.67（至少 4.0）

- 结果：<strong>黄金时段客户</strong>

- <strong>客户 102</strong>:

- 总订单数：3（至少 3 笔）

- 高峰时间订单：3 笔中有 2 笔（11:30，12:00 都在高峰时间，但 15:30 不是）

- 高峰时间占比：2/3 = 66.67%（至少 60%）

- 已评分的订单：3 笔中有 2 笔（66.67% 评分完成率）

- 平均评分：(4+3)/2 = 3.5（少于 4.0）

- 结果：<strong>不是黄金时段客户</strong>（平均评分太低）

- <strong>客户 103</strong>:

- 总订单数：3（至少 3 笔）

- 高峰时间订单：3 笔中有 3 （19:00，20:45，18:30 都在傍晚高峰时间）

- 高峰时间占比：3/3 = 100%（至少 60%）

- 已评分的订单：3 笔中有 3 笔（100% 评分完成率）

- 平均评分：(5+4+5)/3 = 4.67（至少 4.0）

- 结果：<strong>黄金时段客户</strong>

- <strong>客户 104</strong>:

- 总订单数：3（至少 3 笔）

- 高峰时间订单：3 笔中有 0 笔（10:00，09:30，16:00 都不在高峰时间）

- 高峰时间占比：0/3 = 0%（至少 60%）

- 结果：<strong>不是黄金时段客户</strong>（高峰时段订单不足）

- <strong>客户 105</strong>:

- 总订单数：3（至少 3 笔）

- 高峰时间订单：3 笔中有 3 笔（12:15，13:00，11:45 都在中午高峰时间）

- 高峰时间占比：3/3 = 100%（至少 60%）

- 已评分的订单：3 笔中有 3 笔（100% 评分完成率）

- 平均评分：(4+5+4)/3 = 4.33（至少 4.0）

- 结果：<strong>黄金时段客户</strong>

结果表按 average_rating 降序排序，然后按 customer_id 降序排序。

## 二、思考过程

先抓住题目的对象与目标：**寻找黄金时段客户**。它被标记为「基础算法」，难度为「中等」。

第一层思考：先把输入、输出与约束形式化，再寻找可复用的子结构；用不变量约束每一步，最后检查边界与复杂度。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **综合算法**。形式化建模如下：

将问题抽象为状态空间 $(X,\to)$，解是一条从初始状态到目标状态的路径。若状态数为 $N$、平均分支为 $b$，朴素搜索代价约为 $O(b^d)$；利用记忆化或单调性可把已计算状态折叠为 $O(N)$。

![综合算法结构示意图](../assets/diagrams/general.svg)

*图：四步框架：形式化、建模、求解、验证。*

## 四、算法设计

1. 形式化输入输出
2. 选择状态表示
3. 迭代或递归求解
4. 验证边界

## 五、代码实现

```python3
import pandas as pd
from decimal import Decimal, ROUND_HALF_UP

def r2(x):
    return float(Decimal(str(x)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP))

def r0(x):
    return float(Decimal(str(x)).quantize(Decimal('1'), rounding=ROUND_HALF_UP))

def find_golden_hour_customers(restaurant_orders: pd.DataFrame) -> pd.DataFrame:
    d = restaurant_orders.copy()
    d['ts'] = pd.to_datetime(d['order_timestamp'])
    t = d['ts'].dt.time
    peak = ((t>=pd.Timestamp('11:00').time())&(t<pd.Timestamp('14:00').time())) | ((t>=pd.Timestamp('18:00').time())&(t<pd.Timestamp('21:00').time()))
    d['peak']=peak
    rows=[]
    for cid, grp in d.groupby('customer_id'):
        n=len(grp); p=int(grp['peak'].sum()); rated=int(grp['order_rating'].notna().sum())
        if n<3 or p/n < 0.6 or rated/n < 0.5: continue
        avg=grp.loc[grp['order_rating'].notna(),'order_rating'].mean()
        if avg<4.0: continue
        rows.append((cid,n,p*100.0/n,avg))
    r=pd.DataFrame(rows,columns=['customer_id','total_orders','pct_raw','avg_raw'])
    r=r.sort_values(['avg_raw','customer_id'],ascending=[False,False])
    r['peak_hour_percentage']=r['pct_raw'].apply(r0)
    r['average_rating']=r['avg_raw'].apply(r2)
    return r[['customer_id','total_orders','peak_hour_percentage','average_rating']].reset_index(drop=True)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 17 行：`for cid, grp in d.groupby('customer_id'):` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 5 行 `return float(Decimal(str(x)).quantize(Decimal('0.01'), rounding=`；第 8 行 `return float(Decimal(str(x)).quantize(Decimal('1'), rounding=ROU` |

代码的骨架是“维护 综合算法 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

对状态数或递归深度归纳：初始状态正确；每次转移只依赖已证明正确的状态，终止时得到目标解。

## 八、复杂度分析

- **时间**：O(n)（线性扫描）
- **空间**：O(1) 或 O(n)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 输入为空
- 答案不存在
- 极端数据规模

## 十、算法地图

```mermaid
flowchart LR
    A["读题：寻找黄金时段客户"] --> B["抽象：综合算法"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **综合算法** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

