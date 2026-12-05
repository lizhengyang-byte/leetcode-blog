---
title: "3509. 最大化交错和为 K 的子序列乘积"
problem_id: "3509"
slug: "maximum-product-of-subsequences-with-an-alternating-sum-equal-to-k"
difficulty: "困难"
category: "动态规划"
tags: ["数组", "哈希表", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-product-of-subsequences-with-an-alternating-sum-equal-to-k/"
generated: "2026-12-05"
---

# 3509. 最大化交错和为 K 的子序列乘积

> **难度**：困难　**主题**：数组 · 哈希表 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-product-of-subsequences-with-an-alternating-sum-equal-to-k/)

## 一、题意与约束

给你一个整数数组 `nums` 和两个整数 `k` 与 `limit`，你的任务是找到一个非空的 <strong>子序列</strong>，满足以下条件：

- 它的 <strong>交错和</strong>等于 `k`。

- 在乘积 <strong>不超过</strong> `limit` 的前提下，<strong>最大化</strong>其所有数字的乘积。

返回满足条件的子序列的 <strong>乘积</strong>。如果不存在这样的子序列，则返回 -1。

<strong>子序列</strong>是指可以通过删除原数组中的某些（或不删除）元素并保持剩余元素顺序得到的新数组。

<strong>交错和</strong>是指一个 <strong>从下标 0 开始</strong>的数组中，<strong>偶数下标</strong>的元素之和减去 <strong>奇数下标</strong>的元素之和。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [1,2,3], k = 2, limit = 10

<strong>输出：</strong> 6

<strong>解释：</strong>

交错和为 2 的子序列有：

- `[1, 2, 3]`

- 交错和：`1 - 2 + 3 = 2`

- 乘积：`1 * 2 * 3 = 6`

- `[2]`

- 交错和：2

- 乘积：2

在 limit 内的最大乘积是 6。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [0,2,3], k = -5, limit = 12

<strong>输出：</strong> -1

<strong>解释：</strong>

不存在交错和恰好为 -5 的子序列。

<strong>示例 3：</strong>

<strong>输入：</strong> nums = [2,2,3,3], k = 0, limit = 9

<strong>输出：</strong> 9

<strong>解释：</strong>

交错和为 0 的子序列包括：

- `[2, 2]`

- 交错和：`2 - 2 = 0`

- 乘积：`2 * 2 = 4`

- `[3, 3]`

- 交错和：`3 - 3 = 0`

- 乘积：`3 * 3 = 9`

- `[2, 2, 3, 3]`

- 交错和：`2 - 2 + 3 - 3 = 0`

- 乘积：`2 * 2 * 3 * 3 = 36`

子序列 `[2, 2, 3, 3]` 虽然交错和为 `k` 且乘积最大，但 `36 > 9`，超出 limit 。下一个最大且在 limit 范围内的乘积是 9。

<strong>提示：</strong>

- `1 <= nums.length <= 150`

- `0 <= nums[i] <= 12`

- `-10⁵<= k <= 10⁵`

- `1 <= limit <= 5000`

## 二、思考过程

先抓住题目的对象与目标：**最大化交错和为 K 的子序列乘积**。它被标记为「数组、哈希表、动态规划」，难度为「困难」。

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
from enum import Enum
class State(Enum):
    FIRST=0;SUBTRACT=1;ADD=2
class Solution:
    def maxProduct(self, nums: list[int], k: int, limit: int) -> int:
        MIN=-5000
        if abs(k)>sum(nums):return -1
        @lru_cache(None)
        def dp(i,product,state,kk):
            if i==len(nums):
                return product if kk==0 and state!=State.FIRST and product<=limit else MIN
            res=dp(i+1,product,state,kk)
            if state==State.FIRST:
                v=dp(i+1,nums[i],State.SUBTRACT,kk-nums[i])
                if v>res:res=v
            elif state==State.SUBTRACT:
                v=dp(i+1,min(product*nums[i],limit+1),State.ADD,kk+nums[i])
                if v>res:res=v
            else:
                v=dp(i+1,min(product*nums[i],limit+1),State.SUBTRACT,kk-nums[i])
                if v>res:res=v
            return res
        ans=dp(0,1,State.FIRST,k)
        return -1 if ans==MIN else ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 没有显式循环，逻辑由常数次分支或库函数完成 |
| 分支 | 10 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 8 行 `if abs(k)>sum(nums):return -1`；第 12 行 `return product if kk==0 and state!=State.FIRST and product<=limi` |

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
    A["读题：最大化交错和为 K 的子序列乘积"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

