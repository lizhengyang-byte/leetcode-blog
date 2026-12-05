---
title: "1991. 找到数组的中间位置"
problem_id: "1991"
slug: "find-the-middle-index-in-array"
difficulty: "简单"
category: "数组与序列"
tags: ["数组", "前缀和"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-the-middle-index-in-array/"
generated: "2026-12-05"
---

# 1991. 找到数组的中间位置

> **难度**：简单　**主题**：数组 · 前缀和　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-the-middle-index-in-array/)

## 一、题意与约束

给你一个下标从 <strong>0</strong> 开始的整数数组 `nums` ，请你找到 <strong>最左边</strong> 的中间位置 `middleIndex` （也就是所有可能中间位置下标最小的一个）。

中间位置 `middleIndex` 是满足 `nums[0] + nums[1] + ... + nums[middleIndex-1] == nums[middleIndex+1] + nums[middleIndex+2] + ... + nums[nums.length-1]` 的数组下标。

如果 `middleIndex == 0` ，左边部分的和定义为 `0` 。类似的，如果 `middleIndex == nums.length - 1` ，右边部分的和定义为 `0` 。

请你返回满足上述条件 <strong>最左边</strong> 的<em></em>`middleIndex` ，如果不存在这样的中间位置，请你返回 `-1` 。

<strong>示例 1：</strong>

```
输入：nums = [2,3,-1,8,4]
输出：3
解释：
下标 3 之前的数字和为：2 + 3 + -1 = 4
下标 3 之后的数字和为：4 = 4
```

<strong>示例 2：</strong>

```
输入：nums = [1,-1,4]
输出：2
解释：
下标 2 之前的数字和为：1 + -1 = 0
下标 2 之后的数字和为：0
```

<strong>示例 3：</strong>

```
输入：nums = [2,5]
输出：-1
解释：
不存在符合要求的 middleIndex 。
```

<strong>示例 4：</strong>

```
输入：nums = [1]
输出：0
解释：
下标 0 之前的数字和为：0
下标 0 之后的数字和为：0
```

<strong>提示：</strong>

- `1 <= nums.length <= 100`

- `-1000 <= nums[i] <= 1000`

<strong>注意：</strong>本题与主站 724 题相同：[https://leetcode.cn/problems/find-pivot-index/](https://leetcode.cn/problems/find-pivot-index/)

## 二、思考过程

先抓住题目的对象与目标：**找到数组的中间位置**。它被标记为「数组、前缀和」，难度为「简单」。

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
    def findMiddleIndex(self, nums):
        total = sum(nums)
        left = 0
        for i, v in enumerate(nums):
            if left == total - left - v:
                return i
            left += v
        return -1

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 5 行：`for i, v in enumerate(nums):` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 7 行 `return i`；第 9 行 `return -1` |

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
    A["读题：找到数组的中间位置"] --> B["抽象：数组与序列"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数组与序列** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

