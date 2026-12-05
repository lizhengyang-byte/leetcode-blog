---
title: "3521. 查找推荐产品对"
problem_id: "3521"
slug: "find-product-recommendation-pairs"
difficulty: "中等"
category: "数据库"
tags: ["数据库"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-product-recommendation-pairs/"
generated: "2026-12-05"
---

# 3521. 查找推荐产品对

> **难度**：中等　**主题**：数据库　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-product-recommendation-pairs/)

## 一、题意与约束

表：`ProductPurchases`

```
+-------------+------+
| Column Name | Type | 
+-------------+------+
| user_id | int |
| product_id | int |
| quantity | int |
+-------------+------+
(user_id, product_id) 是这张表的唯一主键。
每一行代表用户以特定数量购买的产品。
```

表：`ProductInfo`

```
+-------------+---------+
| Column Name | Type | 
+-------------+---------+
| product_id | int |
| category | varchar |
| price | decimal |
+-------------+---------+
product_id 是这张表的唯一主键。
每一行表示一个产品的类别和价格。
```

亚马逊希望根据 <strong>共同购买模式</strong> 实现 “<strong>购买此商品的用户还购买了...</strong>” 功能。编写一个解决方案以实现：

- 识别 <strong>被同一客户一起频繁购买的</strong> <strong>不同</strong> 产品对（其中 `product1_id` < `product2_id`）

- 对于 <strong>每个产品对</strong>，确定有多少客户购买了这两种产品

如果 <strong>至少有</strong> `3` <strong>位不同的</strong> 客户同时购买了这两种产品，则认为该 <strong>产品对</strong>适合推荐。

返回结果表以<em></em><strong>customer_count</strong> <strong>降序</strong>排序，并且为了避免排序持平，以 `product1_id`<em></em><strong>升序</strong>排序，并以<em></em>`product2_id`<em></em><strong>升序</strong>排序。

结果格式如下所示。

<strong>示例：</strong>

<strong>输入：</strong>

ProductPurchases 表：

```
+---------+------------+----------+
| user_id | product_id | quantity |
+---------+------------+----------+
| 1 | 101 | 2 |
| 1 | 102 | 1 |
| 1 | 103 | 3 |
| 2 | 101 | 1 |
| 2 | 102 | 5 |
| 2 | 104 | 1 |
| 3 | 101 | 2 |
| 3 | 103 | 1 |
| 3 | 105 | 4 |
| 4 | 101 | 1 |
| 4 | 102 | 1 |
| 4 | 103 | 2 |
| 4 | 104 | 3 |
| 5 | 102 | 2 |
| 5 | 104 | 1 |
+---------+------------+----------+
```

ProductInfo 表：

```
+------------+-------------+-------+
| product_id | category | price |
+------------+-------------+-------+
| 101 | Electronics | 100 |
| 102 | Books | 20 |
| 103 | Clothing | 35 |
| 104 | Kitchen | 50 |
| 105 | Sports | 75 |
+------------+-------------+-------+
```

<strong>输出：</strong>

```
+-------------+-------------+-------------------+-------------------+----------------+
| product1_id | product2_id | product1_category | product2_category | customer_count |
+-------------+-------------+-------------------+-------------------+----------------+
| 101 | 102 | Electronics | Books | 3 |
| 101 | 103 | Electronics | Clothing | 3 |
| 102 | 104 | Books | Kitchen | 3 |
+-------------+-------------+-------------------+-------------------+----------------+
```

<strong>解释：</strong>

- <strong>产品对 (101, 102)：</strong>

- 被用户 1，2 和 4 购买（3 个消费者）

- 产品 101 属于电子商品类别

- 产品 102 属于图书类别

- <strong>产品对 (101, 103)：</strong>

- 被用户 1，3 和 4 购买（3 个消费者）

- 产品 101 属于电子商品类别

- 产品 103 属于服装类别

- <strong>产品对 (102, 104)：</strong>

- 被用户 2，4 和 5 购买（3 个消费者）

- 产品 102 属于图书类别

- 产品 104 属于厨房用品类别

结果以 customer_count 降序排序。对于有相同 customer_count 的产品对，将它们以 product1_id 升序排序，然后以 product2_id 升序排序。

## 二、思考过程

先抓住题目的对象与目标：**查找推荐产品对**。它被标记为「数据库」，难度为「中等」。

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
from itertools import combinations

def find_product_recommendation_pairs(product_purchases: pd.DataFrame, product_info: pd.DataFrame) -> pd.DataFrame:
    pairs = {}
    for uid, grp in product_purchases.groupby('user_id'):
        prods = sorted(grp['product_id'].unique())
        for a, b in combinations(prods, 2):
            pairs[(a, b)] = pairs.get((a, b), 0) + 1
    rows = [(a, b, c) for (a, b), c in pairs.items() if c >= 3]
    df = pd.DataFrame(rows, columns=['product1_id', 'product2_id', 'customer_count'])
    info = product_info.set_index('product_id')['category']
    df['product1_category'] = df['product1_id'].map(info)
    df['product2_category'] = df['product2_id'].map(info)
    df = df.sort_values(['customer_count', 'product1_id', 'product2_id'], ascending=[False, True, True])
    return df[['product1_id', 'product2_id', 'product1_category', 'product2_category', 'customer_count']].reset_index(drop=True)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 5 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 7 行：`for uid, grp in product_purchases.groupby('user_id'):` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 17 行 `return df[['product1_id', 'product2_id', 'product1_category', 'p` |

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
    A["读题：查找推荐产品对"] --> B["抽象：数据库"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数据库** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

