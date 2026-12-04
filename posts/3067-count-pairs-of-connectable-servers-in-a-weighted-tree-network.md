---
title: "3067. 在带权树网络中统计可连接服务器对数目"
problem_id: "3067"
slug: "count-pairs-of-connectable-servers-in-a-weighted-tree-network"
difficulty: "中等"
category: "树与递归"
tags: ["树", "深度优先搜索", "数组"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-pairs-of-connectable-servers-in-a-weighted-tree-network/"
generated: "2026-12-04"
---

# 3067. 在带权树网络中统计可连接服务器对数目

> **难度**：中等　**主题**：树 · 深度优先搜索 · 数组　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-pairs-of-connectable-servers-in-a-weighted-tree-network/)

## 一、题意与约束

给你一棵无根带权树，树中总共有 `n` 个节点，分别表示 `n` 个服务器，服务器从 `0` 到 `n - 1` 编号。同时给你一个数组 `edges` ，其中 `edges[i] = [a<sub>i</sub>, b<sub>i</sub>, weight<sub>i</sub>]` 表示节点 `a<sub>i</sub>` 和 `b<sub>i</sub>` 之间有一条双向边，边的权值为 `weight<sub>i</sub>` 。再给你一个整数 `signalSpeed` 。

如果两台服务器 `a` 和 `b` 是通过服务器 `c` <strong>可连接的</strong>，则：

- `a < b` ，`a != c` 且 `b != c` 。

- 从 `c` 到 `a` 的距离是可以被 `signalSpeed` 整除的。

- 从 `c` 到 `b` 的距离是可以被 `signalSpeed` 整除的。

- 从 `c` 到 `b` 的路径与从 `c` 到 `a` 的路径没有任何公共边。

请你返回一个长度为 `n` 的整数数组 `count` ，其中 `count[i]` 表示通过服务器 `i` <strong>可连接</strong> 的服务器对的 <strong>数目</strong> 。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/01/21/example22.png)

```
输入：edges = [[0,1,1],[1,2,5],[2,3,13],[3,4,9],[4,5,2]], signalSpeed = 1
输出：[0,4,6,6,4,0]
解释：由于 signalSpeed 等于 1 ，count[c] 等于所有从 c 开始且没有公共边的路径对数目。
在输入图中，count[c] 等于服务器 c 左边服务器数目乘以右边服务器数目。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/01/21/example11.png)

```
输入：edges = [[0,6,3],[6,5,3],[0,3,1],[3,2,7],[3,1,6],[3,4,2]], signalSpeed = 3
输出：[2,0,0,0,0,0,2]
解释：通过服务器 0 ，有 2 个可连接服务器对(4, 5) 和 (4, 6) 。
通过服务器 6 ，有 2 个可连接服务器对 (4, 5) 和 (0, 5) 。
所有服务器对都必须通过服务器 0 或 6 才可连接，所以其他服务器对应的可连接服务器对数目都为 0 。
```

<strong>提示：</strong>

- `2 <= n <= 1000`

- `edges.length == n - 1`

- `edges[i].length == 3`

- `0 <= a<sub>i</sub>, b<sub>i</sub>< n`

- `edges[i] = [a<sub>i</sub>, b<sub>i</sub>, weight<sub>i</sub>]`

- `1 <= weight<sub>i</sub><= 10⁶`

- `1 <= signalSpeed <= 10⁶`

- 输入保证 `edges` 构成一棵合法的树。

## 二、思考过程

先抓住题目的对象与目标：**在带权树网络中统计可连接服务器对数目**。它被标记为「树、深度优先搜索、数组」，难度为「中等」。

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
from collections import defaultdict
from typing import List


class Solution:
    def countPairsOfConnectableServers(self, edges: List[List[int]], signalSpeed: int) -> List[int]:
        n = max(max(a, b) for a, b, _ in edges) + 1 if edges else 1
        adj = defaultdict(list)
        for a, b, w in edges:
            adj[a].append((b, w))
            adj[b].append((a, w))
        res = [0] * n
        for c in range(n):
            cum = 0
            for nb, w0 in adj[c]:
                cnt = 0
                stack = [(nb, c, w0)]
                while stack:
                    u, p, dist = stack.pop()
                    if dist % signalSpeed == 0:
                        cnt += 1
                    for v, w in adj[u]:
                        if v != p:
                            stack.append((v, u, dist + w))
                res[c] += cum * cnt
                cum += cnt
        return res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 5 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 7 行：`n = max(max(a, b) for a, b, _ in edges) + 1 if edges else 1` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；哈希容器去重/索引；栈保存待处理状态 |
| 返回 | 第 27 行 `return res` |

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
    A["读题：在带权树网络中统计可连接服务器对数目"] --> B["抽象：树与递归"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **树与递归** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

