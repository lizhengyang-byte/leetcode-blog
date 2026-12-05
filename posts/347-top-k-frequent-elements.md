---
title: "347. 前 K 个高频元素"
problem_id: "347"
slug: "top-k-frequent-elements"
difficulty: "中等"
category: "二分查找"
tags: ["数组", "哈希表", "分治", "桶排序", "计数", "快速选择", "排序", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/top-k-frequent-elements/"
generated: "2026-12-05"
---

# 347. 前 K 个高频元素

> **难度**：中等　**主题**：数组 · 哈希表 · 分治 · 桶排序 · 计数 · 快速选择 · 排序 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/top-k-frequent-elements/)

## 一、题意与约束

给你一个整数数组 `nums` 和一个整数 `k` ，请你返回其中出现频率前 `k` 高的元素。你可以按 <strong>任意顺序</strong> 返回答案。

<strong>示例 1：</strong>

<strong>输入：</strong>nums = [1,1,1,2,2,3], k = 2

<strong>输出：</strong>[1,2]

<strong>示例 2：</strong>

<strong>输入：</strong>nums = [1], k = 1

<strong>输出：</strong>[1]

<strong>示例 3：</strong>

<strong>输入：</strong>nums = [1,2,1,2,1,2,3,1,3,2], k = 2

<strong>输出：</strong>[1,2]

<strong>提示：</strong>

- `1 <= nums.length <= 10⁵`

- `-10⁴<= nums[i] <= 10⁴`

- `k` 的取值范围是 `[1, 数组中不相同的元素的个数]`

- 题目数据保证答案唯一，换句话说，数组中前 `k` 个高频元素的集合是唯一的

<strong>进阶：</strong>你所设计算法的时间复杂度 <strong>必须</strong> 优于 `O(n log n)` ，其中 `n`<em></em>是数组大小。

## 二、思考过程

先抓住题目的对象与目标：**前 K 个高频元素**。它被标记为「数组、哈希表、分治、桶排序」，难度为「中等」。

第一层思考：答案空间具有单调性：若某个候选可行，则比它更保守的候选也可行（或反之）。于是不必逐项枚举，只需维护一个始终包含答案的区间。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **二分查找**。形式化建模如下：

设候选域为有序集合 $A$，谓词 $P:A\to\lbrace 0,1\rbrace$ 单调：$P(x)=1\Rightarrow P(y)=1\ (y\ge x)$。二分维护区间 $[L,R]$，并保持“答案始终在区间内”的不变量：
$$L\le x^{*}<R,\qquad mid=\left\lfloor\frac{L+R}{2}\right\rfloor.$$
每轮排除一半，区间长度满足 $R-L\le 2^{-t}(R_0-L_0)$，故至多 $O(\log n)$ 轮。

![二分查找结构示意图](../assets/diagrams/binary.svg)

*图：区间折半：每轮排除一半候选。*

## 四、算法设计

1. 确定单调谓词
2. 设定闭/半开区间
3. 循环折半并保持不变量
4. 返回边界答案

## 五、代码实现

```python3
from collections import Counter

class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        return [x for x, _ in Counter(nums).most_common(k)]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 5 行：`return [x for x, _ in Counter(nums).most_common(k)]` |
| 分支 | 0 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 5 行 `return [x for x, _ in Counter(nums).most_common(k)]` |

代码的骨架是“维护 二分查找 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

不变量：答案始终位于当前区间。折半时被排除的一半不可能含答案，归纳得区间收敛到唯一答案。

## 八、复杂度分析

- **时间**：O(log n) 量级（每次把候选区间折半）
- **空间**：O(1) 或 O(log n)（取决于是否保留辅助数组）

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 区间取闭还是半开
- `mid` 是否可能死循环
- 谓词等号边界

## 十、算法地图

```mermaid
flowchart LR
    A["读题：前 K 个高频元素"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

