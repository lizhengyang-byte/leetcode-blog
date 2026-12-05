---
title: "608. 树节点"
problem_id: "608"
slug: "tree-node"
difficulty: "中等"
category: "数据库"
tags: ["数据库"]
language: "Python 3"
source: "https://leetcode.cn/problems/tree-node/"
generated: "2026-12-05"
---

# 608. 树节点

> **难度**：中等　**主题**：数据库　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/tree-node/)

## 一、题意与约束

表：`Tree`

```
+-------------+------+
| Column Name | Type |
+-------------+------+
| id | int |
| p_id | int |
+-------------+------+
id 是该表中具有唯一值的列。
该表的每行包含树中节点的 id 及其父节点的 id 信息。
给定的结构总是一个有效的树。
```

树中的每个节点可以是以下三种类型之一：

- <strong>"Leaf"</strong>：节点是叶子节点。

- <strong>"Root"</strong>：节点是树的根节点。

- <strong>"Inner"</strong>：节点既不是叶子节点也不是根节点。

编写一个解决方案来报告树中每个节点的类型。

以 <strong>任意顺序</strong> 返回结果表。

结果格式如下所示。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/10/22/tree1.jpg)

```
输入：
Tree table:
+----+------+
| id | p_id |
+----+------+
| 1 | null |
| 2 | 1 |
| 3 | 1 |
| 4 | 2 |
| 5 | 2 |
+----+------+
输出：
+----+-------+
| id | type |
+----+-------+
| 1 | Root |
| 2 | Inner |
| 3 | Leaf |
| 4 | Leaf |
| 5 | Leaf |
+----+-------+
解释：
节点 1 是根节点，因为它的父节点为空，并且它有子节点 2 和 3。
节点 2 是一个内部节点，因为它有父节点 1 和子节点 4 和 5。
节点 3、4 和 5 是叶子节点，因为它们有父节点而没有子节点。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/10/22/tree2.jpg)

```
输入：
Tree table:
+----+------+
| id | p_id |
+----+------+
| 1 | null |
+----+------+
输出：
+----+-------+
| id | type |
+----+-------+
| 1 | Root |
+----+-------+
解释：如果树中只有一个节点，则只需要输出其根属性。
```

<strong>注意：</strong>本题与 [3054. 二叉树节点](https://leetcode.cn/problems/binary-tree-nodes/) 一致。

## 二、思考过程

先抓住题目的对象与目标：**树节点**。它被标记为「数据库」，难度为「中等」。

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

def tree_node(tree: pd.DataFrame) -> pd.DataFrame:
    df = tree.copy()
    parents = set(df['p_id'].dropna().astype(int).tolist())
    rows = []
    for _, r in df.iterrows():
        i = int(r['id'])
        if pd.isna(r['p_id']):
            typ = 'Root'
        elif i in parents:
            typ = 'Inner'
        else:
            typ = 'Leaf'
        rows.append((i, typ))
    out = pd.DataFrame(rows, columns=['id', 'type'])
    return out.sort_values('id').reset_index(drop=True)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 8 行：`for _, r in df.iterrows():` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 18 行 `return out.sort_values('id').reset_index(drop=True)` |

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
    A["读题：树节点"] --> B["抽象：数据库"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数据库** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

