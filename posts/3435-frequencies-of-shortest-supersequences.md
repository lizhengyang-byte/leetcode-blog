---
title: "3435. 最短公共超序列的字母出现频率"
problem_id: "3435"
slug: "frequencies-of-shortest-supersequences"
difficulty: "困难"
category: "图论"
tags: ["位运算", "图", "拓扑排序", "数组", "字符串", "枚举"]
language: "Python 3"
source: "https://leetcode.cn/problems/frequencies-of-shortest-supersequences/"
generated: "2026-12-05"
---

# 3435. 最短公共超序列的字母出现频率

> **难度**：困难　**主题**：位运算 · 图 · 拓扑排序 · 数组 · 字符串 · 枚举　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/frequencies-of-shortest-supersequences/)

## 一、题意与约束

给你一个字符串数组 `words` 。请你找到 `words` 所有 <strong>最短公共超序列</strong> ，且确保它们互相之间无法通过排列得到。

<strong>最短公共超序列</strong> 指的是一个字符串，`words` 中所有字符串都是它的子序列，且它的长度 <strong>最短</strong> 。

请你返回一个二维整数数组 `freqs` ，表示所有的最短公共超序列，其中 `freqs[i]` 是一个长度为 26 的数组，它依次表示一个最短公共超序列的所有小写英文字母的出现频率。你可以以任意顺序返回这个频率数组。

<strong>排列</strong> 指的是一个字符串中所有字母重新安排顺序以后得到的字符串。

一个 <strong>子序列</strong> 是从一个字符串中删除一些（也可以不删除）字符后，剩余字符不改变顺序连接得到的 <strong>非空</strong> 字符串。

<strong>示例 1：</strong>

<strong>输入：</strong>words = ["ab","ba"]

<strong>输出：</strong>[[1,2,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],[2,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]]

<strong>解释：</strong>

两个最短公共超序列分别是 `"aba"` 和 `"bab"` 。输出分别是两者的字母出现频率。

<strong>示例 2：</strong>

<strong>输入：</strong>words = ["aa","ac"]

<strong>输出：</strong>[[2,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]]

<strong>解释：</strong>

两个最短公共超序列分别是 `"aac"` 和 `"aca"` 。由于它们互为排列，所以只保留 `"aac"` 。

<strong>示例 3：</strong>

<strong>输入：</strong>words = ["aa","bb","cc"]

<strong>输出：</strong>[[2,2,2,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]]

<strong>解释：</strong>

`"aabbcc"` 和它所有的排列都是最短公共超序列。

<strong>提示：</strong>

- `1 <= words.length <= 256`

- `words[i].length == 2`

- `words` 中所有字符串由不超过 16 个互不相同的小写英文字母组成。

- `words` 中的字符串互不相同。

## 二、思考过程

先抓住题目的对象与目标：**最短公共超序列的字母出现频率**。它被标记为「位运算、图、拓扑排序、数组」，难度为「困难」。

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
from typing import List
from itertools import combinations

class Solution:
    def supersequences(self, words: List[str]) -> List[List[int]]:
        s = set(words)
        letters = set()
        for w in words:
            letters.update(w)
        base = [0] * 26
        for ch in letters:
            base[ord(ch) - 97] = 2
        L = list(letters)
        n = len(L)
        idx = {ch: i for i, ch in enumerate(L)}
        adj = [0] * n
        for w in s:
            adj[idx[w[0]]] |= 1 << idx[w[1]]
        for cnt in range(n, -1, -1):
            ans = []
            for comb in combinations(range(n), cnt):
                sel = 0
                for i in comb:
                    sel |= 1 << i
                indeg = [0] * n
                for i in range(n):
                    if not (sel >> i & 1):
                        continue
                    e = adj[i]
                    while e:
                        b = e & -e
                        j = b.bit_length() - 1
                        if sel >> j & 1:
                            indeg[j] += 1
                        e ^= b
                q = [i for i in range(n) if (sel >> i & 1) and indeg[i] == 0]
                seen = 0
                while q:
                    i = q.pop()
                    seen += 1
                    e = adj[i]
                    while e:
                        b = e & -e
                        j = b.bit_length() - 1
                        if sel >> j & 1:
                            indeg[j] -= 1
                            if indeg[j] == 0:
                                q.append(j)
                        e ^= b
                total = cnt
                if seen == total:
                    arr = base[:]
                    for i in comb:
                        arr[ord(L[i]) - 97] -= 1
                    ans.append(arr)
            if ans:
                return ans
        return []

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 13 处循环；首个循环在第 8 行：`for w in words:` |
| 分支 | 7 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 57 行 `return ans`；第 58 行 `return []` |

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
    A["读题：最短公共超序列的字母出现频率"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

