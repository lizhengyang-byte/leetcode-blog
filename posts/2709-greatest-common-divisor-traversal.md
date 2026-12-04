---
title: "2709. 最大公约数遍历"
problem_id: "2709"
slug: "greatest-common-divisor-traversal"
difficulty: "困难"
category: "图论"
tags: ["并查集", "数组", "数学", "最大公约数", "数论", "质因数分解", "欧几里得算法"]
language: "Python 3"
source: "https://leetcode.cn/problems/greatest-common-divisor-traversal/"
generated: "2026-12-04"
---

# 2709. 最大公约数遍历

> **难度**：困难　**主题**：并查集 · 数组 · 数学 · 最大公约数 · 数论 · 质因数分解 · 欧几里得算法　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/greatest-common-divisor-traversal/)

## 一、题意与约束

给你一个下标从 <strong>0</strong> 开始的整数数组 `nums` ，你可以在一些下标之间遍历。对于两个下标 `i` 和 `j`（`i != j`），当且仅当 `gcd(nums[i], nums[j]) > 1` 时，我们可以在两个下标之间通行，其中 `gcd` 是两个数的 <strong>最大公约数</strong> 。

你需要判断 `nums` 数组中 <strong>任意</strong>两个满足 `i < j` 的下标 `i` 和 `j` ，是否存在若干次通行可以从 `i` 遍历到 `j` 。

如果任意满足条件的下标对都可以遍历，那么返回 `true` ，否则返回 `false` 。

<strong>示例 1：</strong>

```
输入：nums = [2,3,6]
输出：true
解释：这个例子中，总共有 3 个下标对：(0, 1) ，(0, 2) 和 (1, 2) 。
从下标 0 到下标 1 ，我们可以遍历 0 -> 2 -> 1 ，我们可以从下标 0 到 2 是因为 gcd(nums[0], nums[2]) = gcd(2, 6) = 2 > 1 ，从下标 2 到 1 是因为 gcd(nums[2], nums[1]) = gcd(6, 3) = 3 > 1 。
从下标 0 到下标 2 ，我们可以直接遍历，因为 gcd(nums[0], nums[2]) = gcd(2, 6) = 2 > 1 。同理，我们也可以从下标 1 到 2 因为 gcd(nums[1], nums[2]) = gcd(3, 6) = 3 > 1 。
```

<strong>示例 2：</strong>

```
输入：nums = [3,9,5]
输出：false
解释：我们没法从下标 0 到 2 ，所以返回 false 。
```

<strong>示例 3：</strong>

```
输入：nums = [4,3,12,8]
输出：true
解释：总共有 6 个下标对：(0, 1) ，(0, 2) ，(0, 3) ，(1, 2) ，(1, 3) 和 (2, 3) 。所有下标对之间都存在可行的遍历，所以返回 true 。
```

<strong>提示：</strong>

- `1 <= nums.length <= 10⁵`

- `1 <= nums[i] <= 10⁵`

## 二、思考过程

先抓住题目的对象与目标：**最大公约数遍历**。它被标记为「并查集、数组、数学、最大公约数」，难度为「困难」。

第一层思考：把元素间关系写成边，问题就从“枚举组合”转为“在图上传播信息”。先确认是有向/无向、带权/无权，再选择遍历、最短路或连通性工具。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **图论**。形式化建模如下：

图 $G=(V,E)$，边权 $w:E\to\mathbb{R}$。BFS 按层扩展，满足
$$dist[v]=dist[u]+1,\quad (u,v)\in E,$$
得到无权图最短路；带权非负边使用 Dijkstra 的松弛
$$dist[v]=\min(dist[v],dist[u]+w(u,v)).$$
连通分量则等价于顶点集上的等价关系。

![图论结构示意图](../assets/diagrams/graph.svg)

*图：图模型：顶点是对象，边是关系或代价。*

## 四、算法设计

1. 建图并确定边权
2. 选择 BFS/DFS/最短路
3. 维护距离或访问标记
4. 汇总连通块或目标点

## 五、代码实现

```python3

class Solution:
    def canTraverseAllPairs(self, nums: List[int]) -> bool:
        n = len(nums)
        if n == 1:
            return True
        if 1 in nums:
            return False
        M = max(nums)
        spf = list(range(M + 1))
        i = 2
        while i * i <= M:
            if spf[i] == i:
                for j in range(i * i, M + 1, i):
                    if spf[j] == j:
                        spf[j] = i
            i += 1
        par = {}
        def find(x):
            if x not in par:
                par[x] = x
                return x
            root = x
            while par[root] != root:
                root = par[root]
            while par[x] != root:
                par[x], x = root, par[x]
            return root
        def union(a, b):
            ra, rb = find(a), find(b)
            if ra != rb:
                par[ra] = rb
        for i, v in enumerate(nums):
            x = v
            while x > 1:
                p = spf[x]
                union(i, ('p', p))
                while x % p == 0:
                    x //= p
        r = find(0)
        for i in range(1, n):
            if find(i) != r:
                return False
        return True

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 8 处循环；首个循环在第 12 行：`while i * i <= M:` |
| 分支 | 7 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 6 行 `return True`；第 8 行 `return False` |

代码的骨架是“维护 图论 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

BFS 按距离分层，首次到达即最短；Dijkstra 每次取出当前最小未确定点，非负边保证其距离不再被改进。

## 八、复杂度分析

- **时间**：O(|V| + |E|)（BFS/DFS）或 O(|E| log |V|)（最短路）
- **空间**：O(|V| + |E|)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 重边与自环
- 节点编号 0/1 基准
- 非连通图

## 十、算法地图

```mermaid
flowchart LR
    A["读题：最大公约数遍历"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。


## 十二、深读：从会写到写对

这道题适合作为 **图论** 的迁移训练。深读要区分“图的表示”与“图的算法”。邻接表省空间、邻接矩阵省判断；BFS 的正确性来自队列的层序性，Dijkstra 的正确性来自非负边权下的贪心选择。把松弛写成三角不等式，就能看清为什么负权会让贪心失效。

把当前解法拆成三层：

1. **表示层**：输入被压缩成什么状态？状态必须足够小，且能区分不同答案。
2. **转移层**：每一步只改变常数个状态；若一次改变太多，说明状态定义还不够抽象。
3. **证明层**：用「初始成立 → 转移保持 → 终止给出答案」三段式检查，而不是只靠样例。

进一步追问：如果数据规模扩大十倍，当前最昂贵的操作是什么？能否用预处理、单调性、空间换时间或在线维护把它压掉？把答案写进代码注释，下一篇同类题就能直接复用这套骨架。
