---
title: "3957. M 个非重叠子数组最大和 II"
problem_id: "3957"
slug: "maximum-sum-of-m-non-overlapping-subarrays-ii"
difficulty: "困难"
category: "动态规划"
tags: ["队列", "数组", "二分查找", "动态规划", "前缀和", "滑动窗口", "Monotonic Queue"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-sum-of-m-non-overlapping-subarrays-ii/"
generated: "2026-12-05"
---

# 3957. M 个非重叠子数组最大和 II

> **难度**：困难　**主题**：队列 · 数组 · 二分查找 · 动态规划 · 前缀和 · 滑动窗口 · Monotonic Queue　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-sum-of-m-non-overlapping-subarrays-ii/)

## 一、题意与约束

给你一个长度为 `n` 的整数数组 `nums`，以及三个整数 `m`、`l` 和 `r`。

你的任务是从 `nums` 中选择 <strong>至少</strong> 一个且<strong>至多</strong> `m` 个<strong>互不重叠的子数组</strong>，并满足：

- 每个被选择的<strong>子数组</strong> 的长度都在 `[l, r]` 范围内（包含两端）。

- 所有被选择<strong>子数组</strong>的总和 <strong>最大</strong>。

返回你能够取得的<strong>最大</strong> 总和。

<strong>子数组</strong> 是数组中一个连续的 <strong>非空</strong>元素序列。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [4,1,-5,2], m = 2, l = 1, r = 3

<strong>输出：</strong> 7

<strong>解释：</strong>

一种最优策略是：

- 选择子数组 `[4, 1]`，其和为 `4 + 1 = 5`；再选择子数组 `[2]`，其和为 2。两个子数组的长度都在 `[l, r]` 范围内。

- 这些子数组的总和为 `5 + 2 = 7`，这是在至多 `m = 2` 个子数组下能够取得的最大总和。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [1,0,3,4], m = 2, l = 1, r = 2

<strong>输出：</strong> 8

<strong>解释：</strong>

一种最优策略是：

- 选择子数组 `[1]`，其和为 `1`；再选择子数组 `[3, 4]`，其和为 `3 + 4 = 7`。两个子数组的长度都在 `[l, r]` 范围内。

- 这些子数组的总和为 `1 + 7 = 8`，这是在至多 `m = 2` 个子数组下能够取得的最大总和。

<strong>示例 3：</strong>

<strong>输入：</strong> nums = [-1,7,-4], m = 1, l = 2, r = 3

<strong>输出：</strong> 6

<strong>解释：</strong>

- 选择 `nums` 中的子数组 `[-1, 7]`，其长度在 `[l, r]` 范围内。

- 该子数组的总和为 `-1 + 7 = 6`，这是在至多 `m = 1` 个子数组下能够取得的最大总和。

<strong>示例 4：</strong>

<strong>输入：</strong> nums = [-3,-4,-1], m = 2, l = 1, r = 2

<strong>输出：</strong> -1

<strong>解释：</strong>

- `nums` 的所有子数组和均为负数。最优策略是选择子数组 `[-1]`，它的长度在 `[l, r]` 范围内。

- 该子数组的总和为 -1，这是在至多 `m = 2` 个子数组下能够取得的最大总和。

<strong>提示：</strong>

- `1 <= n == nums.length <= 10⁵`

- `-10⁵<= nums[i] <= 10⁵`

- `1 <= m <= n`

- `1 <= l <= r <= n`

## 二、思考过程

先抓住题目的对象与目标：**M 个非重叠子数组最大和 II**。它被标记为「队列、数组、二分查找、动态规划」，难度为「困难」。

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
from collections import deque
from bisect import insort
class Solution:
    def maximumSum(self, nums: list[int], m: int, l: int, r: int) -> int:
        n=len(nums)
        pre=[0]*(n+1)
        for i,x in enumerate(nums): pre[i+1]=pre[i]+x
        # best single subarray
        res=-10**30; ms=[]
        for i in range(n-l,-1,-1):
            insort(ms,pre[i+l])
            v=ms[-1]-pre[i]
            if v>res: res=v
            if i+r<=n:
                p=pre[i+r]
                ms.pop(__import__('bisect').bisect_left(ms,p))
        def helper(cost):
            dp=[0]*(n+1); cnt=[0]*(n+1); dq=deque()
            def val(i): return dp[i]-pre[i]
            def bad(a,b):
                va=val(a); vb=val(b)
                return va<vb or (va==vb and cnt[a]<=cnt[b])
            for i in range(l,n+1):
                add=i-l
                while dq and bad(dq[-1],add): dq.pop()
                dq.append(add)
                while dq and dq[0] < i-r: dq.popleft()
                dp[i]=dp[i-1]; cnt[i]=cnt[i-1]
                if dq:
                    take=val(dq[0])+pre[i]-cost
                    tc=cnt[dq[0]]+1
                    if take>dp[i] or (take==dp[i] and tc>cnt[i]):
                        dp[i]=take; cnt[i]=tc
            return dp[n],cnt[n]
        z,c=helper(0)
        if c==0: return res
        if c<=m: return z
        lo=0; hi=10**18
        while lo<=hi:
            mid=(lo+hi)//2
            v,cc=helper(mid)
            if cc>m: lo=mid+1
            else: hi=mid-1
        v,cc=helper(hi)
        return v+hi*m

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 7 行：`for i,x in enumerate(nums): pre[i+1]=pre[i]+x` |
| 分支 | 8 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；队列控制搜索顺序 |
| 返回 | 第 19 行 `def val(i): return dp[i]-pre[i]`；第 22 行 `return va<vb or (va==vb and cnt[a]<=cnt[b])` |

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
    A["读题：M 个非重叠子数组最大和 II"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

