---
title: "3564. 季节性销售分析"
problem_id: "3564"
slug: "seasonal-sales-analysis"
difficulty: "中等"
category: "数据库"
tags: ["数据库"]
language: "Python 3"
source: "https://leetcode.cn/problems/seasonal-sales-analysis/"
generated: "2026-12-05"
---

# 3564. 季节性销售分析

> **难度**：中等　**主题**：数据库　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/seasonal-sales-analysis/)

## 一、题意与约束

表：`sales`

```
+---------------+---------+
| Column Name | Type |
+---------------+---------+
| sale_id | int |
| product_id | int |
| sale_date | date |
| quantity | int |
| price | decimal |
+---------------+---------+
sale_id 是这张表的唯一主键。
每一行包含一件产品的销售信息，包括 product_id，销售日期，销售数量，以及单价。
```

表：`products`

```
+---------------+---------+
| Column Name | Type |
+---------------+---------+
| product_id | int |
| product_name | varchar |
| category | varchar |
+---------------+---------+
product_id 是这张表的唯一主键。
每一行包含一件产品的信息，包括它的名字和分类。
```

编写一个解决方案来找到每个季节最受欢迎的产品分类。季节定义如下：

- <strong>冬季</strong>：十二月，一月，二月

- <strong>春季</strong>：三月，四月，五月

- <strong>夏季</strong>：六月，七月，八月

- <strong>秋季</strong>：九月，十月，十一月

一个 <strong>分类</strong> 的 <strong>受欢迎度</strong> 由某个 <strong>季节</strong> 的 <strong>总销售量</strong> 决定。如果有并列，选择总收入最高的类别 (`quantity × price`)。如果依然并列，返回字典序更小的分类。

返回结果表以季节 <strong>升序</strong> 排序。

结果格式如下所示。

<strong>示例：</strong>

<strong>输入：</strong>

sales 表：

```
+---------+------------+------------+----------+-------+
| sale_id | product_id | sale_date | quantity | price |
+---------+------------+------------+----------+-------+
| 1 | 1 | 2023-01-15 | 5 | 10.00 |
| 2 | 2 | 2023-01-20 | 4 | 15.00 |
| 3 | 3 | 2023-03-10 | 3 | 18.00 |
| 4 | 4 | 2023-04-05 | 1 | 20.00 |
| 5 | 1 | 2023-05-20 | 2 | 10.00 |
| 6 | 2 | 2023-06-12 | 4 | 15.00 |
| 7 | 5 | 2023-06-15 | 5 | 12.00 |
| 8 | 3 | 2023-07-24 | 2 | 18.00 |
| 9 | 4 | 2023-08-01 | 5 | 20.00 |
| 10 | 5 | 2023-09-03 | 3 | 12.00 |
| 11 | 1 | 2023-09-25 | 6 | 10.00 |
| 12 | 2 | 2023-11-10 | 4 | 15.00 |
| 13 | 3 | 2023-12-05 | 6 | 18.00 |
| 14 | 4 | 2023-12-22 | 3 | 20.00 |
| 15 | 5 | 2024-02-14 | 2 | 12.00 |
+---------+------------+------------+----------+-------+
```

products 表：

```
+------------+-----------------+----------+
| product_id | product_name | category |
+------------+-----------------+----------+
| 1 | Warm Jacket | Apparel |
| 2 | Designer Jeans | Apparel |
| 3 | Cutting Board | Kitchen |
| 4 | Smart Speaker | Tech |
| 5 | Yoga Mat | Fitness |
+------------+-----------------+----------+
```

<strong>输出：</strong>

```
+---------+----------+----------------+---------------+
| season | category | total_quantity | total_revenue |
+---------+----------+----------------+---------------+
| Fall | Apparel | 10 | 120.00 |
| Spring | Kitchen | 3 | 54.00 |
| Summer | Tech | 5 | 100.00 |
| Winter | Apparel | 9 | 110.00 |
+---------+----------+----------------+---------------+
```

<strong>解释：</strong>

- <strong>秋季（九月，十月，十一月）：</strong>

- 服装：售出 10 件商品（在 9 月有 6 件夹克，在 11 月 有 4 条牛仔裤），收入 $120.00（6×$10.00 + 4×$15.00）

- 健身: 9 月售出 3 张瑜伽垫，收入 $36.00

- 最受欢迎：服装总数量最多（10）

- <strong>春季（三月，四月，五月）：</strong>

- 厨房：5 月 售出 3 张菜板，收入 $54.00

- 科技：4 月 售出 1 台智能音箱，收入 $20.00

- 服装: 五月售出 2 件保暖夹克，收入 $20.00

- 最受欢迎：厨房总数量最多（3）且收入最多（$54.00）

- <strong>夏季（六月，七月，八月</strong><strong>）：</strong>

- 服装：六月售出 4 件名牌牛仔裤，收入 $60.00

- 健身：六月售出 5 张瑜伽垫，收入 $60.00

- 厨房：七月售出 2 张菜板，收入 $36.00

- 科技：八月售出 5 台智能音箱，收入 $100.00

- 最受欢迎：科技和健身都有 5 件商品，但科技收入更多（$100.00 vs $60.00）

- <strong>冬季（十二月，一月，二月</strong><strong>）：</strong>

- 服装：售出 9 件商品（一月有 5 件夹克和 4 条牛仔裤），收入 $110.00

- 厨房：十二月售出 6 张菜板，收入 $108.00

- 科技：十二月售出 3 台智能音箱，收入 $60.00

- 健身：二月售出 2 张瑜伽垫，收入 $24.00

- 最受欢迎：服装总数量最多（9）且收入最多（$110.00）

结果表以季节升序排序。

## 二、思考过程

先抓住题目的对象与目标：**季节性销售分析**。它被标记为「数据库」，难度为「中等」。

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

def seasonal_sales_analysis(products: pd.DataFrame, sales: pd.DataFrame) -> pd.DataFrame:
    df = sales.merge(products, on='product_id')
    df['sale_date'] = pd.to_datetime(df['sale_date'])
    season_map = {12: 'Winter', 1: 'Winter', 2: 'Winter', 3: 'Spring', 4: 'Spring', 5: 'Spring', 6: 'Summer', 7: 'Summer', 8: 'Summer', 9: 'Fall', 10: 'Fall', 11: 'Fall'}
    df['season'] = df['sale_date'].dt.month.map(season_map)
    df['revenue'] = df['quantity'] * df['price']
    g = df.groupby(['season', 'category']).agg(total_quantity=('quantity', 'sum'), total_revenue=('revenue', 'sum')).reset_index()
    g['total_revenue'] = g['total_revenue'].round(2)
    g = g.sort_values(['season', 'total_quantity', 'total_revenue', 'category'], ascending=[True, False, False, True])
    best = g.drop_duplicates('season')
    best = best.sort_values('season')
    return best[['season', 'category', 'total_quantity', 'total_revenue']].reset_index(drop=True)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 没有显式循环，逻辑由常数次分支或库函数完成 |
| 分支 | 0 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 15 行 `return best[['season', 'category', 'total_quantity', 'total_reve` |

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
    A["读题：季节性销售分析"] --> B["抽象：数据库"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数据库** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

