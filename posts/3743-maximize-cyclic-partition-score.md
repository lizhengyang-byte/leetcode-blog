---
title: "3743. 循环划分的最大得分"
problem_id: "3743"
slug: "maximize-cyclic-partition-score"
difficulty: "困难"
category: "动态规划"
tags: ["数组", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximize-cyclic-partition-score/"
generated: "2026-12-05"
---

# 3743. 循环划分的最大得分

> **难度**：困难　**主题**：数组 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximize-cyclic-partition-score/)

## 一、题意与约束

给你一个 <strong>循环</strong>数组 `nums` 和一个整数 `k`。

将 `nums` <strong>划分</strong>为 <strong>最多</strong> `k` 个子数组。由于 `nums` 是循环数组，这些子数组可以从数组末尾环绕回起点。

子数组的 <strong>范围</strong>定义为其 <strong>最大值</strong>与 <strong>最小值</strong>的差值。划分的 <strong>得分</strong>是所有子数组范围的总和。

返回所有循环划分方案中可能获得的 <strong>最大得分</strong>。

<strong>子数组</strong>是数组中的一个连续非空的元素序列。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [1,2,3,3], k = 2

<strong>输出：</strong> 3

<strong>解释：</strong>

- 将 `nums` 划分为 `[2, 3]` 和 `[3, 1]`（环绕）。

- `[2, 3]` 的范围是 `max(2, 3) - min(2, 3) = 3 - 2 = 1`。

- `[3, 1]` 的范围是 `max(3, 1) - min(3, 1) = 3 - 1 = 2`。

- 总得分为 `1 + 2 = 3`。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [1,2,3,3], k = 1

<strong>输出：</strong> 2

<strong>解释：</strong>

- 将 `nums` 划分为 `[1, 2, 3, 3]`。

- `[1, 2, 3, 3]` 的范围是 `max(1, 2, 3, 3) - min(1, 2, 3, 3) = 3 - 1 = 2`。

- 总得分为 `2`。

<strong>示例 3：</strong>

<strong>输入：</strong> nums = [1,2,3,3], k = 4

<strong>输出：</strong> 3

<strong>解释：</strong>

与示例 1 相同，将 `nums` 划分为 `[2, 3]` 和 `[3, 1]`。注意，可以将 `nums` 划分为少于 `k` 个子数组。

<strong>提示：</strong>

- `1 <= nums.length <= 1000`

- `1 <= nums[i] <= 10⁹`

- `1 <= k <= nums.length`

## 二、思考过程

先抓住题目的对象与目标：**循环划分的最大得分**。它被标记为「数组、动态规划」，难度为「困难」。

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
    def maximumScore(self, nums: list[int], k: int) -> int:
        NEG=-10**30
        def helper(A,op):
            K=2*k
            dp=[[NEG]*3 for _ in range(K+1)]
            dp[0][op]=0
            for x in A:
                for j in range(K-1,-1,-1):
                    row=dp[j]
                    for l in range(3):
                        v=row[l]
                        if v==NEG:continue
                        if l+1<3:
                            nv=v+x
                            if nv>dp[j+1][l+1]:dp[j+1][l+1]=nv
                        if l:
                            nv=v-x
                            if nv>dp[j+1][l-1]:dp[j+1][l-1]=nv
            return max(dp[i][op] for i in range(0,K+1,2))
        return max(helper(nums,0),helper(nums,1),helper(nums,2))

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 6 行：`dp=[[NEG]*3 for _ in range(K+1)]` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 20 行 `return max(dp[i][op] for i in range(0,K+1,2))`；第 21 行 `return max(helper(nums,0),helper(nums,1),helper(nums,2))` |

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
    A["读题：循环划分的最大得分"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

