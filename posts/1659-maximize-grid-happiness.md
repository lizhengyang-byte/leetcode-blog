---
title: "1659. 最大化网格幸福感"
problem_id: "1659"
slug: "maximize-grid-happiness"
difficulty: "困难"
category: "动态规划"
tags: ["位运算", "记忆化", "动态规划", "位掩码"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximize-grid-happiness/"
generated: "2026-12-05"
---

# 1659. 最大化网格幸福感

> **难度**：困难　**主题**：位运算 · 记忆化 · 动态规划 · 位掩码　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximize-grid-happiness/)

## 一、题意与约束

给你四个整数 `m`、`n`、`introvertsCount` 和 `extrovertsCount` 。有一个 `m x n` 网格，和两种类型的人：内向的人和外向的人。总共有 `introvertsCount` 个内向的人和 `extrovertsCount` 个外向的人。

请你决定网格中应当居住多少人，并为每个人分配一个网格单元。 注意，<strong>不必</strong> 让所有人都生活在网格中。

每个人的 <strong>幸福感</strong> 计算如下：

- 内向的人 <strong>开始</strong> 时有 `120` 个幸福感，但每存在一个邻居（内向的或外向的）他都会 <strong>失去</strong> `30` 个幸福感。

- 外向的人 <strong>开始</strong> 时有 `40` 个幸福感，每存在一个邻居（内向的或外向的）他都会 <strong>得到</strong> `20` 个幸福感。

邻居是指居住在一个人所在单元的上、下、左、右四个直接相邻的单元中的其他人。

<strong>网格幸福感</strong> 是每个人幸福感的 <strong>总和</strong> 。 返回 <strong>最大可能的网格幸福感</strong> 。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/11/15/grid_happiness.png)

```
输入：m = 2, n = 3, introvertsCount = 1, extrovertsCount = 2
输出：240
解释：假设网格坐标 (row, column) 从 1 开始编号。
将内向的人放置在单元 (1,1) ，将外向的人放置在单元 (1,3) 和 (2,3) 。
- 位于 (1,1) 的内向的人的幸福感：120（初始幸福感）- (0 * 30)（0 位邻居）= 120
- 位于 (1,3) 的外向的人的幸福感：40（初始幸福感）+ (1 * 20)（1 位邻居）= 60
- 位于 (2,3) 的外向的人的幸福感：40（初始幸福感）+ (1 * 20)（1 位邻居）= 60
网格幸福感为：120 + 60 + 60 = 240
上图展示该示例对应网格中每个人的幸福感。内向的人在浅绿色单元中，而外向的人在浅紫色单元中。
```

<strong>示例 2：</strong>

```
输入：m = 3, n = 1, introvertsCount = 2, extrovertsCount = 1
输出：260
解释：将内向的人放置在单元 (1,1) 和 (3,1) ，将外向的人放置在单元 (2,1) 。
- 位于 (1,1) 的内向的人的幸福感：120（初始幸福感）- (1 * 30)（1 位邻居）= 90
- 位于 (2,1) 的外向的人的幸福感：40（初始幸福感）+ (2 * 20)（2 位邻居）= 80
- 位于 (3,1) 的内向的人的幸福感：120（初始幸福感）- (1 * 30)（1 位邻居）= 90
网格幸福感为 90 + 80 + 90 = 260
```

<strong>示例 3：</strong>

```
输入：m = 2, n = 2, introvertsCount = 4, extrovertsCount = 0
输出：240
```

<strong>提示：</strong>

- `1 <= m, n <= 5`

- `0 <= introvertsCount, extrovertsCount <= min(m * n, 6)`

## 二、思考过程

先抓住题目的对象与目标：**最大化网格幸福感**。它被标记为「位运算、记忆化、动态规划、位掩码」，难度为「困难」。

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
    def getMaxGridHappiness(self, m, n, introvertsCount, extrovertsCount):
        size = 3 ** n
        profiles = []
        for st in range(size):
            v = st
            row = []
            for i in range(n):
                row.append(v % 3)
                v //= 3
            profiles.append(row)
        def vertical(a, b):
            if a == 0 or b == 0:
                return 0
            if a == 1 and b == 1:
                return -60
            if a == 1 or b == 1:
                return -10
            return 40
        lines = []
        for st in range(size):
            row = profiles[st]
            base = 0
            ci = ce = 0
            for i, c in enumerate(row):
                if c == 1:
                    base += 120
                    ci += 1
                elif c == 2:
                    base += 40
                    ce += 1
                if i > 0:
                    base += vertical(c, row[i - 1])
            lines.append((base, ci, ce))
        NEG = -10**9
        dp = {}
        for st in range(size):
            base, ci, ce = lines[st]
            if ci <= introvertsCount and ce <= extrovertsCount:
                dp[(st, ci, ce)] = base
        for _ in range(1, m):
            ndp = {}
            for (prev, ui, ue), cur in dp.items():
                prow = profiles[prev]
                for st in range(size):
                    base, di, de = lines[st]
                    ni = ui + di
                    ne = ue + de
                    if ni > introvertsCount or ne > extrovertsCount:
                        continue
                    srow = profiles[st]
                    extra = 0
                    for i in range(n):
                        extra += vertical(prow[i], srow[i])
                    v = cur + extra + base
                    key = (st, ni, ne)
                    if v > ndp.get(key, NEG):
                        ndp[key] = v
            dp = ndp
        return max(dp.values()) if dp else 0

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 9 处循环；首个循环在第 5 行：`for st in range(size):` |
| 分支 | 10 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；哈希容器去重/索引 |
| 返回 | 第 14 行 `return 0`；第 16 行 `return -60` |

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
    A["读题：最大化网格幸福感"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

