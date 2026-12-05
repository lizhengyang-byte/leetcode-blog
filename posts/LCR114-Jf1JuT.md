---
title: "LCR 114. 火星词典"
problem_id: "LCR 114"
slug: "Jf1JuT"
difficulty: "困难"
category: "图论"
tags: ["深度优先搜索", "广度优先搜索", "图", "拓扑排序", "数组", "字符串"]
language: "Python 3"
source: "https://leetcode.cn/problems/Jf1JuT/"
generated: "2026-12-05"
---

# LCR 114. 火星词典

> **难度**：困难　**主题**：深度优先搜索 · 广度优先搜索 · 图 · 拓扑排序 · 数组 · 字符串　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/Jf1JuT/)

## 一、题意与约束

现有一种使用英语字母的外星文语言，这门语言的字母顺序与英语顺序不同。

给定一个字符串列表 `words` ，作为这门语言的词典，`words` 中的字符串已经 <strong>按这门新语言的字母顺序进行了排序</strong> 。

请你根据该词典还原出此语言中已知的字母顺序，并 <strong>按字母递增顺序</strong> 排列。若不存在合法字母顺序，返回 `""` 。若存在多种可能的合法字母顺序，返回其中 <strong>任意一种</strong> 顺序即可。

字符串 `s` <strong>字典顺序小于</strong> 字符串 `t` 有两种情况：

- 在第一个不同字母处，如果 `s` 中的字母在这门外星语言的字母顺序中位于 `t` 中字母之前，那么 `s` 的字典顺序小于 `t` 。

- 如果前面 `min(s.length, t.length)` 字母都相同，那么 `s.length < t.length` 时，`s` 的字典顺序也小于 `t` 。

<strong>示例 1：</strong>

```
输入：words = ["wrt","wrf","er","ett","rftt"]
输出："wertf"
```

<strong>示例 2：</strong>

```
输入：words = ["z","x"]
输出："zx"
```

<strong>示例 3：</strong>

```
输入：words = ["z","x","z"]
输出：""
解释：不存在合法字母顺序，因此返回 ""。
```

<strong>提示：</strong>

- `1 <= words.length <= 100`

- `1 <= words[i].length <= 100`

- `words[i]` 仅由小写英文字母组成

注意：本题与主站 269 题相同： [https://leetcode.cn/problems/alien-dictionary/](https://leetcode.cn/problems/alien-dictionary/)

## 二、思考过程

先抓住题目的对象与目标：**火星词典**。它被标记为「深度优先搜索、广度优先搜索、图、拓扑排序」，难度为「困难」。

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
import heapq
class Solution:
    def alienOrder(self, words: List[str]) -> str:
        chars=set()
        for w in words:chars.update(w)
        g={c:set() for c in chars};ind={c:0 for c in chars}
        for a,b in zip(words,words[1:]):
            L=min(len(a),len(b));i=0
            while i<L and a[i]==b[i]:i+=1
            if i==L:
                if len(a)>len(b):return ''
                continue
            u,v=a[i],b[i]
            if v not in g[u]:
                g[u].add(v);ind[v]+=1
        h=[c for c in chars if ind[c]==0];heapq.heapify(h);out=[]
        while h:
            u=heapq.heappop(h);out.append(u)
            for v in g[u]:
                ind[v]-=1
                if ind[v]==0:heapq.heappush(h,v)
        return ''.join(out) if len(out)==len(chars) else ''

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 7 处循环；首个循环在第 6 行：`for w in words:chars.update(w)` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引；堆维护候选顺序 |
| 返回 | 第 12 行 `if len(a)>len(b):return ''`；第 23 行 `return ''.join(out) if len(out)==len(chars) else ''` |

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
    A["读题：火星词典"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

