---
title: "2157. 字符串分组"
problem_id: "2157"
slug: "groups-of-strings"
difficulty: "困难"
category: "图论"
tags: ["位运算", "并查集", "数组", "哈希表", "字符串"]
language: "Python 3"
source: "https://leetcode.cn/problems/groups-of-strings/"
generated: "2026-12-04"
---

# 2157. 字符串分组

> **难度**：困难　**主题**：位运算 · 并查集 · 数组 · 哈希表 · 字符串　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/groups-of-strings/)

## 一、题意与约束

给你一个下标从 <strong>0</strong>开始的字符串数组 `words` 。每个字符串都只包含 <strong>小写英文字母</strong> 。`words` 中任意一个子串中，每个字母都至多只出现一次。

如果通过以下操作之一，我们可以从 `s1` 的字母集合得到 `s2` 的字母集合，那么我们称这两个字符串为 <strong>关联的</strong> ：

- 往 `s1` 的字母集合中添加一个字母。

- 从 `s1` 的字母集合中删去一个字母。

- 将 `s1` 中的一个字母替换成另外任意一个字母（也可以替换为这个字母本身）。

数组 `words` 可以分为一个或者多个无交集的 <strong>组</strong> 。如果一个字符串与另一个字符串关联，那么它们应当属于同一个组。

注意，你需要确保分好组后，一个组内的任一字符串与其他组的字符串都不关联。可以证明在这个条件下，分组方案是唯一的。

请你返回一个长度为 `2` 的数组 `ans` ：

- `ans[0]` 是 `words` 分组后的 <strong>总组数</strong> 。

- `ans[1]` 是字符串数目最多的组所包含的字符串数目。

<strong>示例 1：</strong>

```
输入：words = ["a","b","ab","cde"]
输出：[2,3]
解释：
- words[0] 可以得到 words[1] （将 'a' 替换为 'b'）和 words[2] （添加 'b'）。所以 words[0] 与 words[1] 和 words[2] 关联。
- words[1] 可以得到 words[0] （将 'b' 替换为 'a'）和 words[2] （添加 'a'）。所以 words[1] 与 words[0] 和 words[2] 关联。
- words[2] 可以得到 words[0] （删去 'b'）和 words[1] （删去 'a'）。所以 words[2] 与 words[0] 和 words[1] 关联。
- words[3] 与 words 中其他字符串都不关联。
所以，words 可以分成 2 个组 ["a","b","ab"] 和 ["cde"] 。最大的组大小为 3 。
```

<strong>示例 2：</strong>

```
输入：words = ["a","ab","abc"]
输出：[1,3]
解释：
- words[0] 与 words[1] 关联。
- words[1] 与 words[0] 和 words[2] 关联。
- words[2] 与 words[1] 关联。
由于所有字符串与其他字符串都关联，所以它们全部在同一个组内。
所以最大的组大小为 3 。
```

<strong>提示：</strong>

- `1 <= words.length <= 2 * 10⁴`

- `1 <= words[i].length <= 26`

- `words[i]` 只包含小写英文字母。

- `words[i]` 中每个字母最多只出现一次。

## 二、思考过程

先抓住题目的对象与目标：**字符串分组**。它被标记为「位运算、并查集、数组、哈希表」，难度为「困难」。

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

class Solution:
    def groupStrings(self, words: List[str]) -> List[int]:
        cnt = {}
        for w in words:
            m = 0
            for ch in w:
                m |= 1 << (ord(ch) - 97)
            cnt[m] = cnt.get(m, 0) + 1
        masks = list(cnt)
        idx = {m: i for i, m in enumerate(masks)}
        n = len(masks)
        par = list(range(n))
        sz = [cnt[m] for m in masks]

        def find(x):
            while par[x] != x:
                par[x] = par[par[x]]
                x = par[x]
            return x

        def union(a, b):
            a, b = find(a), find(b)
            if a == b:
                return
            if sz[a] < sz[b]:
                a, b = b, a
            par[b] = a
            sz[a] += sz[b]

        for m in masks:
            root = idx[m]
            low = m & -m
            bits = m
            # add / remove one letter
            for b in range(26):
                x = m ^ (1 << b)
                j = idx.get(x)
                if j is not None:
                    union(root, j)
            # replace one letter
            bs = []
            while bits:
                b = bits & -bits
                bs.append(b)
                bits ^= b
            full = (1 << 26) - 1
            unset = full ^ m
            ub = []
            while unset:
                b = unset & -unset
                ub.append(b)
                unset ^= b
            for a in bs:
                base = m ^ a
                for b in ub:
                    j = idx.get(base | b)
                    if j is not None:
                        union(root, j)
        groups = 0
        best = 0
        for i in range(n):
            if find(i) == i:
                groups += 1
                if sz[i] > best:
                    best = sz[i]
        return [groups, best]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 12 处循环；首个循环在第 6 行：`for w in words:` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 21 行 `return x`；第 26 行 `return` |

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
    A["读题：字符串分组"] --> B["抽象：图论"]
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
