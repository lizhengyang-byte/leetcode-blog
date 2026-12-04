---
title: "3657. 寻找忠实客户"
problem_id: "3657"
slug: "find-loyal-customers"
difficulty: "中等"
category: "综合算法"
tags: []
language: "Python 3"
source: "https://leetcode.cn/problems/find-loyal-customers/"
generated: "2026-12-04"
---

# 3657. 寻找忠实客户

> **难度**：中等　**主题**：算法　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-loyal-customers/)

## 一、题意与约束

表：`customer_transactions`

```
+------------------+---------+
| Column Name | Type | 
+------------------+---------+
| transaction_id | int |
| customer_id | int |
| transaction_date | date |
| amount | decimal |
| transaction_type | varchar |
+------------------+---------+
transaction_id 是这张表的唯一主键。
transaction_type 可以是 “purchase” 或 “refund”。
```

编写一个解决方案来查找 <strong>忠实客户</strong>。如果满足下述所有条件，可以认为该客户是 <strong>忠实</strong> 客户：

- 进行了 <strong>至少</strong> `3` 次购买交易。

- 活跃了 <strong>至少</strong> `30` 天。

- 他们的 <strong>退款率</strong> 少于 `20%`。

退款率是退款交易占交易总数（购买加退款）的比例，计算公式为退款交易数量除以总交易数量。

返回结果表以 `customer_id` <strong>升序</strong> 排序。

结果格式如下所示。

<strong>示例：</strong>

<strong>输入：</strong>

customer_transactions 表：

```
+----------------+-------------+------------------+--------+------------------+
| transaction_id | customer_id | transaction_date | amount | transaction_type |
+----------------+-------------+------------------+--------+------------------+
| 1 | 101 | 2024-01-05 | 150.00 | purchase |
| 2 | 101 | 2024-01-15 | 200.00 | purchase |
| 3 | 101 | 2024-02-10 | 180.00 | purchase |
| 4 | 101 | 2024-02-20 | 250.00 | purchase |
| 5 | 102 | 2024-01-10 | 100.00 | purchase |
| 6 | 102 | 2024-01-12 | 120.00 | purchase |
| 7 | 102 | 2024-01-15 | 80.00 | refund |
| 8 | 102 | 2024-01-18 | 90.00 | refund |
| 9 | 102 | 2024-02-15 | 130.00 | purchase |
| 10 | 103 | 2024-01-01 | 500.00 | purchase |
| 11 | 103 | 2024-01-02 | 450.00 | purchase |
| 12 | 103 | 2024-01-03 | 400.00 | purchase |
| 13 | 104 | 2024-01-01 | 200.00 | purchase |
| 14 | 104 | 2024-02-01 | 250.00 | purchase |
| 15 | 104 | 2024-02-15 | 300.00 | purchase |
| 16 | 104 | 2024-03-01 | 350.00 | purchase |
| 17 | 104 | 2024-03-10 | 280.00 | purchase |
| 18 | 104 | 2024-03-15 | 100.00 | refund |
+----------------+-------------+------------------+--------+------------------+
```

<strong>输出：</strong>

```
+-------------+
| customer_id |
+-------------+
| 101 |
| 104 |
+-------------+
```

<strong>解释：</strong>

- <strong>客户 101</strong>:

- 购买交易：4 (IDs: 1, 2, 3, 4) 

- 退款交易：0

- 退款率：0/4 = 0%（少于 20%）

- 活跃时期：1 月 5 日到 2 月 20 日 = 46 天（至少 30 天）

- 符合忠诚客户条件

- <strong>客户 102</strong>:

- 购买交易：3 (IDs: 5, 6, 9) 

- 退款交易：2 (IDs: 7, 8)

- 退款率：2/5 = 40% (超过 20%) 

- 不符合忠诚客户条件

- <strong>客户 103</strong>:

- 购买交易：3 (IDs: 10, 11, 12) 

- 退款交易：0

- 退款率：0/3 = 0%（少于 20%）

- 活跃时期：1 月 1 日到 1 月 3 日 = 2 天（少于 30 天）

- 不符合忠诚客户条件

- <strong>客户 104</strong>:

- 购买交易：5 (IDs: 13, 14, 15, 16, 17) 

- 退款交易：1 (ID: 18)

- 退款率：1/6 = 16.67%（少于 20%）

- 活跃时期：1 月 1 日到 3 月 15 日 = 73 天（至少 30 天）

- 符合忠诚客户条件

结果表以 customer_id 升序排序。

## 二、思考过程

先抓住题目的对象与目标：**寻找忠实客户**。它被标记为「基础算法」，难度为「中等」。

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

def find_loyal_customers(customer_transactions: pd.DataFrame) -> pd.DataFrame:
    d = customer_transactions.copy()
    d['transaction_date'] = pd.to_datetime(d['transaction_date'])
    rows=[]
    for cid, grp in d.groupby('customer_id'):
        p = (grp['transaction_type']=='purchase').sum()
        rf = (grp['transaction_type']=='refund').sum()
        total = len(grp)
        days = (grp['transaction_date'].max()-grp['transaction_date'].min()).days
        if p>=3 and days>=30 and rf/total < 0.2:
            rows.append(cid)
    return pd.DataFrame({'customer_id':rows}).sort_values('customer_id').reset_index(drop=True)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 7 行：`for cid, grp in d.groupby('customer_id'):` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 14 行 `return pd.DataFrame({'customer_id':rows}).sort_values('customer_` |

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
    A["读题：寻找忠实客户"] --> B["抽象：综合算法"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **综合算法** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

