---
title: "1655. 分配重复整数"
problem_id: "1655"
slug: "distribute-repeating-integers"
difficulty: "困难"
category: "动态规划"
tags: ["位运算", "数组", "哈希表", "动态规划", "回溯", "位掩码", "计数"]
language: "Python 3"
source: "https://leetcode.cn/problems/distribute-repeating-integers/"
generated: "2026-12-05"
---

# 1655. 分配重复整数

> **难度**：困难　**主题**：位运算 · 数组 · 哈希表 · 动态规划 · 回溯 · 位掩码 · 计数　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/distribute-repeating-integers/)

## 一、题意与约束

给你一个长度为 `n` 的整数数组 `nums` ，这个数组中至多有 `50` 个不同的值。同时你有 `m` 个顾客的订单 `quantity` ，其中，整数 `quantity[i]` 是第 `i` 位顾客订单的数目。请你判断是否能将 `nums` 中的整数分配给这些顾客，且满足：

- 第 `i` 位顾客 <strong>恰好</strong>有 `quantity[i]` 个整数。

- 第 `i` 位顾客拿到的整数都是 <strong>相同的</strong> 。

- 每位顾客都满足上述两个要求。

如果你可以分配 `nums` 中的整数满足上面的要求，那么请返回 `true` ，否则返回 `false` 。

<strong>示例 1：</strong>

```
输入：nums = [1,2,3,4], quantity = [2]
输出：false
解释：第 0 位顾客没办法得到两个相同的整数。
```

<strong>示例 2：</strong>

```
输入：nums = [1,2,3,3], quantity = [2]
输出：true
解释：第 0 位顾客得到 [3,3] 。整数 [1,2] 都没有被使用。
```

<strong>示例 3：</strong>

```
输入：nums = [1,1,2,2], quantity = [2,2]
输出：true
解释：第 0 位顾客得到 [1,1] ，第 1 位顾客得到 [2,2] 。
```

<strong>提示：</strong>

- `n == nums.length`

- `1 <= n <= 10⁵`

- `1 <= nums[i] <= 1000`

- `m == quantity.length`

- `1 <= m <= 10`

- `1 <= quantity[i] <= 10⁵`

- `nums` 中至多有 `50` 个不同的数字。

## 二、思考过程

先抓住题目的对象与目标：**分配重复整数**。它被标记为「位运算、数组、哈希表、动态规划」，难度为「困难」。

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
    def canDistribute(self, nums, quantity):
        from collections import Counter
        counts = sorted(Counter(nums).values(), reverse=True)
        m = len(quantity)
        sums = [0] * (1 << m)
        for mask in range(1, 1 << m):
            low = mask & (-mask)
            idx = low.bit_length() - 1
            sums[mask] = sums[mask ^ low] + quantity[idx]
        memo = {}
        def dfs(i, mask):
            if mask == (1 << m) - 1:
                return True
            if i >= len(counts):
                return False
            key = (i, mask)
            if key in memo:
                return memo[key]
            remaining = ((1 << m) - 1) ^ mask
            sub = remaining
            while True:
                if sums[sub] <= counts[i]:
                    nm = mask | sub
                    if dfs(i + 1, nm):
                        memo[key] = True
                        return True
                if sub == 0:
                    break
                sub = (sub - 1) & remaining
            memo[key] = False
            return False
        return dfs(0, 0)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 7 行：`for mask in range(1, 1 << m):` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；哈希容器去重/索引；搜索函数展开状态空间 |
| 返回 | 第 14 行 `return True`；第 16 行 `return False` |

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
    A["读题：分配重复整数"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

