---
title: "2397. 被列覆盖的最多行数"
problem_id: "2397"
slug: "maximum-rows-covered-by-columns"
difficulty: "中等"
category: "回溯与搜索"
tags: ["位运算", "数组", "回溯", "枚举", "矩阵"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-rows-covered-by-columns/"
generated: "2026-12-05"
---

# 2397. 被列覆盖的最多行数

> **难度**：中等　**主题**：位运算 · 数组 · 回溯 · 枚举 · 矩阵　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-rows-covered-by-columns/)

## 一、题意与约束

给你一个下标从 <strong>0</strong>开始、大小为 `m x n` 的二进制矩阵 `matrix` ；另给你一个整数 `numSelect`，表示你必须从 `matrix` 中选择的 <strong>不同</strong> 列的数量。

如果一行中所有的 `1` 都被你选中的列所覆盖，则认为这一行被 <strong>覆盖</strong> 了。

<strong>形式上</strong>，假设 `s = {c<sub>1</sub>, c<sub>2</sub>, ...., c<sub>numSelect</sub>}` 是你选择的列的集合。对于矩阵中的某一行 `row` ，如果满足下述条件，则认为这一行被集合 `s` <strong>覆盖</strong>：

- 对于满足 `matrix[row][col] == 1` 的每个单元格 `matrix[row][col]`（`0 <= col <= n - 1`），`col` 均存在于 `s` 中，或者

- `row` 中 <strong>不存在</strong> 值为 `1` 的单元格。

你需要从矩阵中选出 `numSelect` 个列，使集合覆盖的行数最大化。

返回一个整数，表示可以由 `numSelect` 列构成的集合 <strong>覆盖</strong> 的 <strong>最大行数</strong> 。

<strong>示例 1：</strong>

<strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/07/14/rowscovered.png)

</strong>

```
输入：matrix = [[0,0,0],[1,0,1],[0,1,1],[0,0,1]], numSelect = 2
输出：3
解释：
图示中显示了一种覆盖 3 行的可行办法。
选择 s = {0, 2} 。
- 第 0 行被覆盖，因为其中没有出现 1 。
- 第 1 行被覆盖，因为值为 1 的两列（即 0 和 2）均存在于 s 中。
- 第 2 行未被覆盖，因为 matrix[2][1] == 1 但是 1 未存在于 s 中。
- 第 3 行被覆盖，因为 matrix[2][2] == 1 且 2 存在于 s 中。
因此，可以覆盖 3 行。
另外 s = {1, 2} 也可以覆盖 3 行，但可以证明无法覆盖更多行。
```

<strong>示例 2：</strong>

<strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/07/14/rowscovered2.png)

</strong>

```
输入：matrix = [[1],[0]], numSelect = 1
输出：2
解释：
选择唯一的一列，两行都被覆盖了，因为整个矩阵都被覆盖了。
所以我们返回 2 。
```

<strong>提示：</strong>

- `m == matrix.length`

- `n == matrix[i].length`

- `1 <= m, n <= 12`

- `matrix[i][j]` 要么是 `0` 要么是 `1`

- `1 <= numSelect <= n`

## 二、思考过程

先抓住题目的对象与目标：**被列覆盖的最多行数**。它被标记为「位运算、数组、回溯、枚举」，难度为「中等」。

第一层思考：把解空间看成一棵决策树：每层做一个选择，进入下一层，失败则撤销选择。剪枝的本质是提前证明某个分支不可能产生更优解。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **回溯与搜索**。形式化建模如下：

解空间是一棵决策树，根为空选择，深度为决策步数。搜索复杂度为
$$O\left(\sum_{d=0}^{D} b_d\right),$$
其中 $b_d$ 是第 $d$ 层有效分支数。剪枝通过证明“该子树不可能优于当前界”来减少 $b_d$。

![回溯与搜索结构示意图](../assets/diagrams/backtrack.svg)

*图：决策树：进入分支、失败撤销、剪枝提前否定。*

## 四、算法设计

1. 确定每层决策
2. 尝试候选并递归
3. 失败撤销
4. 达到目标更新答案/剪枝

## 五、代码实现

```python3
from itertools import combinations

class Solution:
    def maximumRows(self, matrix, numSelect):
        m = len(matrix)
        n = len(matrix[0])
        best = 0
        for cols in combinations(range(n), numSelect):
            cs = set(cols)
            c = 0
            for row in matrix:
                if all(j in cs for j, v in enumerate(row) if v == 1):
                    c += 1
            best = max(best, c)
        return best

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 8 行：`for cols in combinations(range(n), numSelect):` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 15 行 `return best` |

代码的骨架是“维护 回溯与搜索 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

搜索树覆盖全部决策组合；撤销操作恢复现场，保证不同分支互不污染；剪枝只删除可证明不优的分支。

## 八、复杂度分析

- **时间**：O(搜索树节点数)，最坏指数级；需靠剪枝控制
- **空间**：O(递归深度) 及状态存储

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 撤销是否完整
- 重复分支剪枝
- 递归终止条件

## 十、算法地图

```mermaid
flowchart LR
    A["读题：被列覆盖的最多行数"] --> B["抽象：回溯与搜索"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **回溯与搜索** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

