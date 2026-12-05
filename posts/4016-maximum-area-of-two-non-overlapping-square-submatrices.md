---
title: "4016. 两个不重叠子正方形的最大面积"
problem_id: "4016"
slug: "maximum-area-of-two-non-overlapping-square-submatrices"
difficulty: "中等"
category: "动态规划"
tags: ["数组", "二分查找", "动态规划", "矩阵"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-area-of-two-non-overlapping-square-submatrices/"
generated: "2026-12-05"
---

# 4016. 两个不重叠子正方形的最大面积

> **难度**：中等　**主题**：数组 · 二分查找 · 动态规划 · 矩阵　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-area-of-two-non-overlapping-square-submatrices/)

## 一、题意与约束

给你一个大小为 `m × n` 的二维整数矩阵 `mat`，其中：

- `mat[r][c] == 1` 表示位于行 `r` 和列 `c` 的单元格是可用的。

- `mat[r][c] == 0` 表示它不可用。

你的任务是找到满足以下条件的 <strong>两个子矩阵</strong>：

- 这两个子矩阵都必须是边长为 `k` 的正方形。

- 这两个子矩阵不能共享任何单元格。

- 每个子矩阵只能覆盖 `mat[r][c] == 1` 的单元格。

返回单个正方形的最大可能面积。如果无法选择两个这样的正方形，则返回 0。

一个 <strong>子矩阵</strong> `(x1, y1, x2, y2)` 包括所有满足 `x1 <= x <= x2` 且 `y1 <= y <= y2` 的单元格 `mat[x][y]` 。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2026/06/13/image.png)

<strong>输入：</strong> mat = [[1,1,1,0],[1,1,1,1],[0,0,1,1]]

<strong>输出：</strong> 4

<strong>解释：</strong>

最大且相等的无重叠正方形的边长为 `k = 2`，面积为 4。

- 第一个正方形从左上角 `(0, 0)` 开始，覆盖单元格 `(0, 0)`、`(0, 1)`、`(1, 0)` 和 `(1, 1)`。

- 第二个正方形从左上角 `(1, 2)` 开始，覆盖单元格 `(1, 2)`、`(1, 3)`、`(2, 2)` 和 `(2, 3)`。

因此，答案是 4。

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2026/06/13/screenshot-2026-06-13-at-83728pm.png)

<strong>输入：</strong> mat = [[0,1],[1,0]]

<strong>输出：</strong> 1

<strong>解释：</strong>

最大且相等的无重叠正方形的边长为 `k = 1`，面积为 1。

- 第一个正方形从左上角 `(0, 1)` 开始，覆盖单元格 `(0, 1)`。

- 第二个正方形从左上角 `(1, 0)` 开始，覆盖单元格 `(1, 0)`。

因此，答案是 1。

<strong>示例 3：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2026/06/13/screenshot-2026-06-13-at-83751pm.png)

<strong>输入：</strong> mat = [[0,0],[0,1]]

<strong>输出：</strong> 0

<strong>解释：</strong>

只有一个可用的单元格，因此无法选择两个无重叠的正方形。因此，答案是 0。

<strong>提示：</strong>

- `mat.length == m`

- `mat[i].length == n`

- `1 <= m, n <= 500`

- `mat[i][j]` 是 0 或 1。

## 二、思考过程

先抓住题目的对象与目标：**两个不重叠子正方形的最大面积**。它被标记为「数组、二分查找、动态规划、矩阵」，难度为「中等」。

第一层思考：把“求一个最优值/方案数”转成“求一组状态的值”。先确定最后一步从哪里来，再倒推状态转移；用表格保存重叠子问题的答案，避免重复搜索。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **动态规划**。形式化建模如下：

设状态集合为 $S$，$dp[s]$ 表示到达状态 $s$ 的最优值或方案数。转移写作
$$dp[s]=\operatorname*{opt}_{t\in \operatorname{pre}(s)}\lbrace dp[t]\oplus w(t,s)\rbrace,$$
其中 $\operatorname{pre}(s)$ 是前驱集合，$\oplus$ 依题意取加、取最小或计数相加。初始状态满足 $dp[s_0]=base$，最终答案是目标状态的值。

![动态规划结构示意图](../assets/diagrams/dp.svg)

*图：状态依赖图：先算前驱，再算当前状态。*

## 四、算法设计

1. 定义状态与答案的对应关系
2. 写出转移方程和初值
3. 按依赖顺序递推
4. 从目标状态取答案

## 五、代码实现

```python3

class Solution:
    def maxArea(self, mat: List[List[int]]) -> int:
        m = len(mat)
        n = len(mat[0])
        pre = [[0] * (n + 1) for _ in range(m + 1)]
        for i in range(m):
            row = mat[i]
            pi = pre[i]
            pn = pre[i + 1]
            run = 0
            for j in range(n):
                run += row[j]
                pn[j + 1] = pi[j + 1] + run
        best = 0

        def ok(k):
            if k > m or k > n:
                return False
            R = m - k + 1
            C = n - k + 1
            # 每个 k 方块左上角处是否全 1
            top = [[False] * C for _ in range(R)]
            for r in range(R):
                pr0 = pre[r]
                pr1 = pre[r + k]
                rowout = top[r]
                for c in range(C):
                    s = pr1[c + k] - pr0[c + k] - pr1[c] + pr0[c]
                    if s == k * k:
                        rowout[c] = True
            # 先按行扫描分离：用一个分割线把两个方块上下分开
            rowHas = [any(top[r]) for r in range(R)]
            pre_h = [False] * (m + 1)
            for r in range(R):
                pre_h[r + k] = pre_h[r + k] or rowHas[r]
            for i in range(1, m + 1):
                if pre_h[i - 1]:
                    pre_h[i] = True
            suf_h = [False] * (m + 2)
            for r in range(R - 1, -1, -1):
                if rowHas[r]:
                    suf_h[r] = True
            for i in range(m - 1, -1, -1):
                if suf_h[i + 1]:
                    suf_h[i] = True
            for spl in range(0, m - 1):
                if pre_h[spl + 1] and suf_h[spl + 1]:
                    return True
            # 再按列扫描分离
            colHas = [False] * C
            for r in range(R):
                rowout = top[r]
                for c in range(C):
                    if rowout[c]:
                        colHas[c] = True
            pre_v = [False] * (n + 1)
            for c in range(C):
                pre_v[c + k] = pre_v[c + k] or colHas[c]
            for i in range(1, n + 1):
                if pre_v[i - 1]:
                    pre_v[i] = True
            suf_v = [False] * (n + 2)
            for c in range(C - 1, -1, -1):
                if colHas[c]:
                    suf_v[c] = True
            for i in range(n - 1, -1, -1):
                if suf_v[i + 1]:
                    suf_v[i] = True
            for spl in range(0, n - 1):
                if pre_v[spl + 1] and suf_v[spl + 1]:
                    return True
            return False

        lo, hi = 1, min(m, n)
        while lo <= hi:
            mid = (lo + hi) // 2
            if ok(mid):
                best = mid
                lo = mid + 1
            else:
                hi = mid - 1
        return best * best

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 20 处循环；首个循环在第 6 行：`pre = [[0] * (n + 1) for _ in range(m + 1)]` |
| 分支 | 13 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 19 行 `return False`；第 49 行 `return True` |

代码的骨架是“维护 动态规划 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

归纳假设：所有前驱状态的最优值已正确。转移枚举了到达当前状态的最后一步，故不漏解；取最优或计数相加保持最优性/计数完备性。

## 八、复杂度分析

- **时间**：O(状态数 × 单状态转移数)，常见为 O(n)、O(n²) 或 O(n·W)
- **空间**：O(状态数)，可用滚动数组压缩

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 初始化是否覆盖空状态/长度为 1 的状态
- 转移顺序是否保证前驱先算
- 答案取最大值还是计数相加

## 十、算法地图

```mermaid
flowchart LR
    A["读题：两个不重叠子正方形的最大面积"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

