---
title: "3288. 最长上升路径的长度"
problem_id: "3288"
slug: "length-of-the-longest-increasing-path"
difficulty: "困难"
category: "动态规划"
tags: ["数组", "二分查找", "排序", "最长上升子序列"]
language: "Python 3"
source: "https://leetcode.cn/problems/length-of-the-longest-increasing-path/"
generated: "2026-12-05"
---

# 3288. 最长上升路径的长度

> **难度**：困难　**主题**：数组 · 二分查找 · 排序 · 最长上升子序列　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/length-of-the-longest-increasing-path/)

## 一、题意与约束

给你一个长度为 `n` 的二维整数数组 `coordinates` 和一个整数 `k` ，其中 `0 <= k < n` 。

`coordinates[i] = [x<sub>i</sub>, y<sub>i</sub>]` 表示二维平面里一个点 `(x<sub>i</sub>, y<sub>i</sub>)` 。

如果一个点序列 `(x<sub>1</sub>, y<sub>1</sub>)`, `(x<sub>2</sub>, y<sub>2</sub>)`, `(x<sub>3</sub>, y<sub>3</sub>)`, ..., `(x<sub>m</sub>, y<sub>m</sub>)` 满足以下条件，那么我们称它是一个长度为 `m` 的 <strong>上升序列</strong> ：

- 对于所有满足 `1 <= i < m` 的 `i` 都有 `x<sub>i</sub>< x<sub>i + 1</sub>` 且 `y<sub>i</sub>< y<sub>i + 1</sub>` 。

- 对于所有 `1 <= i <= m` 的 `i` 对应的点 `(x<sub>i</sub>, y<sub>i</sub>)` 都在给定的坐标数组里。

请你返回包含坐标 `coordinates[k]` 的 <strong>最长上升路径</strong> 的长度。

<strong>示例 1：</strong>

<strong>输入：</strong>coordinates = [[3,1],[2,2],[4,1],[0,0],[5,3]], k = 1

<strong>输出：</strong>3

<strong>解释：</strong>

`(0, 0)` ，`(2, 2)` ，`(5, 3)` 是包含坐标 `(2, 2)` 的最长上升路径。

<strong>示例 2：</strong>

<strong>输入：</strong>coordinates = [[2,1],[7,0],[5,6]], k = 2

<strong>输出：</strong>2

<strong>解释：</strong>

`(2, 1)` ，`(5, 6)` 是包含坐标 `(5, 6)` 的最长上升路径。

<strong>提示：</strong>

- `1 <= n == coordinates.length <= 10⁵`

- `coordinates[i].length == 2`

- `0 <= coordinates[i][0], coordinates[i][1] <= 10⁹`

- `coordinates` 中的元素 <strong>互不相同</strong> 。

- `0 <= k <= n - 1`

## 二、思考过程

先抓住题目的对象与目标：**最长上升路径的长度**。它被标记为「数组、二分查找、排序、最长上升子序列」，难度为「困难」。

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
    def maxPathLength(self, coordinates: List[int], k: int) -> int:
        n = len(coordinates)
        def solve(pts):
            ys = sorted(set(p[1] for p in pts))
            rank = {v: i + 1 for i, v in enumerate(ys)}
            m = len(ys)
            tree = [0] * (m + 1)
            res = [0] * n
            pts.sort(key=lambda p: (p[0], p[1]))
            i = 0
            L = n
            while i < L:
                j = i
                grp = []
                while j < L and pts[j][0] == pts[i][0]:
                    yy = rank[pts[j][1]]
                    best = 0
                    t = yy - 1
                    while t > 0:
                        if tree[t] > best:
                            best = tree[t]
                        t -= t & (-t)
                    grp.append((yy, best + 1, pts[j][2]))
                    j += 1
                for yy, val, idx in grp:
                    res[idx] = val
                    t = yy
                    while t <= m:
                        if val > tree[t]:
                            tree[t] = val
                        t += t & (-t)
                i = j
            return res
        p1 = [(x, y, i) for i, (x, y) in enumerate(coordinates)]
        f = solve(p1)
        p2 = [(-x, -y, i) for i, (x, y) in enumerate(coordinates)]
        g = solve(p2)
        return f[k] + g[k] - 1

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 9 处循环；首个循环在第 6 行：`ys = sorted(set(p[1] for p in pts))` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；哈希容器去重/索引 |
| 返回 | 第 35 行 `return res`；第 40 行 `return f[k] + g[k] - 1` |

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
    A["读题：最长上升路径的长度"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

