---
title: "2163. 删除元素后和的最小差值"
problem_id: "2163"
slug: "minimum-difference-in-sums-after-removal-of-elements"
difficulty: "困难"
category: "动态规划"
tags: ["数组", "动态规划", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-difference-in-sums-after-removal-of-elements/"
generated: "2026-12-05"
---

# 2163. 删除元素后和的最小差值

> **难度**：困难　**主题**：数组 · 动态规划 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-difference-in-sums-after-removal-of-elements/)

## 一、题意与约束

给你一个下标从 <strong>0</strong> 开始的整数数组 `nums` ，它包含 `3 * n` 个元素。

你可以从 `nums` 中删除 <strong>恰好</strong> `n` 个元素，剩下的 `2 * n` 个元素将会被分成两个 <strong>相同大小</strong> 的部分。

- 前面 `n` 个元素属于第一部分，它们的和记为 `sum<sub>first</sub>` 。

- 后面 `n` 个元素属于第二部分，它们的和记为 `sum<sub>second</sub>` 。

两部分和的 <strong>差值</strong> 记为 `sum<sub>first</sub>- sum<sub>second</sub>` 。

- 比方说，`sum<sub>first</sub>= 3` 且 `sum<sub>second</sub>= 2` ，它们的差值为 `1` 。

- 再比方，`sum<sub>first</sub>= 2` 且 `sum<sub>second</sub>= 3` ，它们的差值为 `-1` 。

请你返回删除 `n` 个元素之后，剩下两部分和的 <strong>差值的最小值</strong> 是多少。

<strong>示例 1：</strong>

```
输入：nums = [3,1,2]
输出：-1
解释：nums 有 3 个元素，所以 n = 1 。
所以我们需要从 nums 中删除 1 个元素，并将剩下的元素分成两部分。
- 如果我们删除 nums[0] = 3 ，数组变为 [1,2] 。两部分和的差值为 1 - 2 = -1 。
- 如果我们删除 nums[1] = 1 ，数组变为 [3,2] 。两部分和的差值为 3 - 2 = 1 。
- 如果我们删除 nums[2] = 2 ，数组变为 [3,1] 。两部分和的差值为 3 - 1 = 2 。
两部分和的最小差值为 min(-1,1,2) = -1 。
```

<strong>示例 2：</strong>

```
输入：nums = [7,9,5,8,1,3]
输出：1
解释：n = 2 。所以我们需要删除 2 个元素，并将剩下元素分为 2 部分。
如果我们删除元素 nums[2] = 5 和 nums[3] = 8 ，剩下元素为 [7,9,1,3] 。和的差值为 (7+9) - (1+3) = 12 。
为了得到最小差值，我们应该删除 nums[1] = 9 和 nums[4] = 1 ，剩下的元素为 [7,5,8,3] 。和的差值为 (7+5) - (8+3) = 1 。
观察可知，最优答案为 1 。
```

<strong>提示：</strong>

- `nums.length == 3 * n`

- `1 <= n <= 10⁵`

- `1 <= nums[i] <= 10⁵`

## 二、思考过程

先抓住题目的对象与目标：**删除元素后和的最小差值**。它被标记为「数组、动态规划、堆」，难度为「困难」。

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
    def minimumDifference(self, nums):
        import heapq
        n=len(nums)//3
        m=3*n
        L=[0]*(m+1)
        h=[]; tot=0
        for i in range(m):
            heapq.heappush(h,-nums[i]); tot+=nums[i]
            if len(h)>n: tot+=heapq.heappop(h)
            if len(h)==n: L[i+1]=tot
        R=[0]*(m+1)
        h=[]; tot=0
        for i in range(m-1,-1,-1):
            heapq.heappush(h,nums[i]); tot+=nums[i]
            if len(h)>n: tot-=heapq.heappop(h)
            if len(h)==n: R[i]=tot
        return min(L[i]-R[i] for i in range(n,2*n+1))
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 8 行：`for i in range(m):` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 堆维护候选顺序 |
| 返回 | 第 18 行 `return min(L[i]-R[i] for i in range(n,2*n+1))` |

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
    A["读题：删除元素后和的最小差值"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

