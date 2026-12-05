---
title: "2977. 转换字符串的最小成本 II"
problem_id: "2977"
slug: "minimum-cost-to-convert-string-ii"
difficulty: "困难"
category: "动态规划"
tags: ["图", "字典树", "数组", "字符串", "动态规划", "最短路"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-cost-to-convert-string-ii/"
generated: "2026-12-05"
---

# 2977. 转换字符串的最小成本 II

> **难度**：困难　**主题**：图 · 字典树 · 数组 · 字符串 · 动态规划 · 最短路　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-cost-to-convert-string-ii/)

## 一、题意与约束

给你两个下标从 <strong>0</strong> 开始的字符串 `source` 和 `target` ，它们的长度均为 `n` 并且由 <strong>小写</strong>英文字母组成。

另给你两个下标从 <strong>0</strong> 开始的字符串数组 `original` 和 `changed` ，以及一个整数数组 `cost` ，其中 `cost[i]` 代表将字符串 `original[i]` 更改为字符串 `changed[i]` 的成本。

你从字符串 `source` 开始。在一次操作中，<strong>如果</strong>存在 <strong>任意</strong> 下标 `j` 满足 `cost[j] == z` 、`original[j] == x` 以及 `changed[j] == y` ，你就可以选择字符串中的 <strong>子串</strong> `x` 并以 `z` 的成本将其更改为 `y` 。 你可以执行 <strong>任意数量</strong>的操作，但是任两次操作必须满足<strong>以下两个</strong>条件 <strong>之一</strong> ：

- 在两次操作中选择的子串分别是 `source[a..b]` 和 `source[c..d]` ，满足 `b < c` <strong>或</strong> `d < a` 。换句话说，两次操作中选择的下标<strong>不相交</strong>。

- 在两次操作中选择的子串分别是 `source[a..b]` 和 `source[c..d]` ，满足 `a == c` <strong>且</strong> `b == d` 。换句话说，两次操作中选择的下标<strong>相同</strong>。

返回将字符串 `source` 转换为字符串 `target` 所需的<strong>最小</strong>成本。如果不可能完成转换，则返回 `-1` 。

<strong>注意</strong>，可能存在下标 `i` 、`j` 使得 `original[j] == original[i]` 且 `changed[j] == changed[i]` 。

<strong>示例 1：</strong>

```
输入：source = "abcd", target = "acbe", original = ["a","b","c","c","e","d"], changed = ["b","c","b","e","b","e"], cost = [2,5,5,1,2,20]
输出：28
解释：将 "abcd" 转换为 "acbe"，执行以下操作：
- 将子串 source[1..1] 从 "b" 改为 "c" ，成本为 5 。
- 将子串 source[2..2] 从 "c" 改为 "e" ，成本为 1 。
- 将子串 source[2..2] 从 "e" 改为 "b" ，成本为 2 。
- 将子串 source[3..3] 从 "d" 改为 "e" ，成本为 20 。
产生的总成本是 5 + 1 + 2 + 20 = 28 。 
可以证明这是可能的最小成本。
```

<strong>示例 2：</strong>

```
输入：source = "abcdefgh", target = "acdeeghh", original = ["bcd","fgh","thh"], changed = ["cde","thh","ghh"], cost = [1,3,5]
输出：9
解释：将 "abcdefgh" 转换为 "acdeeghh"，执行以下操作：
- 将子串 source[1..3] 从 "bcd" 改为 "cde" ，成本为 1 。
- 将子串 source[5..7] 从 "fgh" 改为 "thh" ，成本为 3 。可以执行此操作，因为下标 [5,7] 与第一次操作选中的下标不相交。
- 将子串 source[5..7] 从 "thh" 改为 "ghh" ，成本为 5 。可以执行此操作，因为下标 [5,7] 与第一次操作选中的下标不相交，且与第二次操作选中的下标相同。
产生的总成本是 1 + 3 + 5 = 9 。
可以证明这是可能的最小成本。
```

<strong>示例 3：</strong>

```
输入：source = "abcdefgh", target = "addddddd", original = ["bcd","defgh"], changed = ["ddd","ddddd"], cost = [100,1578]
输出：-1
解释：无法将 "abcdefgh" 转换为 "addddddd" 。
如果选择子串 source[1..3] 执行第一次操作，以将 "abcdefgh" 改为 "adddefgh" ，你无法选择子串 source[3..7] 执行第二次操作，因为两次操作有一个共用下标 3 。
如果选择子串 source[3..7] 执行第一次操作，以将 "abcdefgh" 改为 "abcddddd" ，你无法选择子串 source[1..3] 执行第二次操作，因为两次操作有一个共用下标 3 。
```

<strong>提示：</strong>

- `1 <= source.length == target.length <= 1000`

- `source`、`target` 均由小写英文字母组成

- `1 <= cost.length == original.length == changed.length <= 100`

- `1 <= original[i].length == changed[i].length <= source.length`

- `original[i]`、`changed[i]` 均由小写英文字母组成

- `original[i] != changed[i]`

- `1 <= cost[i] <= 10⁶`

## 二、思考过程

先抓住题目的对象与目标：**转换字符串的最小成本 II**。它被标记为「图、字典树、数组、字符串」，难度为「困难」。

第一层思考：把“求一个最优值/方案数”转成“求一组状态的值”。先确定最后一步从哪里来，再倒推状态转移；用表格保存重叠子问题的答案，避免重复搜索。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **动态规划**。形式化建模如下：

设状态集合为 $S$，$dp[s]$ 表示到达状态 $s$ 的最优值或方案数。转移写作
$$dp[s]=\operatorname*{opt}_{t\in \operatorname{pre}(s)}\lbrace dp[t]\oplus w(t,s)\rbrace,$$
其中 $\operatorname{pre}(s)$ 是前驱集合，$\oplus$ 依题意取加、取最小或计数相加。初始状态满足 $dp[s_0]=base$，最终答案是目标状态的值。

![动态规划结构示意图](../assets/diagrams/dp.svg)

*图：状态依赖图：先算前驱，再算当前状态。*

## 四、算法设计

1. 定义状态与答案的对应关系
2. 写出转移方程和初值
3. 按依赖顺序递推
4. 从目标状态取答案

## 五、代码实现

```python3
class Solution:
    def minimumCost(self, source: str, target: str, original: list[str], changed: list[str], cost: list[int]) -> int:
        n = len(source)
        best = {}
        nodes = set()
        for a, b, c in zip(original, changed, cost):
            key = (a, b)
            if c < best.get(key, 10**18):
                best[key] = c
            nodes.add(a)
            nodes.add(b)
        names = list(nodes)
        idx = {s: i for i, s in enumerate(names)}
        m = len(names)
        INF = 10**18
        dist = [[INF] * m for _ in range(m)]
        for i in range(m):
            dist[i][i] = 0
        for (a, b), c in best.items():
            u, v = idx[a], idx[b]
            if c < dist[u][v]:
                dist[u][v] = c
        for k in range(m):
            dk = dist[k]
            for i in range(m):
                dik = dist[i][k]
                if dik == INF:
                    continue
                di = dist[i]
                for j in range(m):
                    x = dik + dk[j]
                    if x < di[j]:
                        di[j] = x

        lengths = sorted({len(a) for a in original})
        dp = [INF] * (n + 1)
        dp[0] = 0
        for i in range(n):
            if dp[i] == INF:
                continue
            if source[i] == target[i] and dp[i] < dp[i + 1]:
                dp[i + 1] = dp[i]
            for L in lengths:
                j = i + L
                if j > n:
                    break
                s = source[i:j]
                u = idx.get(s)
                if u is None:
                    continue
                t = target[i:j]
                v = idx.get(t)
                if v is None:
                    continue
                d = dist[u][v]
                if d < INF and dp[i] + d < dp[j]:
                    dp[j] = dp[i] + d
        return -1 if dp[n] == INF else dp[n]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 11 处循环；首个循环在第 6 行：`for a, b, c in zip(original, changed, cost):` |
| 分支 | 11 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；哈希容器去重/索引 |
| 返回 | 第 58 行 `return -1 if dp[n] == INF else dp[n]` |

代码的骨架是“维护 动态规划 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

归纳假设：所有前驱状态的最优值已正确。转移枚举了到达当前状态的最后一步，故不漏解；取最优或计数相加保持最优性/计数完备性。

## 八、复杂度分析

- **时间**：O(状态数 × 单状态转移数)，常见为 O(n)、O(n²) 或 O(n·W)
- **空间**：O(状态数)，可用滚动数组压缩

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 初始化是否覆盖空状态/长度为 1 的状态
- 转移顺序是否保证前驱先算
- 答案取最大值还是计数相加

## 十、算法地图

```mermaid
flowchart LR
    A["读题：转换字符串的最小成本 II"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

