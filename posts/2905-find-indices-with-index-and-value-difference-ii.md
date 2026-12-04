---
title: "2905. 找出满足差值条件的下标 II"
problem_id: "2905"
slug: "find-indices-with-index-and-value-difference-ii"
difficulty: "中等"
category: "数组与序列"
tags: ["数组", "双指针"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-indices-with-index-and-value-difference-ii/"
generated: "2026-12-04"
---

# 2905. 找出满足差值条件的下标 II

> **难度**：中等　**主题**：数组 · 双指针　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-indices-with-index-and-value-difference-ii/)

## 一、题意与约束

给你一个下标从 <strong>0</strong> 开始、长度为 `n` 的整数数组 `nums` ，以及整数 `indexDifference` 和整数 `valueDifference` 。

你的任务是从范围 `[0, n - 1]` 内找出 <strong>2</strong> 个满足下述所有条件的下标 `i` 和 `j` ：

- `abs(i - j) >= indexDifference` 且

- `abs(nums[i] - nums[j]) >= valueDifference`

返回整数数组 `answer`。如果存在满足题目要求的两个下标，则 `answer = [i, j]` ；否则，`answer = [-1, -1]` 。如果存在多组可供选择的下标对，只需要返回其中任意一组即可。

<strong>注意：</strong>`i` 和 `j` 可能 <strong>相等</strong> 。

<strong>示例 1：</strong>

```
输入：nums = [5,1,4,1], indexDifference = 2, valueDifference = 4
输出：[0,3]
解释：在示例中，可以选择 i = 0 和 j = 3 。
abs(0 - 3) >= 2 且 abs(nums[0] - nums[3]) >= 4 。
因此，[0,3] 是一个符合题目要求的答案。
[3,0] 也是符合题目要求的答案。
```

<strong>示例 2：</strong>

```
输入：nums = [2,1], indexDifference = 0, valueDifference = 0
输出：[0,0]
解释：
在示例中，可以选择 i = 0 和 j = 0 。 
abs(0 - 0) >= 0 且 abs(nums[0] - nums[0]) >= 0 。 
因此，[0,0] 是一个符合题目要求的答案。 
[0,1]、[1,0] 和 [1,1] 也是符合题目要求的答案。 
```

<strong>示例 3：</strong>

```
输入：nums = [1,2,3], indexDifference = 2, valueDifference = 4
输出：[-1,-1]
解释：在示例中，可以证明无法找出 2 个满足所有条件的下标。
因此，返回 [-1,-1] 。
```

<strong>提示：</strong>

- `1 <= n == nums.length <= 10⁵`

- `0 <= nums[i] <= 10⁹`

- `0 <= indexDifference <= 10⁵`

- `0 <= valueDifference <= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**找出满足差值条件的下标 II**。它被标记为「数组、双指针」，难度为「中等」。

第一层思考：数组问题的第一抓手是下标与区间。先明确要维护的是前缀、后缀、窗口还是差分，再决定扫描方向。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **数组与序列**。形式化建模如下：

数组 $a_0,\ldots,a_{n-1}$ 的前缀和定义为
$$S_i=\sum_{j<i}a_j,\qquad \sum_{j=l}^{r-1}a_j=S_r-S_l.$$
差分是其逆运算：区间加 $x$ 只需修改 $d_l+=x,\ d_r-=x$，最后前缀还原。

![数组与序列结构示意图](../assets/diagrams/array.svg)

*图：前缀和：区间和化为两个前缀之差。*

## 四、算法设计

1. 确定扫描方向
2. 维护前缀/差分/窗口
3. 逐元素更新
4. 输出区间结果

## 五、代码实现

```python3
class Solution:
    def findIndices(self, nums, indexDifference, valueDifference):
        n=len(nums); mn=(0,nums[0]); mx=(0,nums[0])
        for j in range(indexDifference,n):
            i=j-indexDifference
            if nums[i]<mn[1]: mn=(i,nums[i])
            if nums[i]>mx[1]: mx=(i,nums[i])
            if nums[j]-mn[1]>=valueDifference: return [mn[0],j]
            if mx[1]-nums[j]>=valueDifference: return [mx[0],j]
        return [-1,-1]
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 4 行：`for j in range(indexDifference,n):` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 8 行 `if nums[j]-mn[1]>=valueDifference: return [mn[0],j]`；第 9 行 `if mx[1]-nums[j]>=valueDifference: return [mx[0],j]` |

代码的骨架是“维护 数组与序列 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

前缀和归纳：$S_{i+1}=S_i+a_i$，故任意区间和可由两个前缀相减得到；差分与前缀互为逆运算。

## 八、复杂度分析

- **时间**：O(n)（线性扫描）
- **空间**：O(1) 或 O(n)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 空数组
- 单元素
- 下标越界与负数下标

## 十、算法地图

```mermaid
flowchart LR
    A["读题：找出满足差值条件的下标 II"] --> B["抽象：数组与序列"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数组与序列** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

