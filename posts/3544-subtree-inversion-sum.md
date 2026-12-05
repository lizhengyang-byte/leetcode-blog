---
title: "3544. 子树反转和"
problem_id: "3544"
slug: "subtree-inversion-sum"
difficulty: "困难"
category: "动态规划"
tags: ["树", "深度优先搜索", "数组", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/subtree-inversion-sum/"
generated: "2026-12-05"
---

# 3544. 子树反转和

> **难度**：困难　**主题**：树 · 深度优先搜索 · 数组 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/subtree-inversion-sum/)

## 一、题意与约束

给你一棵以节点 `0` 为根节点包含 `n` 个节点的无向树，节点编号从 0 到 `n - 1`。该树由长度为 `n - 1` 的二维整数数组 `edges` 表示，其中 `edges[i] = [u<sub>i</sub>, v<sub>i</sub>]` 表示节点 `u<sub>i</sub>` 和 `v<sub>i</sub>` 之间有一条边。

同时给你一个整数 `k` 和长度为 `n` 的整数数组 `nums`，其中 `nums[i]` 表示节点 `i` 的值。

你可以对部分节点执行 <strong>反转操作</strong>，该操作需满足以下条件：

- 

<strong>子树反转操作：</strong>

- 

当你反转一个节点时，以该节点为根的 子树 中所有节点的值都乘以 -1。

- 

<strong>反转之间的距离限制：</strong>

- 

你只能在一个节点与其他已反转节点“足够远”的情况下反转它。

- 

具体而言，如果你反转两个节点 `a` 和 `b`，并且其中一个是另一个的祖先（即 `LCA(a, b) = a` 或 `LCA(a, b) = b`），那么它们之间的距离（它们之间路径上的边数）必须至少为 `k`。

返回应用 <strong>反转操作</strong>后树上节点值的 <strong>最大</strong>可能 <strong>总和</strong>。

在一棵有根树中，某个节点 `v` 的子树是指所有路径到根节点包含 `v` 的节点集合。

<strong>示例 1：</strong>

<strong>输入:</strong> edges = [[0,1],[0,2],[1,3],[1,4],[2,5],[2,6]], nums = [4,-8,-6,3,7,-2,5], k = 2

<strong>输出:</strong> 27

<strong>解释:</strong>

![题面示意图](https://pic.leetcode.cn/1746839116-jjqxSJ-tree1-3.jpg)

- 对节点 0、3、4 和 6 执行反转操作。

- 最终的 `nums` 数组为 `[-4, 8, 6, 3, 7, 2, 5]`，总和为 27。

<strong>示例 2：</strong>

<strong>输入:</strong> edges = [[0,1],[1,2],[2,3],[3,4]], nums = [-1,3,-2,4,-5], k = 2

<strong>输出:</strong> 9

<strong>解释:</strong>

![题面示意图](https://pic.leetcode.cn/1746839116-ClbwfM-tree2-1.jpg)

- 对节点 4 执行反转操作。

- 最终的 `nums` 数组变为 `[-1, 3, -2, 4, 5]`，总和为 9。

<strong>示例 3：</strong>

<strong>输入:</strong> edges = [[0,1],[0,2]], nums = [0,-1,-2], k = 3

<strong>输出:</strong> 3

<strong>解释:</strong>

对节点 1 和 2 执行反转操作。

<strong>提示:</strong>

- `2 <= n <= 5 * 10⁴`

- `edges.length == n - 1`

- `edges[i] = [u<sub>i</sub>, v<sub>i</sub>]`

- `0 <= u<sub>i</sub>, v<sub>i</sub>< n`

- `nums.length == n`

- `-5 * 10⁴<= nums[i] <= 5 * 10⁴`

- `1 <= k <= 50`

- 输入保证 `edges` 表示的是一棵合法的树。

## 二、思考过程

先抓住题目的对象与目标：**子树反转和**。它被标记为「树、深度优先搜索、数组、动态规划」，难度为「困难」。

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
from array import array
class Solution:
    def subtreeInversionSum(self, edges: List[List[int]], nums: List[int], k: int) -> int:
        n=len(nums)
        g=[[] for _ in range(n)]
        for a,b in edges:
            g[a].append(b);g[b].append(a)
        par=[-1]*n;order=[0]
        for v in order:
            for w in g[v]:
                if w!=par[v]:
                    par[w]=v;order.append(w)
        W=k+1
        acc=array('q',[0])*(n*2*W)
        def idx(v,p,d):return (v*2+p)*W+d
        for v in reversed(order):
            nv=nums[v]
            nd=[0]*(2*W)
            for p in range(2):
                sg=nv if p==0 else -nv
                b=p*W
                for d in range(k):
                    nd[b+d]=sg+acc[idx(v,p,d+1)]
                no=sg+acc[idx(v,p,k)]
                se=-sg+acc[idx(v,1-p,1)]
                nd[b+k]=no if no>se else se
            b=v*2*W
            acc[b:b+2*W]=array('q',nd)
            if v:
                pv=par[v]
                pb=pv*2*W
                for t in range(2*W):
                    acc[pb+t]+=nd[t]
        return acc[idx(0,0,k)]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 8 处循环；首个循环在第 6 行：`g=[[] for _ in range(n)]` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 16 行 `def idx(v,p,d):return (v*2+p)*W+d`；第 35 行 `return acc[idx(0,0,k)]` |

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
    A["读题：子树反转和"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

