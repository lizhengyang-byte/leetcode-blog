---
title: "3546. 等和矩阵分割 I"
problem_id: "3546"
slug: "equal-sum-grid-partition-i"
difficulty: "中等"
category: "回溯与搜索"
tags: ["数组", "枚举", "矩阵", "前缀和"]
language: "Python 3"
source: "https://leetcode.cn/problems/equal-sum-grid-partition-i/"
generated: "2026-12-05"
---

# 3546. 等和矩阵分割 I

> **难度**：中等　**主题**：数组 · 枚举 · 矩阵 · 前缀和　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/equal-sum-grid-partition-i/)

## 一、题意与约束

给你一个由正整数组成的 `m x n` 矩阵 `grid`。你的任务是判断是否可以通过 <strong>一条水平或一条垂直分割线</strong>将矩阵分割成两部分，使得：

- 分割后形成的每个部分都是 <strong>非空</strong>的。

- 两个部分中所有元素的和 <strong>相等</strong>。

如果存在这样的分割，返回 `true`；否则，返回 `false`。

<strong>示例 1：</strong>

<strong>输入：</strong> grid = [[1,4],[2,3]]

<strong>输出：</strong> true

<strong>解释：</strong>

![题面示意图](https://pic.leetcode.cn/1746839596-kWigaF-lc.jpeg)

在第 0 行和第 1 行之间进行水平分割，得到两个非空部分，每部分的元素之和为 5。因此，答案是 `true`。

<strong>示例 2：</strong>

<strong>输入：</strong> grid = [[1,3],[2,4]]

<strong>输出：</strong> false

<strong>解释：</strong>

无论是水平分割还是垂直分割，都无法使两个非空部分的元素之和相等。因此，答案是 `false`。

<strong>提示：</strong>

- `1 <= m == grid.length <= 10⁵`

- `1 <= n == grid[i].length <= 10⁵`

- `2 <= m * n <= 10⁵`

- `1 <= grid[i][j] <= 10⁵`

## 二、思考过程

先抓住题目的对象与目标：**等和矩阵分割 I**。它被标记为「数组、枚举、矩阵、前缀和」，难度为「中等」。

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
class Solution:
    def canPartitionGrid(self, grid: List[List[int]]) -> bool:
        m = len(grid)
        n = len(grid[0])
        total = sum(map(sum, grid))
        if total % 2:
            return False
        half = total // 2
        s = 0
        for r in range(m - 1):
            s += sum(grid[r])
            if s == half:
                return True
        s = 0
        for c in range(n - 1):
            s += sum(grid[r][c] for r in range(m))
            if s == half:
                return True
        return False

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 10 行：`for r in range(m - 1):` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 7 行 `return False`；第 13 行 `return True` |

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
    A["读题：等和矩阵分割 I"] --> B["抽象：回溯与搜索"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **回溯与搜索** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

