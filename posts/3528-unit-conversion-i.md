---
title: "3528. 单位转换 I"
problem_id: "3528"
slug: "unit-conversion-i"
difficulty: "中等"
category: "图论"
tags: ["深度优先搜索", "广度优先搜索", "图"]
language: "Python 3"
source: "https://leetcode.cn/problems/unit-conversion-i/"
generated: "2026-12-04"
---

# 3528. 单位转换 I

> **难度**：中等　**主题**：深度优先搜索 · 广度优先搜索 · 图　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/unit-conversion-i/)

## 一、题意与约束

有 `n` 种单位，编号从 `0` 到 `n - 1`。给你一个二维整数数组 `conversions`，长度为 `n - 1`，其中 `conversions[i] = [sourceUnit<sub>i</sub>, targetUnit<sub>i</sub>, conversionFactor<sub>i</sub>]` ，表示一个 `sourceUnit<sub>i</sub>` 类型的单位等于 `conversionFactor<sub>i</sub>` 个 `targetUnit<sub>i</sub>` 类型的单位。

请你返回一个长度为 `n` 的数组 `baseUnitConversion`，其中 `baseUnitConversion[i]` 表示 <strong>一个</strong> 0 类型单位等于多少个 i 类型单位。由于结果可能很大，请返回每个 `baseUnitConversion[i]` 对 `10⁹+ 7` 取模后的值。

<strong>示例 1：</strong>

<strong>输入：</strong> conversions = [[0,1,2],[1,2,3]]

<strong>输出：</strong> [1,2,6]

<strong>解释：</strong>

- 使用 `conversions[0]`：将一个 0 类型单位转换为 2 个 1 类型单位。

- 使用 `conversions[0]` 和 `conversions[1]` 将一个 0 类型单位转换为 6 个 2 类型单位。

![题面示意图](https://pic.leetcode.cn/1745660099-FZhVTM-example1.png)

<strong>示例 2：</strong>

<strong>输入：</strong> conversions = [[0,1,2],[0,2,3],[1,3,4],[1,4,5],[2,5,2],[4,6,3],[5,7,4]]

<strong>输出：</strong> [1,2,3,8,10,6,30,24]

<strong>解释：</strong>

- 使用 `conversions[0]` 将一个 0 类型单位转换为 2 个 1 类型单位。

- 使用 `conversions[1]` 将一个 0 类型单位转换为 3 个 2 类型单位。

- 使用 `conversions[0]` 和 `conversions[2]` 将一个 0 类型单位转换为 8 个 3 类型单位。

- 使用 `conversions[0]` 和 `conversions[3]` 将一个 0 类型单位转换为 10 个 4 类型单位。

- 使用 `conversions[1]` 和 `conversions[4]` 将一个 0 类型单位转换为 6 个 5 类型单位。

- 使用 `conversions[0]`、`conversions[3]` 和 `conversions[5]` 将一个 0 类型单位转换为 30 个 6 类型单位。

- 使用 `conversions[1]`、`conversions[4]` 和 `conversions[6]` 将一个 0 类型单位转换为 24 个 7 类型单位。

<strong>提示：</strong>

- `2 <= n <= 10⁵`

- `conversions.length == n - 1`

- `0 <= sourceUnit<sub>i</sub>, targetUnit<sub>i</sub>< n`

- `1 <= conversionFactor<sub>i</sub><= 10⁹`

- 保证单位 0 可以通过 <strong>唯一</strong>的转换路径（不需要反向转换）转换为任何其他单位。

## 二、思考过程

先抓住题目的对象与目标：**单位转换 I**。它被标记为「深度优先搜索、广度优先搜索、图」，难度为「中等」。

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
    def baseUnitConversions(self, conversions: List[List[int]]) -> List[int]:
        MOD = 10 ** 9 + 7
        n = max(max(c[0], c[1]) for c in conversions) + 1
        g = [[] for _ in range(n)]
        for u, v, f in conversions:
            g[u].append((v, f))
            g[v].append((u, pow(f, MOD - 2, MOD)))
        res = [0] * n
        res[0] = 1
        seen = [False] * n
        seen[0] = True
        st = [0]
        while st:
            u = st.pop()
            for v, f in g[u]:
                if not seen[v]:
                    seen[v] = True
                    res[v] = res[u] * f % MOD
                    st.append(v)
        return res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 4 行：`n = max(max(c[0], c[1]) for c in conversions) + 1` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 21 行 `return res` |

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
    A["读题：单位转换 I"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

