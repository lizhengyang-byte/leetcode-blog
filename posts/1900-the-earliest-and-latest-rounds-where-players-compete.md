---
title: "1900. 最佳运动员的比拼回合"
problem_id: "1900"
slug: "the-earliest-and-latest-rounds-where-players-compete"
difficulty: "困难"
category: "动态规划"
tags: ["记忆化", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/the-earliest-and-latest-rounds-where-players-compete/"
generated: "2026-12-05"
---

# 1900. 最佳运动员的比拼回合

> **难度**：困难　**主题**：记忆化 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/the-earliest-and-latest-rounds-where-players-compete/)

## 一、题意与约束

`n` 名运动员参与一场锦标赛，所有运动员站成一排，并根据 <strong>最开始的</strong> 站位从 `1` 到 `n` 编号（运动员 `1` 是这一排中的第一个运动员，运动员 `2` 是第二个运动员，依此类推）。

锦标赛由多个回合组成（从回合 `1` 开始）。每一回合中，这一排从前往后数的第 `i` 名运动员需要与从后往前数的第 `i` 名运动员比拼，获胜者将会进入下一回合。如果当前回合中运动员数目为奇数，那么中间那位运动员将轮空晋级下一回合。

- 例如，当前回合中，运动员 `1, 2, 4, 6, 7` 站成一排

- 运动员 `1` 需要和运动员 `7` 比拼

- 运动员 `2` 需要和运动员 `6` 比拼

- 运动员 `4` 轮空晋级下一回合

每回合结束后，获胜者将会基于最开始分配给他们的原始顺序（升序）重新排成一排。

编号为 `firstPlayer` 和 `secondPlayer` 的运动员是本场锦标赛中的最佳运动员。在他们开始比拼之前，完全可以战胜任何其他运动员。而任意两个其他运动员进行比拼时，其中任意一个都有获胜的可能，因此你可以 <strong>裁定</strong> 谁是这一回合的获胜者。

给你三个整数 `n`、`firstPlayer` 和 `secondPlayer` 。返回一个由两个值组成的整数数组，分别表示两位最佳运动员在本场锦标赛中比拼的 <strong>最早</strong> 回合数和 <strong>最晚</strong> 回合数。

<strong>示例 1：</strong>

```
输入：n = 11, firstPlayer = 2, secondPlayer = 4
输出：[3,4]
解释：
一种能够产生最早回合数的情景是：
回合 1：1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11
回合 2：2, 3, 4, 5, 6, 11
回合 3：2, 3, 4
一种能够产生最晚回合数的情景是：
回合 1：1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11
回合 2：1, 2, 3, 4, 5, 6
回合 3：1, 2, 4
回合 4：2, 4
```

<strong>示例 2：</strong>

```
输入：n = 5, firstPlayer = 1, secondPlayer = 5
输出：[1,1]
解释：两名最佳运动员 1 和 5 将会在回合 1 进行比拼。
不存在使他们在其他回合进行比拼的可能。
```

<strong>提示：</strong>

- `2 <= n <= 28`

- `1 <= firstPlayer < secondPlayer <= n`

## 二、思考过程

先抓住题目的对象与目标：**最佳运动员的比拼回合**。它被标记为「记忆化、动态规划」，难度为「困难」。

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
    def earliestAndLatest(self, n, firstPlayer, secondPlayer):
        from functools import lru_cache
        @lru_cache(None)
        def solve(n, a, b):
            if a+b==n-1: return (1,1)
            lo,hi=10**9,0
            half=n//2
            for mask in range(1<<half):
                win=[]
                for t in range(half):
                    x=t; y=n-1-t
                    win.append(x if (mask>>t)&1 else y)
                if n%2==1: win.append(half)
                win.sort()
                if a not in win or b not in win: continue
                r=solve(len(win),win.index(a),win.index(b))
                lo=min(lo,r[0]+1); hi=max(hi,r[1]+1)
            return (lo,hi)
        return list(solve(n,firstPlayer-1,secondPlayer-1))
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 9 行：`for mask in range(1<<half):` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 6 行 `if a+b==n-1: return (1,1)`；第 19 行 `return (lo,hi)` |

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
    A["读题：最佳运动员的比拼回合"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

