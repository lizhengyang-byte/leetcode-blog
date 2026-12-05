---
title: "LCP 05. 发 LeetCoin"
problem_id: "LCP 05"
slug: "coin-bonus"
difficulty: "困难"
category: "树与递归"
tags: ["树状数组", "线段树", "数组"]
language: "Python 3"
source: "https://leetcode.cn/problems/coin-bonus/"
generated: "2026-12-05"
---

# LCP 05. 发 LeetCoin

> **难度**：困难　**主题**：树状数组 · 线段树 · 数组　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/coin-bonus/)

## 一、题意与约束

力扣决定给一个刷题团队发`LeetCoin`作为奖励。同时，为了监控给大家发了多少`LeetCoin`，力扣有时候也会进行查询。

该刷题团队的管理模式可以用一棵树表示：

- 团队只有一个负责人，编号为1。除了该负责人外，每个人有且仅有一个领导（负责人没有领导）；

- 不存在循环管理的情况，如A管理B，B管理C，C管理A。

力扣想进行的操作有以下三种：

- 给团队的一个成员（也可以是负责人）发一定数量的`LeetCoin`；

- 给团队的一个成员（也可以是负责人），以及他/她管理的所有人（即他/她的下属、他/她下属的下属，……），发一定数量的`LeetCoin`；

- 查询某一个成员（也可以是负责人），以及他/她管理的所有人被发到的`LeetCoin`之和。

<strong>输入：</strong>

- `N`表示团队成员的个数（编号为1～N，负责人为1）；

- `leadership`是大小为`(N - 1) * 2`的二维数组，其中每个元素`[a, b]`代表`b`是`a`的下属；

- `operations`是一个长度为`Q`的二维数组，代表以时间排序的操作，格式如下：

- `operations[i][0] = 1`: 代表第一种操作，`operations[i][1]`代表成员的编号，`operations[i][2]`代表`LeetCoin`的数量；

- `operations[i][0] = 2`: 代表第二种操作，`operations[i][1]`代表成员的编号，`operations[i][2]`代表`LeetCoin`的数量；

- `operations[i][0] = 3`: 代表第三种操作，`operations[i][1]`代表成员的编号；

<strong>输出：</strong>

返回一个数组，数组里是每次<strong>查询</strong>的返回值（发`LeetCoin`的操作不需要任何返回值）。由于发的`LeetCoin`很多，请把每次查询的结果模`1e9+7 (1000000007)`。

<strong>示例 1：</strong>

```
输入：N = 6, leadership = [[1, 2], [1, 6], [2, 3], [2, 5], [1, 4]], operations = [[1, 1, 500], [2, 2, 50], [3, 1], [2, 6, 15], [3, 1]]
输出：[650, 665]
解释：团队的管理关系见下图。
第一次查询时，每个成员得到的LeetCoin的数量分别为（按编号顺序）：500, 50, 50, 0, 50, 0;
第二次查询时，每个成员得到的LeetCoin的数量分别为（按编号顺序）：500, 50, 50, 0, 50, 15.
```

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2019/09/09/coin_example_1.jpg)

<strong>限制：</strong>

- `1 <= N <= 50000`

- `1 <= Q <= 50000`

- `operations[i][0] != 3 时，1 <= operations[i][2] <= 5000`

## 二、思考过程

先抓住题目的对象与目标：**发 LeetCoin**。它被标记为「树状数组、线段树、数组」，难度为「困难」。

第一层思考：树的结构天然递归：整棵树的答案由若干子树的答案组合而成。先定义子问题返回什么，再决定先序、后序或层序合并。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **树与递归**。形式化建模如下：

以 $u$ 为根的子树记为 $T(u)$。若子问题的解为 $F(u)$，常见合并式为
$$F(u)=\bigoplus_{v\in child(u)} F(v)\ \oplus\ val(u),$$
其中 $\oplus$ 依题意取和、最值或计数。递归深度等于树高 $h$，最坏 $h=n$。

![树与递归结构示意图](../assets/diagrams/tree.svg)

*图：子树分解：递归返回值合并为父节点答案。*

## 四、算法设计

1. 定义递归函数返回值
2. 处理空节点
3. 递归子树并合并
4. 返回当前子树答案

## 五、代码实现

```python3

from typing import List

MOD = 1000000007

class Solution:
    def bonus(self, n: int, leadership: List[List[int]], operations: List[List[int]]) -> List[int]:
        adj = [[] for _ in range(n + 1)]
        for a, b in leadership:
            adj[a].append(b)

        tin = [0] * (n + 1)
        tout = [0] * (n + 1)
        timer = 0
        dfs = [(1, 0)]
        while dfs:
            node, state = dfs.pop()
            if state == 0:
                timer += 1
                tin[node] = timer
                dfs.append((node, 1))
                for ch in reversed(adj[node]):
                    dfs.append((ch, 0))
            else:
                tout[node] = timer

        size = timer
        bit1 = [0] * (size + 2)
        bit2 = [0] * (size + 2)

        def add(bit, i, d):
            while i <= size:
                bit[i] = (bit[i] + d) % MOD
                i += i & -i

        def pref(bit, i):
            s = 0
            while i > 0:
                s = (s + bit[i]) % MOD
                i -= i & -i
            return s

        def range_add(l, r, d):
            add(bit1, l, d)
            add(bit1, r + 1, -d)
            add(bit2, l, d * (l - 1))
            add(bit2, r + 1, -d * r)

        def prefix(i):
            return pref(bit1, i) * i - pref(bit2, i)

        def range_sum(l, r):
            return (prefix(r) - prefix(l - 1)) % MOD

        ans = []
        for op in operations:
            if op[0] == 1:
                _, u, c = op
                range_add(tin[u], tin[u], c)
            elif op[0] == 2:
                _, u, c = op
                range_add(tin[u], tout[u], c)
            else:
                _, u = op
                ans.append(range_sum(tin[u], tout[u]) % MOD)
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 6 行定义主入口/主体结构 |
| 迭代 | 7 处循环；首个循环在第 8 行：`adj = [[] for _ in range(n + 1)]` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 41 行 `return s`；第 50 行 `return pref(bit1, i) * i - pref(bit2, i)` |

代码的骨架是“维护 树与递归 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

对树高归纳：叶子直接成立；若所有子树答案正确，则父节点按定义合并后正确。

## 八、复杂度分析

- **时间**：O(n)（每个节点访问常数次）或 O(n log n)
- **空间**：O(h) 递归栈，h 为树高

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 空节点
- 单节点
- 递归深度与栈溢出

## 十、算法地图

```mermaid
flowchart LR
    A["读题：发 LeetCoin"] --> B["抽象：树与递归"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **树与递归** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。


## 十二、深读：从会写到写对

这道题适合作为 **树与递归** 的迁移训练。深读要区分“返回值”与“全局答案”。返回值用于向父节点汇报子问题的结果，全局答案用于跨子树组合。很多树题写错，不是递归不会，而是把两者混在一个变量里；先定义返回类型，再决定在哪里更新答案。

把当前解法拆成三层：

1. **表示层**：输入被压缩成什么状态？状态必须足够小，且能区分不同答案。
2. **转移层**：每一步只改变常数个状态；若一次改变太多，说明状态定义还不够抽象。
3. **证明层**：用「初始成立 → 转移保持 → 终止给出答案」三段式检查，而不是只靠样例。

进一步追问：如果数据规模扩大十倍，当前最昂贵的操作是什么？能否用预处理、单调性、空间换时间或在线维护把它压掉？把答案写进代码注释，下一篇同类题就能直接复用这套骨架。
