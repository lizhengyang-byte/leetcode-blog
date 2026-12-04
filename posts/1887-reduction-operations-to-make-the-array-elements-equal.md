---
title: "1887. 使数组元素相等的减少操作次数"
problem_id: "1887"
slug: "reduction-operations-to-make-the-array-elements-equal"
difficulty: "中等"
category: "排序与选择"
tags: ["数组", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/reduction-operations-to-make-the-array-elements-equal/"
generated: "2026-12-04"
---

# 1887. 使数组元素相等的减少操作次数

> **难度**：中等　**主题**：数组 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/reduction-operations-to-make-the-array-elements-equal/)

## 一、题意与约束

给你一个整数数组 `nums` ，你的目标是令 `nums` 中的所有元素相等。完成一次减少操作需要遵照下面的几个步骤：

- 找出 `nums` 中的 <strong>最大</strong> 值。记这个值为 `largest` 并取其下标 `i` （<strong>下标从 0 开始计数</strong>）。如果有多个元素都是最大值，则取最小的 `i` 。

- 找出 `nums` 中的 <strong>下一个最大</strong> 值，这个值 <strong>严格小于</strong> `largest` ，记为 `nextLargest` 。

- 将 `nums[i]` 减少到 `nextLargest` 。

返回使<em></em>`nums`<em></em>中的所有元素相等的操作次数。

<strong>示例 1：</strong>

```
输入：nums = [5,1,3]
输出：3
解释：需要 3 次操作使 nums 中的所有元素相等：
1. largest = 5 下标为 0 。nextLargest = 3 。将 nums[0] 减少到 3 。nums = [3,1,3] 。
2. largest = 3 下标为 0 。nextLargest = 1 。将 nums[0] 减少到 1 。nums = [1,1,3] 。
3. largest = 3 下标为 2 。nextLargest = 1 。将 nums[2] 减少到 1 。nums = [1,1,1] 。
```

<strong>示例 2：</strong>

```
输入：nums = [1,1,1]
输出：0
解释：nums 中的所有元素已经是相等的。
```

<strong>示例 3：</strong>

```
输入：nums = [1,1,2,2,3]
输出：4
解释：需要 4 次操作使 nums 中的所有元素相等：
1. largest = 3 下标为 4 。nextLargest = 2 。将 nums[4] 减少到 2 。nums = [1,1,2,2,2] 。
2. largest = 2 下标为 2 。nextLargest = 1 。将 nums[2] 减少到 1 。nums = [1,1,1,2,2] 。 
3. largest = 2 下标为 3 。nextLargest = 1 。将 nums[3] 减少到 1 。nums = [1,1,1,1,2] 。 
4. largest = 2 下标为 4 。nextLargest = 1 。将 nums[4] 减少到 1 。nums = [1,1,1,1,1] 。
```

<strong>提示：</strong>

- `1 <= nums.length <= 5 * 10⁴`

- `1 <= nums[i] <= 5 * 10⁴`

## 二、思考过程

先抓住题目的对象与目标：**使数组元素相等的减少操作次数**。它被标记为「数组、排序」，难度为「中等」。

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
    def reductionOperations(self, nums):
        nums.sort()
        ans=0; ops=0
        for i in range(1,len(nums)):
            if nums[i]!=nums[i-1]: ops+=1
            ans+=ops
        return ans
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 5 行：`for i in range(1,len(nums)):` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 8 行 `return ans` |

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
    A["读题：使数组元素相等的减少操作次数"] --> B["抽象：排序与选择"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **排序与选择** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

