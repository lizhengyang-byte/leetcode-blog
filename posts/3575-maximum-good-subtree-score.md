---
title: "3575. 最大好子树分数"
problem_id: "3575"
slug: "maximum-good-subtree-score"
difficulty: "困难"
category: "动态规划"
tags: ["位运算", "树", "深度优先搜索", "数组", "动态规划", "位掩码"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-good-subtree-score/"
generated: "2026-12-05"
---

# 3575. 最大好子树分数

> **难度**：困难　**主题**：位运算 · 树 · 深度优先搜索 · 数组 · 动态规划 · 位掩码　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-good-subtree-score/)

## 一、题意与约束

给你一个根节点为 0 的无向树，包含 `n` 个节点，编号从 0 到 `n - 1`。每个节点 `i` 都有一个整数值 `vals[i]`，其父节点为 `par[i]` 。

从一个节点 <strong>子树</strong>内选取部分节点，它们的数值组成一个 <strong>子集</strong>，如果所选数值的十进制表示中，从 0 到 9 每个数字在所有数的数位最多出现一次，那么我们称它是 <strong>好</strong>子集。

一个好子集的 <strong>分数</strong>是其节点值的总和。

定义一个长度为 `n` 的数组 `maxScore`，其中 `maxScore[u]` 表示以节点 `u` 为根的子树（包括 `u` 本身及其所有后代）中，好子集的最大可能值总和。

返回 `maxScore` 中所有值的总和。

由于答案可能很大，请将其对 `10⁹+ 7` <strong>取模</strong> 后返回。

数组的 <strong>子集</strong>是选取数组中元素得到的集合（可能为空）。

<strong>示例 1:</strong>

<strong>输入:</strong> vals = [2,3], par = [-1,0]

<strong>输出:</strong> 8

<strong>解释:</strong>

![题面示意图](https://pic.leetcode.cn/1749281526-IiXefp-screenshot-2025-04-29-at-150754.png)

- 以节点 0 为根的子树包括节点 `{0, 1}`。子集 `{2, 3}` 是<em></em>好的，因为数字 2 和 3 只出现一次。此子集的分数是 `2 + 3 = 5`。

- 以节点 1 为根的子树只包括节点 `{1}`。子集 `{3}` 是<em></em>好的。此子集的分数是 3。

- `maxScore` 数组为 `[5, 3]`，并且 `maxScore` 中所有值的总和是 `5 + 3 = 8`。因此，答案是 8。

<strong>示例 2:</strong>

<strong>输入:</strong> vals = [1,5,2], par = [-1,0,0]

<strong>输出:</strong> 15

<strong>解释:</strong>

<strong>

![题面示意图](https://pic.leetcode.cn/1749281526-byGNAL-screenshot-2025-04-29-at-151408.png)

</strong>

- 以节点 0 为根的子树包括节点 `{0, 1, 2}`。子集 `{1, 5, 2}` 是<em></em>好的，因为数字 1、5 和 2 只出现一次。此子集的分数是 `1 + 5 + 2 = 8`。

- 以节点 1 为根的子树只包括节点 `{1}`。子集 `{5}` 是<em></em>好的。此子集的分数是 5。

- 以节点 2 为根的子树只包括节点 `{2}`。子集 `{2}` 是<em></em>好的。此子集的分数是 2。

- `maxScore` 数组为 `[8, 5, 2]`，并且 `maxScore` 中所有值的总和是 `8 + 5 + 2 = 15`。因此，答案是 15。

<strong>示例 3:</strong>

<strong>输入:</strong> vals = [34,1,2], par = [-1,0,1]

<strong>输出:</strong> 42

<strong>解释:</strong>

![题面示意图](https://pic.leetcode.cn/1749281526-aAsfns-screenshot-2025-04-29-at-151747.png)

- 以节点 0 为根的子树包括节点 `{0, 1, 2}`。子集 `{34, 1, 2}` 是<em></em>好的，因为数字 3、4、1 和 2 只出现一次。此子集的分数是 `34 + 1 + 2 = 37`。

- 以节点 1 为根的子树包括节点 `{1, 2}`。子集 `{1, 2}` 是<em></em>好的，因为数字 1 和 2 只出现一次。此子集的分数是 `1 + 2 = 3`。

- 以节点 2 为根的子树只包括节点 `{2}`。子集 `{2}` 是<em></em>好的。此子集的分数是 2。

- `maxScore` 数组为 `[37, 3, 2]`，并且 `maxScore` 中所有值的总和是 `37 + 3 + 2 = 42`。因此，答案是 42。

<strong>示例 4:</strong>

<strong>输入:</strong> vals = [3,22,5], par = [-1,0,1]

<strong>输出:</strong> 18

<strong>解释:</strong>

- 以节点 0 为根的子树包括节点 `{0, 1, 2}`。子集 `{3, 22, 5}` 不是好子集，因为数字 2 出现两次。子集 `{3, 5}` 是好子集，此子集的分数是 `3 + 5 = 8`。

- 以节点 1 为根的子树包括节点 `{1, 2}`。子集 `{22, 5}` 不是好子集，因为数字 2 出现两次。子集 `{5}` 是好子集，此子集的分数是 5。

- 以节点 2 为根的子树包括 `{2}`。子集 `{5}` 是<em></em>好的。此子集的分数是 5。

- `maxScore` 数组为 `[8, 5, 5]`，并且 `maxScore` 中所有值的总和是 `8 + 5 + 5 = 18`。因此，答案是 18。

<strong>提示:</strong>

- `1 <= n == vals.length <= 500`

- `1 <= vals[i] <= 10⁹`

- `par.length == n`

- `par[0] == -1`

- 对于 `[1, n - 1]` 中的每一个 `i` ，都有 `0 <= par[i] < n` 。

- 输入生成保证父数组 `par` 表示一棵有效的树。

## 二、思考过程

先抓住题目的对象与目标：**最大好子树分数**。它被标记为「位运算、树、深度优先搜索、数组」，难度为「困难」。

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
from typing import List

class Solution:
    def goodSubtreeSum(self, vals: List[int], par: List[int]) -> int:
        MOD = 10**9 + 7
        n = len(vals)
        children = [[] for _ in range(n)]
        root = 0
        for i in range(1, n):
            children[par[i]].append(i)

        masks = []
        ok = []
        for v in vals:
            m = 0
            good = True
            t = v
            while t:
                d = t % 10
                if m >> d & 1:
                    good = False
                    break
                m |= 1 << d
                t //= 10
            masks.append(m)
            ok.append(good)

        order = [0]
        for u in order:
            order.extend(children[u])
        dp_all = [None] * n
        mx = [0] * n
        for u in reversed(order):
            cur = {0: 0}
            for ch in children[u]:
                child = dp_all[ch]
                if len(cur) > len(child):
                    cur, child = child, cur
                new = {}
                for m1, v1 in cur.items():
                    for m2, v2 in child.items():
                        if not (m1 & m2):
                            nm = m1 | m2
                            nv = v1 + v2
                            old = new.get(nm)
                            if old is None or nv > old:
                                new[nm] = nv
                # ensure 0 state
                if 0 not in new:
                    new[0] = 0
                cur = new
            if ok[u]:
                vm = masks[u]
                upd = {}
                for m, v in cur.items():
                    if not (m & vm):
                        nm = m | vm
                        nv = v + vals[u]
                        if nv > cur.get(nm, -1):
                            upd[nm] = nv
                for m, v in upd.items():
                    if v > cur.get(m, -1):
                        cur[m] = v
            dp_all[u] = cur
            mx[u] = max(cur.values())

        return sum(mx) % MOD

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 11 处循环；首个循环在第 7 行：`children = [[] for _ in range(n)]` |
| 分支 | 9 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 67 行 `return sum(mx) % MOD` |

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
    A["读题：最大好子树分数"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

