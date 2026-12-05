---
title: "1477. 找两个和为目标值且不重叠的子数组"
problem_id: "1477"
slug: "find-two-non-overlapping-sub-arrays-each-with-target-sum"
difficulty: "中等"
category: "动态规划"
tags: ["数组", "哈希表", "二分查找", "动态规划", "滑动窗口"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-two-non-overlapping-sub-arrays-each-with-target-sum/"
generated: "2026-12-05"
---

# 1477. 找两个和为目标值且不重叠的子数组

> **难度**：中等　**主题**：数组 · 哈希表 · 二分查找 · 动态规划 · 滑动窗口　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-two-non-overlapping-sub-arrays-each-with-target-sum/)

## 一、题意与约束

给你一个整数数组 `arr` 和一个整数值 `target` 。

请你在 `arr` 中找 <strong>两个互不重叠的子数组</strong> 且它们的和都等于 `target` 。可能会有多种方案，请你返回满足要求的两个子数组长度和的 <strong>最小值</strong> 。

请返回满足要求的 <strong>最小</strong> 长度和，如果无法找到这样的两个子数组，请返回 `-1`。

<strong>示例 1：</strong>

```
输入：arr = [3,2,2,4,3], target = 3
输出：2
解释：只有两个子数组和为 3 （[3] 和 [3]）。它们的长度和为 2 。
```

<strong>示例 2：</strong>

```
输入：arr = [7,3,4,7], target = 7
输出：2
解释：尽管我们有 3 个互不重叠的子数组和为 7 （[7], [3,4] 和 [7]），但我们会选择第一个和第三个子数组，因为它们的长度和 2 是最小值。
```

<strong>示例 3：</strong>

```
输入：arr = [4,3,2,6,2,3,4], target = 6
输出：-1
解释：我们只有一个和为 6 的子数组。
```

<strong>提示：</strong>

- `1 <= arr.length <= 10^5`

- `1 <= arr[i] <= 1000`

- `1 <= target <= 10^8`

## 二、思考过程

先抓住题目的对象与目标：**找两个和为目标值且不重叠的子数组**。它被标记为「数组、哈希表、二分查找、动态规划」，难度为「中等」。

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
    def minSumOfLengths(self, arr, target):
        INF = float('inf')
        n = len(arr)
        pre = [0] * (n + 1)
        for i, v in enumerate(arr):
            pre[i + 1] = pre[i] + v
        left = [INF] * (n + 1)
        first = {0: 0}
        cur = INF
        for e in range(1, n + 1):
            need = pre[e] - target
            if need in first:
                cur = min(cur, e - first[need])
            first.setdefault(pre[e], e)
            left[e] = cur
        right = [INF] * (n + 2)
        last = {}
        cur = INF
        for s in range(n, 0, -1):
            last.setdefault(pre[s], s)
            need = pre[s - 1] + target
            if need in last:
                cur = min(cur, last[need] - (s - 1))
            right[s] = cur
        ans = INF
        for i in range(1, n + 1):
            if left[i - 1] != INF and right[i] != INF:
                ans = min(ans, left[i - 1] + right[i])
        return -1 if ans == INF else ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 6 行：`for i, v in enumerate(arr):` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；哈希容器去重/索引 |
| 返回 | 第 30 行 `return -1 if ans == INF else ans` |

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
    A["读题：找两个和为目标值且不重叠的子数组"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

