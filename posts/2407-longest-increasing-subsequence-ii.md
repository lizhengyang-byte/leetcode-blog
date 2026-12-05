---
title: "2407. 最长递增子序列 II"
problem_id: "2407"
slug: "longest-increasing-subsequence-ii"
difficulty: "困难"
category: "动态规划"
tags: ["树状数组", "线段树", "队列", "数组", "分治", "动态规划", "Monotonic Queue"]
language: "Python 3"
source: "https://leetcode.cn/problems/longest-increasing-subsequence-ii/"
generated: "2026-12-05"
---

# 2407. 最长递增子序列 II

> **难度**：困难　**主题**：树状数组 · 线段树 · 队列 · 数组 · 分治 · 动态规划 · Monotonic Queue　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/longest-increasing-subsequence-ii/)

## 一、题意与约束

给你一个整数数组 `nums` 和一个整数 `k` 。

找到 `nums` 中满足以下要求的最长子序列：

- 子序列 <strong>严格递增</strong>

- 子序列中相邻元素的差值 <strong>不超过</strong> `k` 。

请你返回满足上述要求的 <strong>最长子序列</strong> 的长度。

<strong>子序列</strong> 是从一个数组中删除部分元素后，剩余元素不改变顺序得到的数组。

<strong>示例 1：</strong>

```
输入：nums = [4,2,1,4,3,4,5,8,15], k = 3
输出：5
解释：
满足要求的最长子序列是 [1,3,4,5,8] 。
子序列长度为 5 ，所以我们返回 5 。
注意子序列 [1,3,4,5,8,15] 不满足要求，因为 15 - 8 = 7 大于 3 。
```

<strong>示例 2：</strong>

```
输入：nums = [7,4,5,1,8,12,4,7], k = 5
输出：4
解释：
满足要求的最长子序列是 [4,5,8,12] 。
子序列长度为 4 ，所以我们返回 4 。
```

<strong>示例 3：</strong>

```
输入：nums = [1,5], k = 1
输出：1
解释：
满足要求的最长子序列是 [1] 。
子序列长度为 1 ，所以我们返回 1 。
```

<strong>提示：</strong>

- `1 <= nums.length <= 10⁵`

- `1 <= nums[i], k <= 10⁵`

## 二、思考过程

先抓住题目的对象与目标：**最长递增子序列 II**。它被标记为「树状数组、线段树、队列、数组」，难度为「困难」。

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
    def lengthOfLIS(self, nums: list[int], k: int) -> int:
        mx = max(nums)
        size = 1
        while size < mx + 2:
            size <<= 1
        tree = [0] * (2 * size)

        def query(l, r):
            res = 0
            l += size
            r += size
            while l <= r:
                if l & 1:
                    if tree[l] > res:
                        res = tree[l]
                    l += 1
                if not (r & 1):
                    if tree[r] > res:
                        res = tree[r]
                    r -= 1
                l >>= 1
                r >>= 1
            return res

        def update(pos, val):
            p = pos + size
            if tree[p] >= val:
                return
            tree[p] = val
            p >>= 1
            while p:
                nv = tree[p << 1] if tree[p << 1] > tree[p << 1 | 1] else tree[p << 1 | 1]
                if tree[p] == nv:
                    break
                tree[p] = nv
                p >>= 1

        best = 0
        for v in nums:
            lo = v - k if v - k > 1 else 1
            cur = query(lo, v - 1) + 1
            update(v, cur)
            if cur > best:
                best = cur
        return best

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 6 行：`while size < mx + 2:` |
| 分支 | 9 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 25 行 `return res`；第 30 行 `return` |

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
    A["读题：最长递增子序列 II"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

