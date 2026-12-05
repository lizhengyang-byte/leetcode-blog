---
title: "3220. 奇数和偶数交易"
problem_id: "3220"
slug: "odd-and-even-transactions"
difficulty: "中等"
category: "数据库"
tags: ["数据库"]
language: "Python 3"
source: "https://leetcode.cn/problems/odd-and-even-transactions/"
generated: "2026-12-05"
---

# 3220. 奇数和偶数交易

> **难度**：中等　**主题**：数据库　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/odd-and-even-transactions/)

## 一、题意与约束

表：`transactions`

```
+------------------+------+
| Column Name | Type | 
+------------------+------+
| transaction_id | int |
| amount | int |
| transaction_date | date |
+------------------+------+
transactions_id 列唯一标识了表中的每一行。
这张表的每一行包含交易 id，金额总和和交易日期。
```

编写一个解决方案来查找每天 <strong>奇数</strong> 交易金额和 <strong>偶数</strong> 交易金额的 <strong>总和</strong>。如果某天没有奇数或偶数交易，显示为 `0`。

返回结果表以 `transaction_date` <strong>升序</strong> 排序。

结果格式如下所示。

<strong>示例：</strong>

<strong>输入：</strong>

`transactions` 表：

```
+----------------+--------+------------------+
| transaction_id | amount | transaction_date |
+----------------+--------+------------------+
| 1 | 150 | 2024-07-01 |
| 2 | 200 | 2024-07-01 |
| 3 | 75 | 2024-07-01 |
| 4 | 300 | 2024-07-02 |
| 5 | 50 | 2024-07-02 |
| 6 | 120 | 2024-07-03 |
+----------------+--------+------------------+

```

<strong>输出：</strong>

```
+------------------+---------+----------+
| transaction_date | odd_sum | even_sum |
+------------------+---------+----------+
| 2024-07-01 | 75 | 350 |
| 2024-07-02 | 0 | 350 |
| 2024-07-03 | 0 | 120 |
+------------------+---------+----------+

```

<strong>解释：</strong>

- 对于交易日期：

- 2024-07-01:

- 奇数交易金额总和：75

- 偶数交易金额总和：150 + 200 = 350

- 2024-07-02:

- 奇数交易金额总和：0

- 偶数交易金额总和：300 + 50 = 350

- 2024-07-03:

- 奇数交易金额总和：0

- 偶数交易金额总和：120

<strong>注意：</strong>输出表以 `transaction_date` 升序排序。

## 二、思考过程

先抓住题目的对象与目标：**奇数和偶数交易**。它被标记为「数据库」，难度为「中等」。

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

def sum_daily_odd_even(transactions: pd.DataFrame) -> pd.DataFrame:
    df = transactions.copy()
    odd = df[df['amount'] % 2 == 1].groupby('transaction_date')['amount'].sum().rename('odd_sum')
    even = df[df['amount'] % 2 == 0].groupby('transaction_date')['amount'].sum().rename('even_sum')
    all_dates = df['transaction_date'].unique()
    out = pd.DataFrame({'transaction_date': all_dates})
    out = out.merge(odd, on='transaction_date', how='left').merge(even, on='transaction_date', how='left')
    out[['odd_sum', 'even_sum']] = out[['odd_sum', 'even_sum']].fillna(0).astype(int)
    out = out.sort_values('transaction_date').reset_index(drop=True)
    return out

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 没有显式循环，逻辑由常数次分支或库函数完成 |
| 分支 | 0 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 13 行 `return out` |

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
    A["读题：奇数和偶数交易"] --> B["抽象：数据库"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数据库** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

