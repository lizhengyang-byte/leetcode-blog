---
title: "3425. 最长特殊路径"
problem_id: "3425"
slug: "longest-special-path"
difficulty: "困难"
category: "哈希表"
tags: ["树", "深度优先搜索", "数组", "哈希表", "前缀和"]
language: "Python 3"
source: "https://leetcode.cn/problems/longest-special-path/"
generated: "2026-12-05"
---

# 3425. 最长特殊路径

> **难度**：困难　**主题**：树 · 深度优先搜索 · 数组 · 哈希表 · 前缀和　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/longest-special-path/)

## 一、题意与约束

给你一棵根节点为节点 `0` 的无向树，树中有 `n` 个节点，编号为 `0` 到 `n - 1` ，这棵树通过一个长度为 `n - 1` 的二维数组 `edges` 表示，其中 `edges[i] = [u<sub>i</sub>, v<sub>i</sub>, length<sub>i</sub>]` 表示节点 `u<sub>i</sub>` 和 `v<sub>i</sub>` 之间有一条长度为 `length<sub>i</sub>` 的边。同时给你一个整数数组 `nums` ，其中 `nums[i]` 表示节点 `i` 的值。

<strong>特殊路径</strong> 指的是树中一条从祖先节点 <strong>往下</strong> 到后代节点且经过节点的值 <strong>互不相同</strong> 的路径。

<strong>注意</strong> ，一条路径可以开始和结束于同一节点。

请你返回一个长度为 2 的数组 `result` ，其中 `result[0]` 是 <strong>最长</strong> 特殊路径的 <strong>长度</strong> ，`result[1]` 是所有 <strong>最长</strong>特殊路径中的 <strong>最少</strong> 节点数目。

<strong>示例 1：</strong>

<strong>输入：</strong>edges = [[0,1,2],[1,2,3],[1,3,5],[1,4,4],[2,5,6]], nums = [2,1,2,1,3,1]

<strong>输出：</strong>[6,2]

<strong>解释：</strong>

#### 下图中，`nums`所代表节点的值用对应颜色表示。

![题面示意图](https://assets.leetcode.com/uploads/2024/11/02/tree3.jpeg)

最长特殊路径为 `2 -> 5` 和 `0 -> 1 -> 4` ，两条路径的长度都为 6 。所有特殊路径里，节点数最少的路径含有 2 个节点。

<strong>示例 2：</strong>

<strong>输入：</strong>edges = [[1,0,8]], nums = [2,2]

<strong>输出：</strong>[0,1]

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/11/02/tree4.jpeg)

最长特殊路径为 `0` 和 `1` ，两条路径的长度都为 0 。所有特殊路径里，节点数最少的路径含有 1 个节点。

<strong>提示：</strong>

- `2 <= n <= 5 * 10⁴`

- `edges.length == n - 1`

- `edges[i].length == 3`

- `0 <= u<sub>i</sub>, v<sub>i</sub>< n`

- `1 <= length<sub>i</sub><= 10³`

- `nums.length == n`

- `0 <= nums[i] <= 5 * 10⁴`

- 输入保证 `edges` 表示一棵合法的树。

## 二、思考过程

先抓住题目的对象与目标：**最长特殊路径**。它被标记为「树、深度优先搜索、数组、哈希表」，难度为「困难」。

第一层思考：需要频繁回答“这个值出现过吗/出现几次/上次在哪里”。哈希表把查询从线性比较降为期望常数时间，用空间换时间。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **哈希表**。形式化建模如下：

把值域 $U$ 映射到桶数组 $B[0..m-1]$：
$$h:U\to\lbrace 0,\ldots,m-1\rbrace.$$
理想均匀假设下，单次查找的期望代价为 $O(1+\alpha)$，其中 $\alpha=n/m$ 为装载因子。若用链地址法，桶内比较次数服从参数很小的分布。

![哈希表结构示意图](../assets/diagrams/hash.svg)

*图：桶与链地址法：键经哈希进入桶，冲突串成链。*

## 四、算法设计

1. 选择键与值
2. 边扫描边插入/查询
3. 命中时更新答案
4. 处理重复键

## 五、代码实现

```python3
class Solution:
    def longestSpecialPath(self, edges: list[list[int]], nums: list[int]) -> list[int]:
        n=len(nums)
        g=[[] for _ in range(n)]
        for a,b,w in edges:
            g[a].append((b,w));g[b].append((a,w))
        dist=[0]*n;parent=[-1]*n;order=[0];parent[0]=-2
        for u in order:
            for v,w in g[u]:
                if parent[v]==-1:
                    parent[v]=u;dist[v]=dist[u]+w;order.append(v)
        last={};path=[]
        bestlen=-1;bestnodes=10**9
        stack=[(0,0,0,0)]  # u,start,state,oldlast
        while stack:
            u,s,st,old=stack.pop()
            val=nums[u]
            if st==0:
                d=len(path)
                old=last.get(val,-1)
                ns=s if s>old+1 else old+1
                path.append(u);last[val]=d
                L=dist[u]-dist[path[ns]];nodes=d-ns+1
                if L>bestlen or (L==bestlen and nodes<bestnodes):
                    bestlen=L;bestnodes=nodes
                stack.append((u,ns,1,old))
                for v,w in g[u]:
                    if v!=parent[u]:
                        stack.append((v,ns,0,0))
            else:
                path.pop()
                if old==-1: last.pop(val,None)
                else: last[val]=old
        return [bestlen,bestnodes]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 4 行：`g=[[] for _ in range(n)]` |
| 分支 | 8 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；哈希容器去重/索引；栈保存待处理状态 |
| 返回 | 第 34 行 `return [bestlen,bestnodes]` |

代码的骨架是“维护 哈希表 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

每个键经同一哈希函数落入唯一桶；插入与查询访问同一桶，故能找回全部同键记录。

## 八、复杂度分析

- **时间**：期望 O(n)，最坏 O(n²)（哈希退化时）
- **空间**：O(n)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 键是否存在与键值为 0 的区分
- 重复元素计数
- 哈希冲突与最坏复杂度

## 十、算法地图

```mermaid
flowchart LR
    A["读题：最长特殊路径"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

