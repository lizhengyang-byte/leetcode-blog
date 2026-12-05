---
title: "4041. 构造子集和的最少操作次数 II"
problem_id: "4041"
slug: "minimum-operations-to-form-subset-sum-ii"
difficulty: "困难"
category: "动态规划"
tags: ["数组", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-operations-to-form-subset-sum-ii/"
generated: "2026-12-05"
---

# 4041. 构造子集和的最少操作次数 II

> **难度**：困难　**主题**：数组 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-operations-to-form-subset-sum-ii/)

## 一、题意与约束

给你一个整数数组 `nums` 和一个整数 `sum`。

一次 <strong>操作</strong> 中，选择一个当前值为 `x` 的元素，并将其替换为 `2 * x` 或 `floor(x / 2)`。

对于每个元素，<strong>乘法</strong> 操作和<strong>除法</strong> 操作可以按照任意顺序执行。

返回所需的 <strong>最少</strong> 操作次数，使得操作后的数组中存在一个 <strong>子集</strong>，其元素之和<strong>恰好</strong> 等于 `sum`。如果无法做到，则返回 `-1`。

数组的<strong>子集</strong>是从数组中选择若干个元素得到的集合，也可以不选择任何元素。

`floor()` 函数返回除法结果的整数部分。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [10,2], sum = 13

<strong>输出：</strong> 3

<strong>解释：</strong>

- 将 `nums[0] = 10` 除以 2 一次：`10 → 5`，需要 1 次操作。

- 将 `nums[1] = 2` 连续乘以 2 两次：`2 → 4 → 8`，需要 2 次操作。

- 执行这些操作后，`nums = [5, 8]`。子集 `{5, 8}` 的元素和为 13，总共使用了 3 次操作。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [6,3], sum = 8

<strong>输出：</strong> 2

<strong>解释：</strong>

- 通过 2 次操作将 `nums[1] = 3` 变为 2：

- 先将 `nums[1]` 除以 2，得到 1。

- 再将 `nums[1] = 1` 乘以 2，得到 2。

- 执行这些操作后，`nums = [6, 2]`。子集 `{6, 2}` 的元素和为 8，总共使用了 2 次操作。

<strong>示例 3：</strong>

<strong>输入：</strong> nums = [2,2], sum = 7

<strong>输出：</strong> -1

<strong>解释：</strong>

- 不存在任何操作序列，能够使 `nums` 的某个子集的元素和等于 7，因此答案为 `-1`。

<strong>提示：</strong>

- `1 <= nums.length <= 100`

- `1 <= nums[i] <= 500`

- `1 <= sum <= 5000`

## 二、思考过程

先抓住题目的对象与目标：**构造子集和的最少操作次数 II**。它被标记为「数组、动态规划」，难度为「困难」。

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
    def minOperations(self, nums: List[int], sum: int) -> int:
        target = sum
        INF = 10**9
        dp = [INF] * (target + 1)
        dp[0] = 0
        for x in nums:
            cands = {}
            a = 0
            xa = x
            while a <= 20:
                # multiply chain from xa
                c = a
                v = xa
                while v <= target:
                    old = cands.get(v)
                    if old is None or c < old:
                        cands[v] = c
                    v <<= 1
                    c += 1
                # divide chain from xa
                c = a
                v = xa
                while v >= 1:
                    old = cands.get(v)
                    if old is None or c < old:
                        cands[v] = c
                    v >>= 1
                    c += 1
                xa >>= 1
                a += 1
                if xa == 0:
                    break
            cur = dp
            ndp = dp[:]
            for val, c in cands.items():
                if val <= 0:
                    continue
                lim = target - val
                for s in range(lim, -1, -1):
                    base = cur[s]
                    nv = base + c
                    if nv < ndp[s + val]:
                        ndp[s + val] = nv
            dp = ndp
        res = dp[target]
        return -1 if res >= INF else res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 8 行：`for x in nums:` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；哈希容器去重/索引 |
| 返回 | 第 48 行 `return -1 if res >= INF else res` |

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
    A["读题：构造子集和的最少操作次数 II"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

