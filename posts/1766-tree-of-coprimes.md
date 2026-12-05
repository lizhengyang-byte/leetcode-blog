---
title: "1766. 互质树"
problem_id: "1766"
slug: "tree-of-coprimes"
difficulty: "困难"
category: "树与递归"
tags: ["树", "深度优先搜索", "数组", "数学", "数论"]
language: "Python 3"
source: "https://leetcode.cn/problems/tree-of-coprimes/"
generated: "2026-12-05"
---

# 1766. 互质树

> **难度**：困难　**主题**：树 · 深度优先搜索 · 数组 · 数学 · 数论　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/tree-of-coprimes/)

## 一、题意与约束

给你一个 `n` 个节点的树（也就是一个无环连通无向图），节点编号从 `0` 到 `n - 1` ，且恰好有 `n - 1` 条边，每个节点有一个值。树的 <strong>根节点</strong> 为 0 号点。

给你一个整数数组 `nums` 和一个二维数组 `edges` 来表示这棵树。`nums[i]` 表示第 `i` 个点的值，`edges[j] = [u<sub>j</sub>, v<sub>j</sub>]` 表示节点 `u<sub>j</sub>` 和节点 `v<sub>j</sub>` 在树中有一条边。

当 `gcd(x, y) == 1` ，我们称两个数 `x` 和 `y` 是 <strong>互质的</strong> ，其中 `gcd(x, y)` 是 `x` 和 `y` 的 <strong>最大公约数</strong> 。

从节点 `i` 到 <strong>根</strong> 最短路径上的点都是节点 `i` 的祖先节点。一个节点 <strong>不是</strong> 它自己的祖先节点。

请你返回一个大小为 `n` 的数组 `ans` ，其中<em></em>`ans[i]`是离节点 `i` 最近的祖先节点且满足<em></em>`nums[i]` 和<em></em>`nums[ans[i]]` 是 <strong>互质的</strong> ，如果不存在这样的祖先节点，`ans[i]` 为 `-1` 。

<strong>示例 1：</strong>

<strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2021/02/20/untitled-diagram.png)

</strong>

```
输入：nums = [2,3,3,2], edges = [[0,1],[1,2],[1,3]]
输出：[-1,0,0,1]
解释：上图中，每个节点的值在括号中表示。
- 节点 0 没有互质祖先。
- 节点 1 只有一个祖先节点 0 。它们的值是互质的（gcd(2,3) == 1）。
- 节点 2 有两个祖先节点，分别是节点 1 和节点 0 。节点 1 的值与它的值不是互质的（gcd(3,3) == 3）但节点 0 的值是互质的(gcd(2,3) == 1)，所以节点 0 是最近的符合要求的祖先节点。
- 节点 3 有两个祖先节点，分别是节点 1 和节点 0 。它与节点 1 互质（gcd(3,2) == 1），所以节点 1 是离它最近的符合要求的祖先节点。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2021/02/20/untitled-diagram1.png)

```
输入：nums = [5,6,10,2,3,6,15], edges = [[0,1],[0,2],[1,3],[1,4],[2,5],[2,6]]
输出：[-1,0,-1,0,0,0,-1]
```

<strong>提示：</strong>

- `nums.length == n`

- `1 <= nums[i] <= 50`

- `1 <= n <= 10⁵`

- `edges.length == n - 1`

- `edges[j].length == 2`

- `0 <= u<sub>j</sub>, v<sub>j</sub>< n`

- `u<sub>j</sub>!= v<sub>j</sub>`

## 二、思考过程

先抓住题目的对象与目标：**互质树**。它被标记为「树、深度优先搜索、数组、数学」，难度为「困难」。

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
class Solution:
    def getCoprimes(self, nums, edges):
        import math
        n = len(nums)
        g = [[] for _ in range(n)]
        for u, v in edges:
            g[u].append(v)
            g[v].append(u)
        last = [(-1, -1)] * 51
        res = [-1] * n
        def dfs(u, p):
            val = nums[u]
            best = (-1, -1)
            for v in range(1, 51):
                if last[v][1] > best[1] and math.gcd(v, val) == 1:
                    best = last[v]
            res[u] = best[0]
            saved = last[val]
            last[val] = (u, len_stack[0])
            len_stack[0] += 1
            for w in g[u]:
                if w != p:
                    dfs(w, u)
            len_stack[0] -= 1
            last[val] = saved
        len_stack = [0]
        dfs(0, -1)
        return res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 5 行：`g = [[] for _ in range(n)]` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 搜索函数展开状态空间 |
| 返回 | 第 28 行 `return res` |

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
    A["读题：互质树"] --> B["抽象：树与递归"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **树与递归** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

