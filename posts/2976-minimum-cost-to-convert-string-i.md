---
title: "2976. 转换字符串的最小成本 I"
problem_id: "2976"
slug: "minimum-cost-to-convert-string-i"
difficulty: "中等"
category: "图论"
tags: ["图", "数组", "字符串", "最短路"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-cost-to-convert-string-i/"
generated: "2026-12-05"
---

# 2976. 转换字符串的最小成本 I

> **难度**：中等　**主题**：图 · 数组 · 字符串 · 最短路　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-cost-to-convert-string-i/)

## 一、题意与约束

给你两个下标从 <strong>0</strong> 开始的字符串 `source` 和 `target` ，它们的长度均为 `n` 并且由 <strong>小写</strong>英文字母组成。

另给你两个下标从 <strong>0</strong> 开始的字符数组 `original` 和 `changed` ，以及一个整数数组 `cost` ，其中 `cost[i]` 代表将字符 `original[i]` 更改为字符 `changed[i]` 的成本。

你从字符串 `source` 开始。在一次操作中，<strong>如果</strong>存在 <strong>任意</strong> 下标 `j` 满足 `cost[j] == z` 、`original[j] == x` 以及 `changed[j] == y` 。你就可以选择字符串中的一个字符 `x` 并以 `z` 的成本将其更改为字符 `y` 。

返回将字符串 `source` 转换为字符串 `target` 所需的<strong>最小</strong>成本。如果不可能完成转换，则返回 `-1` 。

<strong>注意</strong>，可能存在下标 `i` 、`j` 使得 `original[j] == original[i]` 且 `changed[j] == changed[i]` 。

<strong>示例 1：</strong>

```
输入：source = "abcd", target = "acbe", original = ["a","b","c","c","e","d"], changed = ["b","c","b","e","b","e"], cost = [2,5,5,1,2,20]
输出：28
解释：将字符串 "abcd" 转换为字符串 "acbe" ：
- 更改下标 1 处的值 'b' 为 'c' ，成本为 5 。
- 更改下标 2 处的值 'c' 为 'e' ，成本为 1 。
- 更改下标 2 处的值 'e' 为 'b' ，成本为 2 。
- 更改下标 3 处的值 'd' 为 'e' ，成本为 20 。
产生的总成本是 5 + 1 + 2 + 20 = 28 。
可以证明这是可能的最小成本。
```

<strong>示例 2：</strong>

```
输入：source = "aaaa", target = "bbbb", original = ["a","c"], changed = ["c","b"], cost = [1,2]
输出：12
解释：要将字符 'a' 更改为 'b'：
- 将字符 'a' 更改为 'c'，成本为 1 
- 将字符 'c' 更改为 'b'，成本为 2 
产生的总成本是 1 + 2 = 3。
将所有 'a' 更改为 'b'，产生的总成本是 3 * 4 = 12 。
```

<strong>示例 3：</strong>

```
输入：source = "abcd", target = "abce", original = ["a"], changed = ["e"], cost = [10000]
输出：-1
解释：无法将 source 字符串转换为 target 字符串，因为下标 3 处的值无法从 'd' 更改为 'e' 。
```

<strong>提示：</strong>

- `1 <= source.length == target.length <= 10⁵`

- `source`、`target` 均由小写英文字母组成

- `1 <= cost.length== original.length == changed.length <= 2000`

- `original[i]`、`changed[i]` 是小写英文字母

- `1 <= cost[i] <= 10⁶`

- `original[i] != changed[i]`

## 二、思考过程

先抓住题目的对象与目标：**转换字符串的最小成本 I**。它被标记为「图、数组、字符串、最短路」，难度为「中等」。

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
    def minimumCost(self, source, target, original, changed, cost):
        INF=10**18
        d=[[INF]*26 for _ in range(26)]
        for i in range(26): d[i][i]=0
        for a,b,c in zip(original,changed,cost):
            u=ord(a)-97; v=ord(b)-97
            d[u][v]=min(d[u][v],c)
        for k in range(26):
            for i in range(26):
                for j in range(26):
                    if d[i][k]+d[k][j]<d[i][j]: d[i][j]=d[i][k]+d[k][j]
        tot=0
        for a,b in zip(source,target):
            v=d[ord(a)-97][ord(b)-97]
            if v>=INF: return -1
            tot+=v
        return tot
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 7 处循环；首个循环在第 4 行：`d=[[INF]*26 for _ in range(26)]` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 16 行 `if v>=INF: return -1`；第 18 行 `return tot` |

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
    A["读题：转换字符串的最小成本 I"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

