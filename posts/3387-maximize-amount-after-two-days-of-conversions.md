---
title: "3387. 两天自由外汇交易后的最大货币数"
problem_id: "3387"
slug: "maximize-amount-after-two-days-of-conversions"
difficulty: "中等"
category: "图论"
tags: ["深度优先搜索", "广度优先搜索", "图", "数组", "字符串"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximize-amount-after-two-days-of-conversions/"
generated: "2026-12-04"
---

# 3387. 两天自由外汇交易后的最大货币数

> **难度**：中等　**主题**：深度优先搜索 · 广度优先搜索 · 图 · 数组 · 字符串　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximize-amount-after-two-days-of-conversions/)

## 一、题意与约束

给你一个字符串 `initialCurrency`，表示初始货币类型，并且你一开始拥有 `1.0` 单位的 `initialCurrency`。

另给你四个数组，分别表示货币对（字符串）和汇率（实数）：

- `pairs1[i] = [startCurrency<sub>i</sub>, targetCurrency<sub>i</sub>]` 表示在 <strong>第 1 天</strong>，可以按照汇率 `rates1[i]` 将 `startCurrency<sub>i</sub>` 转换为 `targetCurrency<sub>i</sub>`。

- `pairs2[i] = [startCurrency<sub>i</sub>, targetCurrency<sub>i</sub>]` 表示在 <strong>第 2 天</strong>，可以按照汇率 `rates2[i]` 将 `startCurrency<sub>i</sub>` 转换为 `targetCurrency<sub>i</sub>`。

- 此外，每种 `targetCurrency` 都可以以汇率 `1 / rate` 转换回对应的 `startCurrency`。

你可以在 <strong>第 1 天</strong>使用 `rates1` 进行任意次数的兑换（包括 0 次），然后在 <strong>第 2 天</strong>使用 `rates2` 再进行任意次数的兑换（包括 0 次）。

返回在两天兑换后，最大可能拥有的 `initialCurrency` 的数量。

<strong>注意：</strong>汇率是有效的，并且第 1 天和第 2 天的汇率之间相互独立，不会产生矛盾。

<strong>示例 1：</strong>

<strong>输入：</strong> initialCurrency = "EUR", pairs1 = [["EUR","USD"],["USD","JPY"]], rates1 = [2.0,3.0], pairs2 = [["JPY","USD"],["USD","CHF"],["CHF","EUR"]], rates2 = [4.0,5.0,6.0]

<strong>输出：</strong> 720.00000

<strong>解释：</strong>

根据题目要求，需要最大化最终的 <strong>EUR</strong> 数量，从 1.0 <strong>EUR</strong> 开始：

- <strong>第 1 天：</strong>

- 将 <strong>EUR</strong> 换成 <strong>USD</strong>，得到 2.0 <strong>USD</strong>。

- 将 <strong>USD</strong> 换成 <strong>JPY</strong>，得到 6.0 <strong>JPY</strong>。

- <strong>第 2 天：</strong>

- 将 <strong>JPY</strong> 换成 <strong>USD</strong>，得到 24.0 <strong>USD</strong>。

- 将 <strong>USD</strong> 换成 <strong>CHF</strong>，得到 120.0 <strong>CHF</strong>。

- 最后将 <strong>CHF</strong> 换回 <strong>EUR</strong>，得到 720.0 <strong>EUR</strong>。

<strong>示例 2：</strong>

<strong>输入：</strong> initialCurrency = "NGN", pairs1 = [["NGN","EUR"]], rates1 = [9.0], pairs2 = [["NGN","EUR"]], rates2 = [6.0]

<strong>输出：</strong> 1.50000

<strong>解释：</strong>

在第 1 天将 <strong>NGN</strong> 换成 <strong>EUR</strong>，并在第 2 天用反向汇率将 <strong>EUR</strong> 换回 <strong>NGN</strong>，可以最大化最终的 <strong>NGN</strong> 数量。

<strong>示例 3：</strong>

<strong>输入：</strong> initialCurrency = "USD", pairs1 = [["USD","EUR"]], rates1 = [1.0], pairs2 = [["EUR","JPY"]], rates2 = [10.0]

<strong>输出：</strong> 1.00000

<strong>解释：</strong>

在这个例子中，不需要在任何一天进行任何兑换。

<strong>提示：</strong>

- `1 <= initialCurrency.length <= 3`

- `initialCurrency` 仅由大写英文字母组成。

- `1 <= n == pairs1.length <= 10`

- `1 <= m == pairs2.length <= 10`

- `pairs1[i] == [startCurrency<sub>i</sub>, targetCurrency<sub>i</sub>]`

- `pairs2[i] == [startCurrency<sub>i</sub>, targetCurrency<sub>i</sub>]`

- `1 <= startCurrency<sub>i</sub>.length, targetCurrency<sub>i</sub>.length <= 3`

- `startCurrency<sub>i</sub>` 和 `targetCurrency<sub>i</sub>` 仅由大写英文字母组成。

- `rates1.length == n`

- `rates2.length == m`

- `1.0 <= rates1[i], rates2[i] <= 10.0`

- 输入保证两个转换图在各自的天数中没有矛盾或循环。

- 输入保证输出 <strong>最大</strong> 为 `5 * 10¹⁰`。

## 二、思考过程

先抓住题目的对象与目标：**两天自由外汇交易后的最大货币数**。它被标记为「深度优先搜索、广度优先搜索、图、数组」，难度为「中等」。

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
    def maxAmount(self, initialCurrency: str, pairs1: List[List[str]], rates1: List[float], pairs2: List[List[str]], rates2: List[float]) -> float:
        def build(pairs, rates):
            g = {}
            for (a, b), r in zip(pairs, rates):
                g.setdefault(a, []).append((b, r))
                g.setdefault(b, []).append((a, 1.0 / r))
            return g
        g1 = build(pairs1, rates1)
        g2 = build(pairs2, rates2)
        amt1 = {initialCurrency: 1.0}
        def dfs1(v, val, seen):
            for u, r in g1.get(v, []):
                if u in seen:
                    continue
                nv = val * r
                if nv > amt1.get(u, 0.0):
                    amt1[u] = nv
                seen.add(u)
                dfs1(u, nv, seen)
                seen.remove(u)
        dfs1(initialCurrency, 1.0, {initialCurrency})
        best = amt1.get(initialCurrency, 1.0)
        def dfs2(v, val, seen, days):
            nonlocal best
            if v == initialCurrency and days > 0:
                best = max(best, val)
            for u, r in g2.get(v, []):
                if u in seen:
                    continue
                seen.add(u)
                dfs2(u, val * r, seen, days + 1)
                seen.remove(u)
        for c, a in amt1.items():
            dfs2(c, a, {c}, 0)
        return best

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 5 行：`for (a, b), r in zip(pairs, rates):` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 8 行 `return g`；第 36 行 `return best` |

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
    A["读题：两天自由外汇交易后的最大货币数"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

