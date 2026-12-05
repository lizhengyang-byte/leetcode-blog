---
title: "3554. 查找类别推荐对"
problem_id: "3554"
slug: "find-category-recommendation-pairs"
difficulty: "困难"
category: "数据库"
tags: ["数据库"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-category-recommendation-pairs/"
generated: "2026-12-05"
---

# 3554. 查找类别推荐对

> **难度**：困难　**主题**：数据库　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-category-recommendation-pairs/)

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
每一行代表用户以特定数量购买的一种产品。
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
每一行表示一件商品的类别和价格。
```

亚马逊想要了解不同产品类别的购物模式。编写一个解决方案：

- 查找所有 <strong>类别对</strong>（其中 `category1` < `category2`）

- 对于 <strong>每个类别对</strong>，确定 <strong>同时</strong> 购买了两类别产品的 <strong>不同用户</strong> 数量

如果至少有 `3` 个不同的客户购买了两个类别的产品，则类别对被视为 <strong>可报告的</strong>。

返回可报告类别对的结果表以<em></em><strong>customer_count</strong><em></em><strong>降序</strong><em></em>排序，并且为了防止排序持平，以<em></em><strong>category1</strong>字典序<strong>升序</strong> 排序，然后以 <strong>category2 升序</strong> 排序。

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
| 1 | 201 | 3 |
| 1 | 301 | 1 |
| 2 | 101 | 1 |
| 2 | 102 | 2 |
| 2 | 103 | 1 |
| 2 | 201 | 5 |
| 3 | 101 | 2 |
| 3 | 103 | 1 |
| 3 | 301 | 4 |
| 3 | 401 | 2 |
| 4 | 101 | 1 |
| 4 | 201 | 3 |
| 4 | 301 | 1 |
| 4 | 401 | 2 |
| 5 | 102 | 2 |
| 5 | 103 | 1 |
| 5 | 201 | 2 |
| 5 | 202 | 3 |
+---------+------------+----------+
```

ProductInfo 表：

```
+------------+-------------+-------+
| product_id | category | price |
+------------+-------------+-------+
| 101 | Electronics | 100 |
| 102 | Books | 20 |
| 103 | Books | 35 |
| 201 | Clothing | 45 |
| 202 | Clothing | 60 |
| 301 | Sports | 75 |
| 401 | Kitchen | 50 |
+------------+-------------+-------+
```

<strong>输出：</strong>

```
+-------------+-------------+----------------+
| category1 | category2 | customer_count |
+-------------+-------------+----------------+
| Books | Clothing | 3 |
| Books | Electronics | 3 |
| Clothing | Electronics | 3 |
| Electronics | Sports | 3 |
+-------------+-------------+----------------+
```

<strong>解释：</strong>

- <strong>Books-Clothing</strong>:

- 用户 1 购买来自 Books (102) 和 Clothing (201) 的商品

- 用户 2 购买来自 Books (102, 103) 和 Clothing (201) 的商品

- 用户 5 购买来自 Books (102, 103) 和 Clothing (201, 202) 的商品

- 共计：3 个用户购买同一类别的商品

- <strong>Books-Electronics</strong>:

- 用户 1 购买来自 Books (102) 和 Electronics (101) 的商品

- 用户 2 购买来自 Books (102, 103) 和 Electronics (101) 的商品

- 用户 3 购买来自 Books (103) 和 Electronics (101) 的商品

- 共计：3 个消费者购买同一类别的商品

- <strong>Clothing-Electronics</strong>:

- 用户 1 购买来自 Clothing (201) 和 Electronics (101) 的商品

- 用户 2 购买来自 Clothing (201) 和 Electronics (101) 的商品

- 用户 4 购买来自 Clothing (201) 和 Electronics (101) 的商品

- 共计：3 个消费者购买同一类别的商品

- <strong>Electronics-Sports</strong>:

- 用户 1 购买来自 Electronics (101) 和 Sports (301) 的商品

- 用户 3 购买来自 Electronics (101) 和 Sports (301) 的商品

- 用户 4 购买来自 Electronics (101) 和 Sports (301) 的商品

- 共计：3 个消费者购买同一类别的商品

- 其它类别对比如 Clothing-Sports（只有 2 个消费者：用户 1 和 4）和 Books-Kitchen（只有 1 个消费者：用户 3）共同的消费者少于 3 个，因此不包含在结果内。

结果按 customer_count 降序排列。由于所有对都有相同的客户数量 3，它们按 category1（然后是 category2）升序排列。

## 二、思考过程

先抓住题目的对象与目标：**查找类别推荐对**。它被标记为「数据库」，难度为「困难」。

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
from collections import defaultdict
from itertools import combinations

def find_category_recommendation_pairs(product_purchases: pd.DataFrame, product_info: pd.DataFrame) -> pd.DataFrame:
    m=product_purchases.merge(product_info[['product_id','category']],on='product_id')
    uc=m.groupby('user_id')['category'].apply(lambda s:sorted(set(s)))
    cnt=defaultdict(set)
    for uid,cats in uc.items():
        for a,b in combinations(cats,2): cnt[(a,b)].add(uid)
    rows=[(a,b,len(v)) for (a,b),v in cnt.items() if len(v)>=3]
    r=pd.DataFrame(rows,columns=['category1','category2','customer_count'])
    return r.sort_values(['customer_count','category1','category2'],ascending=[False,True,True]).reset_index(drop=True)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 5 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 9 行：`for uid,cats in uc.items():` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 13 行 `return r.sort_values(['customer_count','category1','category2'],` |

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
    A["读题：查找类别推荐对"] --> B["抽象：数据库"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数据库** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

