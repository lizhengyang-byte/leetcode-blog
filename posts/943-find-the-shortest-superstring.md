---
title: "943. 最短超级串"
problem_id: "943"
slug: "find-the-shortest-superstring"
difficulty: "困难"
category: "动态规划"
tags: ["位运算", "数组", "字符串", "动态规划", "位掩码", "哈密顿通路"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-the-shortest-superstring/"
generated: "2026-12-05"
---

# 943. 最短超级串

> **难度**：困难　**主题**：位运算 · 数组 · 字符串 · 动态规划 · 位掩码 · 哈密顿通路　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-the-shortest-superstring/)

## 一、题意与约束

给定一个字符串数组 `words`，找到以 `words` 中每个字符串作为子字符串的最短字符串。如果有多个有效最短字符串满足题目条件，返回其中 <strong>任意一个</strong> 即可。

我们可以假设 `words` 中没有字符串是 `words` 中另一个字符串的子字符串。

<strong>示例 1：</strong>

```
输入：words = ["alex","loves","leetcode"]
输出："alexlovesleetcode"
解释："alex"，"loves"，"leetcode" 的所有排列都会被接受。
```

<strong>示例 2：</strong>

```
输入：words = ["catg","ctaagt","gcta","ttca","atgcatc"]
输出："gctaagttcatgcatc"
```

<strong>提示：</strong>

- `1 <= words.length <= 12`

- `1 <= words[i].length <= 20`

- `words[i]` 由小写英文字母组成

- `words` 中的所有字符串 <strong>互不相同</strong>

## 二、思考过程

先抓住题目的对象与目标：**最短超级串**。它被标记为「位运算、数组、字符串、动态规划」，难度为「困难」。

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
    def shortestSuperstring(self, words: list[str]) -> str:
        n = len(words)
        over = [[0] * n for _ in range(n)]
        for i, a in enumerate(words):
            for j, b in enumerate(words):
                if i == j:
                    continue
                for k in range(min(len(a), len(b)), 0, -1):
                    if a[-k:] == b[:k]:
                        over[i][j] = k
                        break
        INF = 10 ** 9
        dp = [[INF] * n for _ in range(1 << n)]
        parent = [[-1] * n for _ in range(1 << n)]
        for i in range(n):
            dp[1 << i][i] = len(words[i])
        for mask in range(1 << n):
            for i in range(n):
                if not (mask >> i & 1):
                    continue
                for j in range(n):
                    if mask >> j & 1:
                        continue
                    nm = mask | 1 << j
                    nl = dp[mask][i] + len(words[j]) - over[i][j]
                    if nl < dp[nm][j]:
                        dp[nm][j] = nl
                        parent[nm][j] = i
        full = (1 << n) - 1
        last = min(range(n), key=lambda i: dp[full][i])
        perm = []; mask = full; cur = last
        while cur != -1:
            perm.append(cur)
            prev = parent[mask][cur]
            mask ^= 1 << cur
            cur = prev
        perm.reverse()
        res = words[perm[0]]
        for k in range(1, n):
            a, b = perm[k - 1], perm[k]
            res += words[b][over[a][b]:]
        return res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 12 处循环；首个循环在第 4 行：`over = [[0] * n for _ in range(n)]` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 43 行 `return res` |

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
    A["读题：最短超级串"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

