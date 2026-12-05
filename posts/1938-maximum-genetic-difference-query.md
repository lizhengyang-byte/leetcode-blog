---
title: "1938. 查询最大基因差"
problem_id: "1938"
slug: "maximum-genetic-difference-query"
difficulty: "困难"
category: "哈希表"
tags: ["位运算", "深度优先搜索", "字典树", "数组", "哈希表"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-genetic-difference-query/"
generated: "2026-12-05"
---

# 1938. 查询最大基因差

> **难度**：困难　**主题**：位运算 · 深度优先搜索 · 字典树 · 数组 · 哈希表　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-genetic-difference-query/)

## 一、题意与约束

给你一棵 `n` 个节点的有根树，节点编号从 `0` 到 `n - 1` 。每个节点的编号表示这个节点的 <strong>独一无二的基因值</strong> （也就是说节点 `x` 的基因值为 `x`）。两个基因值的 <strong>基因差</strong> 是两者的 <strong>异或和</strong> 。给你整数数组 `parents` ，其中 `parents[i]` 是节点 `i` 的父节点。如果节点 `x` 是树的 <strong>根</strong> ，那么 `parents[x] == -1` 。

给你查询数组 `queries` ，其中 `queries[i] = [node<sub>i</sub>, val<sub>i</sub>]` 。对于查询 `i` ，请你找到 `val<sub>i</sub>` 和 `p<sub>i</sub>` 的 <strong>最大基因差</strong> ，其中 `p<sub>i</sub>` 是节点 `node<sub>i</sub>` 到根之间的任意节点（包含 `node<sub>i</sub>` 和根节点）。更正式的，你想要最大化 `val<sub>i</sub>XOR p<sub>i</sub>`<sub></sub>。

请你返回数组<em></em>`ans` ，其中 `ans[i]` 是第 `i` 个查询的答案。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/06/29/c1.png)

```
输入：parents = [-1,0,1,1], queries = [[0,2],[3,2],[2,5]]
输出：[2,3,7]
解释：查询数组处理如下：
- [0,2]：最大基因差的对应节点为 0 ，基因差为 2 XOR 0 = 2 。
- [3,2]：最大基因差的对应节点为 1 ，基因差为 2 XOR 1 = 3 。
- [2,5]：最大基因差的对应节点为 2 ，基因差为 5 XOR 2 = 7 。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/06/29/c2.png)

```
输入：parents = [3,7,-1,2,0,7,0,2], queries = [[4,6],[1,15],[0,5]]
输出：[6,14,7]
解释：查询数组处理如下：
- [4,6]：最大基因差的对应节点为 0 ，基因差为 6 XOR 0 = 6 。
- [1,15]：最大基因差的对应节点为 1 ，基因差为 15 XOR 1 = 14 。
- [0,5]：最大基因差的对应节点为 2 ，基因差为 5 XOR 2 = 7 。
```

<strong>提示：</strong>

- `2 <= parents.length <= 10⁵`

- 对于每个 <strong>不是</strong> 根节点的 `i` ，有 `0 <= parents[i] <= parents.length - 1` 。

- `parents[root] == -1`

- `1 <= queries.length <= 3 * 10⁴`

- `0 <= node<sub>i</sub><= parents.length - 1`

- `0 <= val<sub>i</sub><= 2 * 10⁵`

## 二、思考过程

先抓住题目的对象与目标：**查询最大基因差**。它被标记为「位运算、深度优先搜索、字典树、数组」，难度为「困难」。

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
    def maxGeneticDifference(self, parents, queries):
        n=len(parents); root=-1
        g=[[] for _ in range(n)]
        for i,p in enumerate(parents):
            if p==-1: root=i
            else: g[p].append(i)
        qs=[[] for _ in range(n)]
        for idx,(node,val) in enumerate(queries): qs[node].append((val,idx))
        B=19
        child=[[0,0] for _ in range(n*(B+1)+5)]
        cnt=[0]*(n*(B+1)+5)
        sz=1
        ans=[0]*len(queries)
        def ins(v):
            nonlocal sz
            node=0
            for b in range(B,-1,-1):
                bit=(v>>b)&1
                if not child[node][bit]:
                    child[node][bit]=sz; sz+=1
                node=child[node][bit]; cnt[node]+=1
        def rem(v):
            node=0
            for b in range(B,-1,-1):
                bit=(v>>b)&1
                node=child[node][bit]; cnt[node]-=1
        def qry(v):
            node=0; res=0
            for b in range(B,-1,-1):
                bit=(v>>b)&1
                want=1-bit
                if child[node][want] and cnt[child[node][want]]>0:
                    res|=1<<b; node=child[node][want]
                else: node=child[node][bit]
            return res
        def dfs(u):
            ins(u)
            for v,i in qs[u]: ans[i]=qry(v)
            for w in g[u]: dfs(w)
            rem(u)
        dfs(root)
        return ans
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 10 处循环；首个循环在第 4 行：`g=[[] for _ in range(n)]` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 搜索函数展开状态空间 |
| 返回 | 第 36 行 `return res`；第 43 行 `return ans` |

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
    A["读题：查询最大基因差"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

