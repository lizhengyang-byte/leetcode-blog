---
title: "4086. 覆盖目标区间的最少区间"
problem_id: "4086"
slug: "minimum-interval-selection-to-cover-target-intervals"
difficulty: "困难"
category: "综合算法"
tags: []
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-interval-selection-to-cover-target-intervals/"
generated: "2026-12-05"
---

# 4086. 覆盖目标区间的最少区间

> **难度**：困难　**主题**：算法　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-interval-selection-to-cover-target-intervals/)

## 一、题意与约束

给你两个二维整数数组 `availableIntervals` 和 `targetIntervals`，每个数组都表示一系列 <strong>闭区间</strong>。

从 `availableIntervals` 中选择一个 <strong>子集</strong>，使得 `targetIntervals` 中任何区间包含的 <strong>每一个实数点</strong> 都属于至少一个被选中的区间。

目标区间之外的点不需要被覆盖。选中的区间可以相互重叠，也可以延伸到目标区间之外。

返回你需要选择的 <strong>最小</strong> 区间数量。如果无法覆盖所有的目标区间，返回 `-1`。

数组的 <strong>子集</strong> 是指从该数组中选择的一些元素（可能不选择任何元素）组成的集合。

<strong>示例 1：</strong>

<strong>输入：</strong> availableIntervals = [[1,4],[1,7],[3,9],[5,10],[10,15]], targetIntervals = [[1,3],[2,5],[7,8],[10,13],[11,15],[12,13]]

<strong>输出：</strong> 3

<strong>解释：</strong>

目标区间覆盖了 `[1, 5]`、`[7, 8]` 和 `[10, 15]` 的范围。通过从 `availableIntervals` 中选择 `[1, 4]`、`[3, 9]` 和 `[10, 15]`，可以用三个区间完全覆盖所有的目标区间。

<strong>示例 2：</strong>

<strong>输入：</strong> availableIntervals = [[4,6],[1,4],[2,5]], targetIntervals = [[3,4],[2,5],[6,7]]

<strong>输出：</strong> -1

<strong>解释：</strong>

无法从 `availableIntervals` 中选择区间来覆盖 `targetIntervals` 中的所有区间。

<strong>示例 3：</strong>

<strong>输入：</strong> availableIntervals = [[1,2],[3,4]], targetIntervals = [[1,4]]

<strong>输出：</strong> -1

<strong>解释：</strong>

即使选择所有可用的区间，也会使介于 2 和 3 之间的每一个实数点处于未覆盖状态。例如，2.5 属于目标区间，但不属于任何可用的区间。

<strong>提示：</strong>

- `1 <= availableIntervals.length, targetIntervals.length <= 5 * 10⁴`

- `availableIntervals[i].length == targetIntervals[j].length == 2`

- `1 <= availableIntervals[i][0] <= availableIntervals[i][1] <= 10⁵`

- `1 <= targetIntervals[j][0] <= targetIntervals[j][1] <= 10⁵`

## 二、思考过程

先抓住题目的对象与目标：**覆盖目标区间的最少区间**。它被标记为「基础算法」，难度为「困难」。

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

class Solution:
    def minSelection(self, availableIntervals: list[list[int]], targetIntervals: list[list[int]]) -> int:
        segs = []
        for a, b in sorted(targetIntervals):
            if segs and a <= segs[-1][1]:
                if b > segs[-1][1]:
                    segs[-1][1] = b
            else:
                segs.append([a, b])
        av = sorted(availableIntervals)
        m = len(av)
        i = 0
        cnt = 0
        covered = -10**18
        for s, e in segs:
            while covered < e:
                cur = covered if covered >= s else s
                best = -10**18
                while i < m and av[i][0] <= cur:
                    if av[i][1] > best:
                        best = av[i][1]
                    i += 1
                if covered < s:
                    if best < s:
                        return -1
                else:
                    if best <= covered:
                        return -1
                covered = best
                cnt += 1
        return cnt

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 5 行：`for a, b in sorted(targetIntervals):` |
| 分支 | 9 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 26 行 `return -1`；第 29 行 `return -1` |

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
    A["读题：覆盖目标区间的最少区间"] --> B["抽象：综合算法"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **综合算法** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

