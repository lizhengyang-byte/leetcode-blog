---
title: "1815. 得到新鲜甜甜圈的最多组数"
problem_id: "1815"
slug: "maximum-number-of-groups-getting-fresh-donuts"
difficulty: "困难"
category: "动态规划"
tags: ["位运算", "记忆化", "数组", "动态规划", "位掩码"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-number-of-groups-getting-fresh-donuts/"
generated: "2026-12-05"
---

# 1815. 得到新鲜甜甜圈的最多组数

> **难度**：困难　**主题**：位运算 · 记忆化 · 数组 · 动态规划 · 位掩码　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-number-of-groups-getting-fresh-donuts/)

## 一、题意与约束

有一个甜甜圈商店，每批次都烤 `batchSize` 个甜甜圈。这个店铺有个规则，就是在烤一批新的甜甜圈时，之前 <strong>所有</strong> 甜甜圈都必须已经全部销售完毕。给你一个整数 `batchSize` 和一个整数数组 `groups` ，数组中的每个整数都代表一批前来购买甜甜圈的顾客，其中 `groups[i]` 表示这一批顾客的人数。每一位顾客都恰好只要一个甜甜圈。

当有一批顾客来到商店时，他们所有人都必须在下一批顾客来之前购买完甜甜圈。如果一批顾客中第一位顾客得到的甜甜圈不是上一组剩下的，那么这一组人都会很开心。

你可以随意安排每批顾客到来的顺序。请你返回在此前提下，<strong>最多</strong> 有多少组人会感到开心。

<strong>示例 1：</strong>

```
输入：batchSize = 3, groups = [1,2,3,4,5,6]
输出：4
解释：你可以将这些批次的顾客顺序安排为 [6,2,4,5,1,3] 。那么第 1，2，4，6 组都会感到开心。
```

<strong>示例 2：</strong>

```
输入：batchSize = 4, groups = [1,3,2,5,2,2,1,6]
输出：4
```

<strong>提示：</strong>

- `1 <= batchSize <= 9`

- `1 <= groups.length <= 30`

- `1 <= groups[i] <= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**得到新鲜甜甜圈的最多组数**。它被标记为「位运算、记忆化、数组、动态规划」，难度为「困难」。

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
from functools import lru_cache

class Solution:
    def maxHappyGroups(self, batchSize: int, groups: list[int]) -> int:
        b = batchSize
        cnt = [0] * b
        ans = 0
        for g in groups:
            r = g % b
            if r == 0:
                ans += 1
            else:
                cnt[r] += 1

        @lru_cache(maxsize=None)
        def dp(rem: int, tup: tuple) -> int:
            counts = list(tup)
            best = 0
            for r in range(1, b):
                if counts[r] == 0:
                    continue
                counts[r] -= 1
                nrem = (rem + r) % b
                happy = 1 if rem == 0 else 0
                best = max(best, happy + dp(nrem, tuple(counts)))
                counts[r] += 1
            return best

        return ans + dp(0, tuple(cnt))

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 8 行：`for g in groups:` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 27 行 `return best`；第 29 行 `return ans + dp(0, tuple(cnt))` |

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
    A["读题：得到新鲜甜甜圈的最多组数"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

