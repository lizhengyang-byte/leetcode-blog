---
title: "2867. 统计树中的合法路径数目"
problem_id: "2867"
slug: "count-valid-paths-in-a-tree"
difficulty: "困难"
category: "动态规划"
tags: ["树", "深度优先搜索", "数学", "动态规划", "数论", "素性测试", "筛法", "素数筛法"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-valid-paths-in-a-tree/"
generated: "2026-12-05"
---

# 2867. 统计树中的合法路径数目

> **难度**：困难　**主题**：树 · 深度优先搜索 · 数学 · 动态规划 · 数论 · 素性测试 · 筛法 · 素数筛法　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-valid-paths-in-a-tree/)

## 一、题意与约束

给你一棵 `n` 个节点的无向树，节点编号为 `1` 到 `n` 。给你一个整数 `n` 和一个长度为 `n - 1` 的二维整数数组 `edges` ，其中 `edges[i] = [u<sub>i</sub>, v<sub>i</sub>]` 表示节点 `u<sub>i</sub>` 和 `v<sub>i</sub>` 在树中有一条边。

请你返回树中的 <strong>合法路径数目</strong> 。

如果在节点 `a` 到节点 `b` 之间 <strong>恰好有一个</strong> 节点的编号是质数，那么我们称路径 `(a, b)` 是 <strong>合法的</strong> 。

<strong>注意：</strong>

- 路径 `(a, b)` 指的是一条从节点 `a` 开始到节点 `b` 结束的一个节点序列，序列中的节点 <strong>互不相同</strong> ，且相邻节点之间在树上有一条边。

- 路径 `(a, b)` 和路径 `(b, a)` 视为 <strong>同一条</strong> 路径，且只计入答案 <strong>一次</strong> 。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2023/08/27/example1.png)

```
输入：n = 5, edges = [[1,2],[1,3],[2,4],[2,5]]
输出：4
解释：恰好有一个质数编号的节点路径有：
- (1, 2) 因为路径 1 到 2 只包含一个质数 2 。
- (1, 3) 因为路径 1 到 3 只包含一个质数 3 。
- (1, 4) 因为路径 1 到 4 只包含一个质数 2 。
- (2, 4) 因为路径 2 到 4 只包含一个质数 2 。
只有 4 条合法路径。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2023/08/27/example2.png)

```
输入：n = 6, edges = [[1,2],[1,3],[2,4],[3,5],[3,6]]
输出：6
解释：恰好有一个质数编号的节点路径有：
- (1, 2) 因为路径 1 到 2 只包含一个质数 2 。
- (1, 3) 因为路径 1 到 3 只包含一个质数 3 。
- (1, 4) 因为路径 1 到 4 只包含一个质数 2 。
- (1, 6) 因为路径 1 到 6 只包含一个质数 3 。
- (2, 4) 因为路径 2 到 4 只包含一个质数 2 。
- (3, 6) 因为路径 3 到 6 只包含一个质数 3 。
只有 6 条合法路径。
```

<strong>提示：</strong>

- `1 <= n <= 10⁵`

- `edges.length == n - 1`

- `edges[i].length == 2`

- `1 <= u<sub>i</sub>, v<sub>i</sub><= n`

- 输入保证 `edges` 形成一棵合法的树。

## 二、思考过程

先抓住题目的对象与目标：**统计树中的合法路径数目**。它被标记为「树、深度优先搜索、数学、动态规划」，难度为「困难」。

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
    def countPaths(self, n: int, edges: List[List[int]]) -> int:
        prime = [True] * (n + 1)
        prime[0] = False
        if n >= 1:
            prime[1] = False
        i = 2
        while i * i <= n:
            if prime[i]:
                for j in range(i * i, n + 1, i):
                    prime[j] = False
            i += 1
        adj = [[] for _ in range(n + 1)]
        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)
        comp = [-1] * (n + 1)
        sizes = []
        for st in range(1, n + 1):
            if prime[st] or comp[st] != -1:
                continue
            cid = len(sizes)
            cnt = 0
            stack = [st]
            comp[st] = cid
            while stack:
                u = stack.pop()
                cnt += 1
                for w in adj[u]:
                    if not prime[w] and comp[w] == -1:
                        comp[w] = cid
                        stack.append(w)
            sizes.append(cnt)
        ans = 0
        for p in range(2, n + 1):
            if not prime[p]:
                continue
            ids = set()
            for w in adj[p]:
                if not prime[w]:
                    ids.add(comp[w])
            s = 0
            sq = 0
            for cid in ids:
                sz = sizes[cid]
                s += sz
                sq += sz * sz
            ans += s + (s * s - sq) // 2
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 10 处循环；首个循环在第 9 行：`while i * i <= n:` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引；栈保存待处理状态 |
| 返回 | 第 50 行 `return ans` |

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
    A["读题：统计树中的合法路径数目"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

