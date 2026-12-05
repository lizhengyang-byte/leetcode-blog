---
title: "1563. 石子游戏 V"
problem_id: "1563"
slug: "stone-game-v"
difficulty: "困难"
category: "动态规划"
tags: ["数组", "数学", "动态规划", "博弈论"]
language: "Python 3"
source: "https://leetcode.cn/problems/stone-game-v/"
generated: "2026-12-05"
---

# 1563. 石子游戏 V

> **难度**：困难　**主题**：数组 · 数学 · 动态规划 · 博弈论　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/stone-game-v/)

## 一、题意与约束

几块石子 <strong>排成一行</strong> ，每块石子都有一个关联值，关联值为整数，由数组 `stoneValue` 给出。

游戏中的每一轮：Alice 会将这行石子分成两个 <strong>非空行</strong>（即，左侧行和右侧行）；Bob 负责计算每一行的值，即此行中所有石子的值的总和。Bob 会丢弃值最大的行，Alice 的得分为剩下那行的值（每轮累加）。如果两行的值相等，Bob 让 Alice 决定丢弃哪一行。下一轮从剩下的那一行开始。

只 <strong>剩下一块石子</strong> 时，游戏结束。Alice 的分数最初为 <strong>`0`</strong> 。

返回 <strong>Alice 能够获得的最大分数</strong><em>。</em>

<strong>示例 1：</strong>

```
输入：stoneValue = [6,2,3,4,5,5]
输出：18
解释：在第一轮中，Alice 将行划分为 [6，2，3]，[4，5，5] 。左行的值是 11 ，右行的值是 14 。Bob 丢弃了右行，Alice 的分数现在是 11 。
在第二轮中，Alice 将行分成 [6]，[2，3] 。这一次 Bob 扔掉了左行，Alice 的分数变成了 16（11 + 5）。
最后一轮 Alice 只能将行分成 [2]，[3] 。Bob 扔掉右行，Alice 的分数现在是 18（16 + 2）。游戏结束，因为这行只剩下一块石头了。
```

<strong>示例 2：</strong>

```
输入：stoneValue = [7,7,7,7,7,7,7]
输出：28
```

<strong>示例 3：</strong>

```
输入：stoneValue = [4]
输出：0
```

<strong>提示：</strong>

- `1 <= stoneValue.length <= 500`

- `1 <= stoneValue[i] <= 10⁶`

## 二、思考过程

先抓住题目的对象与目标：**石子游戏 V**。它被标记为「数组、数学、动态规划、博弈论」，难度为「困难」。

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
    def stoneGameV(self, stoneValue):
        from bisect import bisect_right
        n = len(stoneValue)
        pre = [0] * (n + 1)
        for i, v in enumerate(stoneValue):
            pre[i + 1] = pre[i] + v
        if n == 1:
            return 0
        dp = [[0] * n for _ in range(n)]
        ptr = [i - 1 for i in range(n)]
        lbest = [0] * n
        has = [False] * n
        for j in range(1, n):
            rbest = None
            cur = j - 1
            pj = pre[j + 1]
            for i in range(j - 1, -1, -1):
                val = (pj + pre[i]) // 2
                q = bisect_right(pre, val, i + 1, j + 1) - 1
                bk = q - 1
                if bk > j - 1:
                    bk = j - 1
                if bk < i - 1:
                    bk = i - 1
                eqk = -1
                if 2 * val == pj + pre[i] and i <= q - 1 <= j - 1 and pre[q] == val:
                    eqk = q - 1
                if bk >= i:
                    p = ptr[i]
                    while p < bk:
                        p += 1
                        c = pre[p + 1] - pre[i] + dp[i][p]
                        if (not has[i]) or c > lbest[i]:
                            lbest[i] = c
                            has[i] = True
                    ptr[i] = p
                if bk + 1 <= cur:
                    for k in range(cur, bk, -1):
                        c = dp[k + 1][j] - pre[k + 1]
                        if rbest is None or c > rbest:
                            rbest = c
                    cur = bk
                best = lbest[i] if has[i] else 0
                if rbest is not None:
                    c2 = rbest + pj
                    if c2 > best:
                        best = c2
                if eqk >= 0:
                    a = dp[i][eqk]
                    b = dp[eqk + 1][j]
                    c3 = pre[eqk + 1] - pre[i] + (a if a > b else b)
                    if c3 > best:
                        best = c3
                dp[i][j] = best
        return dp[0][n - 1]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 7 处循环；首个循环在第 6 行：`for i, v in enumerate(stoneValue):` |
| 分支 | 14 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 9 行 `return 0`；第 56 行 `return dp[0][n - 1]` |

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
    A["读题：石子游戏 V"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

