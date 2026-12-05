---
title: "1589. 所有排列中的最大和"
problem_id: "1589"
slug: "maximum-sum-obtained-of-any-permutation"
difficulty: "中等"
category: "排序与选择"
tags: ["贪心", "数组", "前缀和", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-sum-obtained-of-any-permutation/"
generated: "2026-12-05"
---

# 1589. 所有排列中的最大和

> **难度**：中等　**主题**：贪心 · 数组 · 前缀和 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-sum-obtained-of-any-permutation/)

## 一、题意与约束

有一个整数数组 `nums` ，和一个查询数组 `requests` ，其中 `requests[i] = [start<sub>i</sub>, end<sub>i</sub>]` 。第 `i` 个查询求 `nums[start<sub>i</sub>] + nums[start<sub>i</sub>+ 1] + ... + nums[end<sub>i</sub>- 1] + nums[end<sub>i</sub>]` 的结果 ，`start<sub>i</sub>` 和 `end<sub>i</sub>` 数组索引都是 <strong>从 0 开始</strong> 的。

你可以任意排列 `nums` 中的数字，请你返回所有查询结果之和的最大值。

由于答案可能会很大，请你将它对 `10⁹+ 7` <strong>取余</strong> 后返回。

<strong>示例 1：</strong>

```
输入：nums = [1,2,3,4,5], requests = [[1,3],[0,1]]
输出：19
解释：一个可行的 nums 排列为 [2,1,3,4,5]，并有如下结果：
requests[0] -> nums[1] + nums[2] + nums[3] = 1 + 3 + 4 = 8
requests[1] -> nums[0] + nums[1] = 2 + 1 = 3
总和为：8 + 3 = 11。
一个总和更大的排列为 [3,5,4,2,1]，并有如下结果：
requests[0] -> nums[1] + nums[2] + nums[3] = 5 + 4 + 2 = 11
requests[1] -> nums[0] + nums[1] = 3 + 5 = 8
总和为： 11 + 8 = 19，这个方案是所有排列中查询之和最大的结果。
```

<strong>示例 2：</strong>

```
输入：nums = [1,2,3,4,5,6], requests = [[0,1]]
输出：11
解释：一个总和最大的排列为 [6,5,4,3,2,1] ，查询和为 [11]。
```

<strong>示例 3：</strong>

```
输入：nums = [1,2,3,4,5,10], requests = [[0,2],[1,3],[1,1]]
输出：47
解释：一个和最大的排列为 [4,10,5,3,2,1] ，查询结果分别为 [19,18,10]。
```

<strong>提示：</strong>

- `n == nums.length`

- `1 <= n <= 10⁵`

- `0 <= nums[i] <= 10⁵`

- `1 <= requests.length <= 10⁵`

- `requests[i].length == 2`

- `0 <= start<sub>i</sub><= end<sub>i</sub>< n`

## 二、思考过程

先抓住题目的对象与目标：**所有排列中的最大和**。它被标记为「贪心、数组、前缀和、排序」，难度为「中等」。

第一层思考：排序把无序集合变成可利用的单调结构；很多“第 k 小/相邻差/区间合并”问题在排序后只需一次线性扫描。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **排序与选择**。形式化建模如下：

排序建立全序关系 $\preceq$，使任意相邻元素满足 $a_i\preceq a_{i+1}$。比较排序的决策树下界为
$$T(n)\ge \log_2(n!)=\Theta(n\log n).$$
排序后，第 $k$ 小、相邻差与区间合并都可在线性扫描中解决。

![排序与选择结构示意图](../assets/diagrams/sort.svg)

*图：排序把无序集合变成单调序列。*

## 四、算法设计

1. 确定排序键
2. 排序或维护前 k
3. 线性扫描统计
4. 输出结果

## 五、代码实现

```python3
class Solution:
    def maxSumRangeQuery(self, nums, requests):
        MOD = 10**9 + 7
        n = len(nums)
        diff = [0] * (n + 1)
        for a, b in requests:
            diff[a] += 1
            diff[b + 1] -= 1
        cnt = [0] * n
        cur = 0
        for i in range(n):
            cur += diff[i]
            cnt[i] = cur
        cnt.sort(reverse=True)
        nums.sort(reverse=True)
        total = 0
        for i in range(n):
            if cnt[i] == 0:
                break
            total += cnt[i] * nums[i]
        return total % MOD

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 6 行：`for a, b in requests:` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 21 行 `return total % MOD` |

代码的骨架是“维护 排序与选择 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

比较排序的每次交换消除一个逆序；排序后全序成立。基于比较的决策树下界由 $n!$ 种可能排列推出。

## 八、复杂度分析

- **时间**：O(n log n)（比较排序）或 O(n + k)（计数排序）
- **空间**：O(n) 或 O(1)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 比较器是否满足全序
- 相同键的稳定性
- 第 k 小从 0 还是 1 开始

## 十、算法地图

```mermaid
flowchart LR
    A["读题：所有排列中的最大和"] --> B["抽象：排序与选择"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **排序与选择** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

