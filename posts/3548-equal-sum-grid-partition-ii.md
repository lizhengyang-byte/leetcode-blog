---
title: "3548. 等和矩阵分割 II"
problem_id: "3548"
slug: "equal-sum-grid-partition-ii"
difficulty: "困难"
category: "哈希表"
tags: ["数组", "哈希表", "枚举", "矩阵", "前缀和"]
language: "Python 3"
source: "https://leetcode.cn/problems/equal-sum-grid-partition-ii/"
generated: "2026-12-05"
---

# 3548. 等和矩阵分割 II

> **难度**：困难　**主题**：数组 · 哈希表 · 枚举 · 矩阵 · 前缀和　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/equal-sum-grid-partition-ii/)

## 一、题意与约束

给你一个由正整数组成的 `m x n` 矩阵 `grid`。你的任务是判断是否可以通过 <strong>一条水平或一条垂直分割线</strong>将矩阵分割成两部分，使得：

- 分割后形成的每个部分都是 <strong>非空`的`</strong>。

- 两个部分中所有元素的和 <strong>相等</strong>，或者总共 <strong>最多移除一个单元格</strong>（从其中一个部分中）的情况下可以使它们相等。

- 如果移除某个单元格，剩余部分必须保持 <strong>连通</strong>。

如果存在这样的分割，返回 `true`；否则，返回 `false`。

<strong>注意：</strong> 如果一个部分中的每个单元格都可以通过向上、向下、向左或向右移动到达同一部分中的其他单元格，则认为这一部分是 <strong>连通</strong> 的。

<strong>示例 1：</strong>

<strong>输入：</strong> grid = [[1,4],[2,3]]

<strong>输出：</strong> true

<strong>解释：</strong>

![题面示意图](https://pic.leetcode.cn/1746840111-qowVBK-lc.jpeg)

- 在第 0 行和第 1 行之间进行水平分割，结果两部分的元素和为 `1 + 4 = 5` 和 `2 + 3 = 5`，相等。因此答案是 `true`。

<strong>示例 2：</strong>

<strong>输入：</strong> grid = [[1,2],[3,4]]

<strong>输出：</strong> true

<strong>解释：</strong>

![题面示意图](https://pic.leetcode.cn/1746840111-gqGlwe-chatgpt-image-apr-1-2025-at-05_28_12-pm.png)

- 在第 0 列和第 1 列之间进行垂直分割，结果两部分的元素和为 `1 + 3 = 4` 和 `2 + 4 = 6`。

- 通过从右侧部分移除 `2` （`6 - 2 = 4`），两部分的元素和相等，并且两部分保持连通。因此答案是 `true`。

<strong>示例 3：</strong>

<strong>输入：</strong> grid = [[1,2,4],[2,3,5]]

<strong>输出：</strong> false

<strong>解释：</strong>

<strong>

![题面示意图](https://pic.leetcode.cn/1746840111-NLKmla-chatgpt-image-apr-2-2025-at-02_50_29-am.png)

</strong>

- 在第 0 行和第 1 行之间进行水平分割，结果两部分的元素和为 `1 + 2 + 4 = 7` 和 `2 + 3 + 5 = 10`。

- 通过从底部部分移除 `3` （`10 - 3 = 7`），两部分的元素和相等，但底部部分不再连通（分裂为 `[2]` 和 `[5]`）。因此答案是 `false`。

<strong>示例 4：</strong>

<strong>输入：</strong> grid = [[4,1,8],[3,2,6]]

<strong>输出：</strong> false

<strong>解释：</strong>

不存在有效的分割，因此答案是 `false`。

<strong>提示：</strong>

- `1 <= m == grid.length <= 10⁵`

- `1 <= n == grid[i].length <= 10⁵`

- `2 <= m * n <= 10⁵`

- `1 <= grid[i][j] <= 10⁵`

## 二、思考过程

先抓住题目的对象与目标：**等和矩阵分割 II**。它被标记为「数组、哈希表、枚举、矩阵」，难度为「困难」。

第一层思考：需要频繁回答“这个值出现过吗/出现几次/上次在哪里”。哈希表把查询从线性比较降为期望常数时间，用空间换时间。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **哈希表**。形式化建模如下：

把值域 $U$ 映射到桶数组 $B[0..m-1]$：
$$h:U\to\lbrace 0,\ldots,m-1\rbrace.$$
理想均匀假设下，单次查找的期望代价为 $O(1+\alpha)$，其中 $\alpha=n/m$ 为装载因子。若用链地址法，桶内比较次数服从参数很小的分布。

![哈希表结构示意图](../assets/diagrams/hash.svg)

*图：桶与链地址法：键经哈希进入桶，冲突串成链。*

## 四、算法设计

1. 选择键与值
2. 边扫描边插入/查询
3. 命中时更新答案
4. 处理重复键

## 五、代码实现

```python3
class Solution:
    def canPartitionGrid(self, grid: list[list[int]]) -> bool:
        m, n = len(grid), len(grid[0])
        total = sum(sum(row) for row in grid)
        rs = [sum(row) for row in grid]
        cs = [0] * n
        for i in range(m):
            for j in range(n):
                cs[j] += grid[i][j]

        from collections import defaultdict
        from bisect import bisect_left, bisect_right
        vr = defaultdict(list)
        vc = defaultdict(list)
        for i in range(m):
            for j in range(n):
                vr[grid[i][j]].append(i)
                vc[grid[i][j]].append(j)
        # unique rows per value
        for k in vr:
            vr[k] = sorted(set(vr[k]))
        for k in vc:
            vc[k] = sorted(set(vc[k]))
        rowsets = [set(row) for row in grid]
        colsets = [set(grid[i][j] for i in range(m)) for j in range(n)]
        c0 = {x: [] for x in []}
        cfirst = defaultdict(list)
        clast = defaultdict(list)
        for i in range(m):
            cfirst[grid[i][0]].append(i)
            if n - 1 != 0:
                clast[grid[i][n - 1]].append(i)
        rfirst = defaultdict(list)
        rlast = defaultdict(list)
        for j in range(n):
            rfirst[grid[0][j]].append(j)
            if m - 1 != 0:
                rlast[grid[m - 1][j]].append(j)

        def has_range(lst, lo, hi):
            i = bisect_left(lst, lo)
            return i < len(lst) and lst[i] <= hi

        def h_can(value, rlo, rhi):
            h = rhi - rlo + 1
            w = n
            if h == 1:
                if n == 1:
                    return False
                return grid[rlo][0] == value or grid[rlo][n - 1] == value
            if w == 1:
                return grid[rlo][0] == value or grid[rhi][0] == value
            return has_range(vr.get(value, []), rlo, rhi)

        def v_can(value, clo, chi):
            w = chi - clo + 1
            h = m
            if w == 1:
                if m == 1:
                    return False
                return grid[0][clo] == value or grid[m - 1][clo] == value
            if h == 1:
                return grid[0][clo] == value or grid[0][chi] == value
            return has_range(vc.get(value, []), clo, chi)

        # horizontal cuts
        pref = 0
        for r in range(m - 1):
            pref += rs[r]
            a = pref
            b = total - pref
            if a == b:
                return True
            if a > b:
                if h_can(a - b, 0, r):
                    return True
            else:
                if h_can(b - a, r + 1, m - 1):
                    return True
        pref = 0
        for c in range(n - 1):
            pref += cs[c]
            a = pref
            b = total - pref
            if a == b:
                return True
            if a > b:
                if v_can(a - b, 0, c):
                    return True
            else:
                if v_can(b - a, c + 1, n - 1):
                    return True
        return False

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 15 处循环；首个循环在第 4 行：`total = sum(sum(row) for row in grid)` |
| 分支 | 18 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 42 行 `return i < len(lst) and lst[i] <= hi`；第 49 行 `return False` |

代码的骨架是“维护 哈希表 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

每个键经同一哈希函数落入唯一桶；插入与查询访问同一桶，故能找回全部同键记录。

## 八、复杂度分析

- **时间**：期望 O(n)，最坏 O(n²)（哈希退化时）
- **空间**：O(n)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 键是否存在与键值为 0 的区分
- 重复元素计数
- 哈希冲突与最坏复杂度

## 十、算法地图

```mermaid
flowchart LR
    A["读题：等和矩阵分割 II"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

