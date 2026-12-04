---
title: "3642. 查找有两极分化观点的书籍"
problem_id: "3642"
slug: "find-books-with-polarized-opinions"
difficulty: "中等"
category: "综合算法"
tags: []
language: "Python 3"
source: "https://leetcode.cn/problems/find-books-with-polarized-opinions/"
generated: "2026-12-04"
---

# 3642. 查找有两极分化观点的书籍

> **难度**：中等　**主题**：算法　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-books-with-polarized-opinions/)

## 一、题意与约束

表：`books`

```
+-------------+---------+
| Column Name | Type |
+-------------+---------+
| book_id | int |
| title | varchar |
| author | varchar |
| genre | varchar |
| pages | int |
+-------------+---------+
book_id 是这张表的唯一主键。
每一行包含关于一本书的信息，包括其类型和页数。
```

表：`reading_sessions`

```
+----------------+---------+
| Column Name | Type |
+----------------+---------+
| session_id | int |
| book_id | int |
| reader_name | varchar |
| pages_read | int |
| session_rating | int |
+----------------+---------+
session_id 是这张表的唯一主键。
每一行代表一次阅读事件，有人阅读了书籍的一部分。session_rating 在 1-5 的范围内。
```

编写一个解决方案来找到具有 <strong>两极分化观点</strong> 的书 - 同时获得不同读者极高和极低评分的书籍。

- 如果一本书有至少一个大于等于 `4` 的评分和至少一个小于等于 `2` 的评分则是有两极分化观点的书

- 只考虑有至少 `5` 次阅读事件的书籍

- 按 `highest_rating - lowest_rating` 计算评分差幅 <strong>rating spread</strong>

- 按极端评分（评分小于等于 `2` 或大于等于 `4`）的数量除以总阅读事件计算 <strong>极化得分 polarization score</strong>

- <strong>只包含</strong> 极化得分大于等于 `0.6` 的书（至少 `60%` 极端评分）

返回结果表按极化得分 <strong>降序</strong> 排序，然后按标题 <strong>降序</strong> 排序。

极化得分应舍入到 2 位小数。

返回格式如下所示。

<strong>示例：</strong>

<strong>输入：</strong>

books 表：

```
+---------+------------------------+---------------+----------+-------+
| book_id | title | author | genre | pages |
+---------+------------------------+---------------+----------+-------+
| 1 | The Great Gatsby | F. Scott | Fiction | 180 |
| 2 | To Kill a Mockingbird | Harper Lee | Fiction | 281 |
| 3 | 1984 | George Orwell | Dystopian| 328 |
| 4 | Pride and Prejudice | Jane Austen | Romance | 432 |
| 5 | The Catcher in the Rye | J.D. Salinger | Fiction | 277 |
+---------+------------------------+---------------+----------+-------+
```

reading_sessions 表：

```
+------------+---------+-------------+------------+----------------+
| session_id | book_id | reader_name | pages_read | session_rating |
+------------+---------+-------------+------------+----------------+
| 1 | 1 | Alice | 50 | 5 |
| 2 | 1 | Bob | 60 | 1 |
| 3 | 1 | Carol | 40 | 4 |
| 4 | 1 | David | 30 | 2 |
| 5 | 1 | Emma | 45 | 5 |
| 6 | 2 | Frank | 80 | 4 |
| 7 | 2 | Grace | 70 | 4 |
| 8 | 2 | Henry | 90 | 5 |
| 9 | 2 | Ivy | 60 | 4 |
| 10 | 2 | Jack | 75 | 4 |
| 11 | 3 | Kate | 100 | 2 |
| 12 | 3 | Liam | 120 | 1 |
| 13 | 3 | Mia | 80 | 2 |
| 14 | 3 | Noah | 90 | 1 |
| 15 | 3 | Olivia | 110 | 4 |
| 16 | 3 | Paul | 95 | 5 |
| 17 | 4 | Quinn | 150 | 3 |
| 18 | 4 | Ruby | 140 | 3 |
| 19 | 5 | Sam | 80 | 1 |
| 20 | 5 | Tara | 70 | 2 |
+------------+---------+-------------+------------+----------------+
```

<strong>输出：</strong>

```
+---------+------------------+---------------+-----------+-------+---------------+--------------------+
| book_id | title | author | genre | pages | rating_spread | polarization_score |
+---------+------------------+---------------+-----------+-------+---------------+--------------------+
| 1 | The Great Gatsby | F. Scott | Fiction | 180 | 4 | 1.00 |
| 3 | 1984 | George Orwell | Dystopian | 328 | 4 | 1.00 |
+---------+------------------+---------------+-----------+-------+---------------+--------------------+
```

<strong>解释：</strong>

- <strong>了不起的盖茨比（book_id = 1）：</strong>

- 有 5 次阅读事件（满足最少要求）

- 评分：5, 1, 4, 2, 5

- 大于等于 4 的评分：5，4，5（3 次事件）

- 小于等于 2 的评分：1，2（2 次事件）

- 评分差：5 - 1 = 4

- 极端评分（≤2 或 ≥4）：所有 5 次事件（5，1，4，2，5）

- 极化得分：5/5 = 1.00（≥ 0.6，符合）

- <strong>1984 (book_id = 3):</strong>

- 有 6 次阅读事件（满足最少要求）

- 评分：2，1，2，1，4，5

- 大于等于 4 的评分：4，5（2 次事件）

- 小于等于 2 的评分：2，1，2，1（4 次事件）

- 评分差：5 - 1 = 4

- 极端评分（≤2 或 ≥4）：所有 6 次事件（2，1，2，1，4，5）

- 极化得分：6/6 = 1.00 (≥ 0.6，符合）

- <strong>未包含的书：</strong>

- 杀死一只知更鸟（book_id = 2）：所有评分为 4-5，没有低分（≤2）

- 傲慢与偏见（book_id = 4）：只有 2 次事件（< 最少 5 次）

- 麦田里的守望者（book_id = 5）：只有 2 次事件（< 最少 5 次）

结果表按极化得分降序排序，然后按标题降序排序。

## 二、思考过程

先抓住题目的对象与目标：**查找有两极分化观点的书籍**。它被标记为「基础算法」，难度为「中等」。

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

def find_polarized_books(books: pd.DataFrame, reading_sessions: pd.DataFrame) -> pd.DataFrame:
    g = reading_sessions.groupby('book_id')['session_rating'].agg(['count','max','min',lambda s: ((s<=2)|(s>=4)).sum()])
    g.columns = ['cnt','mx','mn','ext']
    g = g[(g['cnt']>=5)&(g['mx']>=4)&(g['mn']<=2)]
    g['rating_spread'] = g['mx']-g['mn']
    g['score_raw'] = g['ext']/g['cnt']
    g = g[g['score_raw']>=0.6].reset_index()
    r = books.merge(g[['book_id','rating_spread','score_raw']], on='book_id')
    r = r.sort_values(['score_raw','title'], ascending=[False,False])
    r['polarization_score'] = r['score_raw'].apply(r2)
    return r[['book_id','title','author','genre','pages','rating_spread','polarization_score']].reset_index(drop=True)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 没有显式循环，逻辑由常数次分支或库函数完成 |
| 分支 | 0 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 5 行 `return float(Decimal(str(x)).quantize(Decimal('0.01'), rounding=`；第 17 行 `return r[['book_id','title','author','genre','pages','rating_spr` |

代码的骨架是“维护 综合算法 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

对状态数或递归深度归纳：初始状态正确；每次转移只依赖已证明正确的状态，终止时得到目标解。

## 八、复杂度分析

- **时间**：O(1) / O(n)，依输入规模而定
- **空间**：O(1) 或 O(n)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 输入为空
- 答案不存在
- 极端数据规模

## 十、算法地图

```mermaid
flowchart LR
    A["读题：查找有两极分化观点的书籍"] --> B["抽象：综合算法"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **综合算法** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

