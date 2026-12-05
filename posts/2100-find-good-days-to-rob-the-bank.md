---
title: "2100. 适合野炊的日子"
problem_id: "2100"
slug: "find-good-days-to-rob-the-bank"
difficulty: "中等"
category: "动态规划"
tags: ["数组", "动态规划", "前缀和"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-good-days-to-rob-the-bank/"
generated: "2026-12-05"
---

# 2100. 适合野炊的日子

> **难度**：中等　**主题**：数组 · 动态规划 · 前缀和　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-good-days-to-rob-the-bank/)

## 一、题意与约束

你和朋友们准备去野炊。给你一个下标从 <strong>0</strong> 开始的整数数组 `security` ，其中 `security[i]` 是第 `i` 天的建议出行指数。日子从 `0` 开始编号。同时给你一个整数 `time` 。

如果第 `i` 天满足以下所有条件，我们称它为一个适合野炊的日子：

- 第 `i` 天前和后都分别至少有 `time` 天。

- 第 `i` 天前连续 `time` 天建议出行指数都是非递增的。

- 第 `i` 天后连续 `time` 天建议出行指数都是非递减的。

更正式的，第 `i` 天是一个适合野炊的日子当且仅当：`security[i - time] >= security[i - time + 1] >= ... >= security[i] <= ... <= security[i + time - 1] <= security[i + time]`.

请你返回一个数组，包含 <strong>所有</strong> 适合野炊的日子（下标从 <strong>0</strong> 开始）。返回的日子可以 <strong>任意</strong> 顺序排列。

<strong>示例 1：</strong>

```
输入：security = [5,3,3,3,5,6,2], time = 2
输出：[2,3]
解释：
第 2 天，我们有 security[0] >= security[1] >= security[2] <= security[3] <= security[4] 。
第 3 天，我们有 security[1] >= security[2] >= security[3] <= security[4] <= security[5] 。
没有其他日子符合这个条件，所以日子 2 和 3 是适合野炊的日子。
```

<strong>示例 2：</strong>

```
输入：security = [1,1,1,1,1], time = 0
输出：[0,1,2,3,4]
解释：
因为 time 等于 0 ，所以每一天都是适合野炊的日子，所以返回每一天。
```

<strong>示例 3：</strong>

```
输入：security = [1,2,3,4,5,6], time = 2
输出：[]
解释：
没有任何一天的前 2 天建议出行指数是非递增的。
所以没有适合野炊的日子，返回空数组。
```

<strong>提示：</strong>

- `1 <= security.length <= 10⁵`

- `0 <= security[i], time <= 10⁵`

## 二、思考过程

先抓住题目的对象与目标：**适合野炊的日子**。它被标记为「数组、动态规划、前缀和」，难度为「中等」。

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
    def goodDaysToRobBank(self, security, time):
        n = len(security)
        inc = [0] * n
        for i in range(1, n):
            if security[i] <= security[i - 1]:
                inc[i] = inc[i - 1] + 1
        dec = [0] * n
        for i in range(n - 2, -1, -1):
            if security[i] <= security[i + 1]:
                dec[i] = dec[i + 1] + 1
        return [i for i in range(time, n - time) if inc[i] >= time and dec[i] >= time]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 5 行：`for i in range(1, n):` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 12 行 `return [i for i in range(time, n - time) if inc[i] >= time and d` |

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
    A["读题：适合野炊的日子"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

