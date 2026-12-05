---
title: "990. 等式方程的可满足性"
problem_id: "990"
slug: "satisfiability-of-equality-equations"
difficulty: "中等"
category: "图论"
tags: ["并查集", "图", "数组", "字符串"]
language: "Python 3"
source: "https://leetcode.cn/problems/satisfiability-of-equality-equations/"
generated: "2026-12-05"
---

# 990. 等式方程的可满足性

> **难度**：中等　**主题**：并查集 · 图 · 数组 · 字符串　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/satisfiability-of-equality-equations/)

## 一、题意与约束

给定一个由表示变量之间关系的字符串方程组成的数组，每个字符串方程 `equations[i]` 的长度为 `4`，并采用两种不同的形式之一：`"a==b"` 或 `"a!=b"`。在这里，a 和 b 是小写字母（不一定不同），表示单字母变量名。

只有当可以将整数分配给变量名，以便满足所有给定的方程时才返回 `true`，否则返回 `false`。 

<strong>示例 1：</strong>

```
输入：["a==b","b!=a"]
输出：false
解释：如果我们指定，a = 1 且 b = 1，那么可以满足第一个方程，但无法满足第二个方程。没有办法分配变量同时满足这两个方程。
```

<strong>示例 2：</strong>

```
输入：["b==a","a==b"]
输出：true
解释：我们可以指定 a = 1 且 b = 1 以满足满足这两个方程。
```

<strong>示例 3：</strong>

```
输入：["a==b","b==c","a==c"]
输出：true
```

<strong>示例 4：</strong>

```
输入：["a==b","b!=c","c==a"]
输出：false
```

<strong>示例 5：</strong>

```
输入：["c==c","b==d","x!=z"]
输出：true
```

<strong>提示：</strong>

- `1 <= equations.length <= 500`

- `equations[i].length == 4`

- `equations[i][0]` 和 `equations[i][3]` 是小写字母

- `equations[i][1]` 要么是 `'='`，要么是 `'!'`

- `equations[i][2]` 是 `'='`

## 二、思考过程

先抓住题目的对象与目标：**等式方程的可满足性**。它被标记为「并查集、图、数组、字符串」，难度为「中等」。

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
    def equationsPossible(self, equations):
        parent = list(range(26))
        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        for e in equations:
            if e[1] == '=':
                a = find(ord(e[0]) - 97)
                b = find(ord(e[3]) - 97)
                if a != b:
                    parent[a] = b
        for e in equations:
            if e[1] == '!':
                if find(ord(e[0]) - 97) == find(ord(e[3]) - 97):
                    return False
        return True

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 5 行：`while parent[x] != x:` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 8 行 `return x`；第 18 行 `return False` |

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
    A["读题：等式方程的可满足性"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

