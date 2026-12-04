---
title: "3626. 查找库存不平衡的店铺"
problem_id: "3626"
slug: "find-stores-with-inventory-imbalance"
difficulty: "中等"
category: "综合算法"
tags: []
language: "Python 3"
source: "https://leetcode.cn/problems/find-stores-with-inventory-imbalance/"
generated: "2026-12-04"
---

# 3626. 查找库存不平衡的店铺

> **难度**：中等　**主题**：算法　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-stores-with-inventory-imbalance/)

## 一、题意与约束

表：`stores`

```
+-------------+---------+
| Column Name | Type |
+-------------+---------+
| store_id | int |
| store_name | varchar |
| location | varchar |
+-------------+---------+
store_id 是这张表的唯一主键。
每一行包含有关商店及其位置的信息。
```

表：`inventory`

```
+-------------+---------+
| Column Name | Type |
+-------------+---------+
| inventory_id| int |
| store_id | int |
| product_name| varchar |
| quantity | int |
| price | decimal |
+-------------+---------+
inventory_id 是这张表的唯一主键。
每一行代表特定商店中某一特定产品的库存情况。
```

编写一个解决方案来查找库存不平衡的商店 - 即最贵商品的库存比最便宜商品少的商店。

- 对于每个商店，识别 <strong>最贵的商品</strong>（最高价格）及其数量，如果有多个最贵的商品则选取数量最多的一个。

- 对于每个商店，识别 <strong>最便宜的商品</strong>（最低价格）及其数量，如果有多个最便宜的物品则选取数量最多的一个。

- 如果最贵商品的数量 <strong>少于</strong> 最便宜商品的数量，则商店存在库存不平衡。

- 按（最便宜商品的数量/最贵商品的数量）计算 <strong>不平衡比</strong>。

- 不平衡比 <strong>舍入到 2 位</strong> 小数

- 结果只包含 <strong>至少有</strong><strong></strong>`3` <strong>个不同商品</strong> 的店铺

返回结果表以不平衡比率降序排列，然后按商店名称升序排列。

结果格式如下所示。

<strong>示例：</strong>

<strong>输入：</strong>

stores 表：

```
+----------+----------------+-------------+
| store_id | store_name | location |
+----------+----------------+-------------+
| 1 | Downtown Tech | New York |
| 2 | Suburb Mall | Chicago |
| 3 | City Center | Los Angeles |
| 4 | Corner Shop | Miami |
| 5 | Plaza Store | Seattle |
+----------+----------------+-------------+
```

inventory 表：

```
+--------------+----------+--------------+----------+--------+
| inventory_id | store_id | product_name | quantity | price |
+--------------+----------+--------------+----------+--------+
| 1 | 1 | Laptop | 5 | 999.99 |
| 2 | 1 | Mouse | 50 | 19.99 |
| 3 | 1 | Keyboard | 25 | 79.99 |
| 4 | 1 | Monitor | 15 | 299.99 |
| 5 | 2 | Phone | 3 | 699.99 |
| 6 | 2 | Charger | 100 | 25.99 |
| 7 | 2 | Case | 75 | 15.99 |
| 8 | 2 | Headphones | 20 | 149.99 |
| 9 | 3 | Tablet | 2 | 499.99 |
| 10 | 3 | Stylus | 80 | 29.99 |
| 11 | 3 | Cover | 60 | 39.99 |
| 12 | 4 | Watch | 10 | 299.99 |
| 13 | 4 | Band | 25 | 49.99 |
| 14 | 5 | Camera | 8 | 599.99 |
| 15 | 5 | Lens | 12 | 199.99 |
+--------------+----------+--------------+----------+--------+
```

<strong>输出：</strong>

```
+----------+----------------+-------------+------------------+--------------------+------------------+
| store_id | store_name | location | most_exp_product | cheapest_product | imbalance_ratio |
+----------+----------------+-------------+------------------+--------------------+------------------+
| 3 | City Center | Los Angeles | Tablet | Stylus | 40.00 |
| 2 | Suburb Mall | Chicago | Phone | Case | 25.00 |
| 1 | Downtown Tech | New York | Laptop | Mouse | 10.00 |
+----------+----------------+-------------+------------------+--------------------+------------------+
```

<strong>解释：</strong>

- <strong>Downtown Tech (store_id = 1)：</strong>

- 最贵的商品：笔记本（$999.99）数量为 5

- 最便宜的商品：鼠标（$19.99）数量为 50

- 库存不平衡：5 < 50（贵的商品的库存更少）

- 不平衡比：50 / 5 = 10.00

- 有 4 件商品（≥ 3），所以满足要求

- <strong>Suburb Mall (store_id = 2)：</strong>

- 最贵的商品：手机（$699.99）数量为 3

- 最便宜的商品：保护壳（$15.99）数量为75

- 库存不平衡：3 < 75（贵的商品的库存更少）

- 不平衡比：75 / 3 = 25.00

- 有 4 件商品（≥ 3），所以满足要求

- <strong>City Center (store_id = 3)：</strong>

- 最贵的商品：平板电脑（$499.99）数量为 2

- 最便宜的商品：触控笔（$29.99）数量为 80

- 不平衡比：2 < 80（贵的商品的库存更少）

- 不平衡比：80 / 2 = 40.00

- 有 3 件商品（≥ 3），所以满足要求

- <strong>未包含的商店：</strong>

- Corner Shop（store_id = 4）：只有两件商品（手表，手环）- 不满足最少 3 件商品的要求

- Plaza Store（store_id = 5）：只有两件商品（相机，镜头）- 不满足最少 3 件商品的要求

结果表按不平衡比降序排序，然后以商店名升序排序。

## 二、思考过程

先抓住题目的对象与目标：**查找库存不平衡的店铺**。它被标记为「基础算法」，难度为「中等」。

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

def find_inventory_imbalance(stores: pd.DataFrame, inventory: pd.DataFrame) -> pd.DataFrame:
    inv = inventory.copy()
    rows = []
    for sid, grp in inv.groupby('store_id'):
        if len(grp) < 3:
            continue
        grp = grp.sort_values(['price', 'product_name'])
        cheap = grp.iloc[0]
        exp = grp.iloc[-1]
        cq = int(cheap['quantity'])
        eq = int(exp['quantity'])
        if eq >= cq:
            continue
        rows.append((sid, exp['product_name'], cheap['product_name'], round(cq / eq, 2)))
    out = pd.DataFrame(rows, columns=['store_id', 'most_exp_product', 'cheapest_product', 'imbalance_ratio'])
    out = stores.merge(out, on='store_id')
    out = out.sort_values(['imbalance_ratio', 'store_name'], ascending=[False, True])
    return out[['store_id', 'store_name', 'location', 'most_exp_product', 'cheapest_product', 'imbalance_ratio']].reset_index(drop=True)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 7 行：`for sid, grp in inv.groupby('store_id'):` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 21 行 `return out[['store_id', 'store_name', 'location', 'most_exp_prod` |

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
    A["读题：查找库存不平衡的店铺"] --> B["抽象：综合算法"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **综合算法** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

