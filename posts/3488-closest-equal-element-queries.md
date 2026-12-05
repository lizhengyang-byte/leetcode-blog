---
title: "3488. 距离最小相等元素查询"
problem_id: "3488"
slug: "closest-equal-element-queries"
difficulty: "中等"
category: "二分查找"
tags: ["数组", "哈希表", "二分查找"]
language: "Python 3"
source: "https://leetcode.cn/problems/closest-equal-element-queries/"
generated: "2026-12-05"
---

# 3488. 距离最小相等元素查询

> **难度**：中等　**主题**：数组 · 哈希表 · 二分查找　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/closest-equal-element-queries/)

## 一、题意与约束

给你一个 <strong>环形</strong>数组 `nums` 和一个数组 `queries` 。

对于每个查询 `i` ，你需要找到以下内容：

- 数组 `nums` 中下标 `queries[i]` 处的元素与 <strong>任意</strong>其他下标 `j`（满足 `nums[j] == nums[queries[i]]`）之间的 <strong>最小</strong>距离。如果不存在这样的下标 `j`，则该查询的结果为 `-1` 。

返回一个数组 `answer`，其大小与 `queries` 相同，其中 `answer[i]` 表示查询`i`的结果。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [1,3,1,4,1,3,2], queries = [0,3,5]

<strong>输出：</strong> [2,-1,3]

<strong>解释：</strong>

- 查询 0：下标 `queries[0] = 0` 处的元素为 `nums[0] = 1` 。最近的相同值下标为 2，距离为 2。

- 查询 1：下标 `queries[1] = 3` 处的元素为 `nums[3] = 4` 。不存在其他包含值 4 的下标，因此结果为 -1。

- 查询 2：下标 `queries[2] = 5` 处的元素为 `nums[5] = 3` 。最近的相同值下标为 1，距离为 3（沿着循环路径：`5 -> 6 -> 0 -> 1`）。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [1,2,3,4], queries = [0,1,2,3]

<strong>输出：</strong> [-1,-1,-1,-1]

<strong>解释：</strong>

数组 `nums` 中的每个值都是唯一的，因此没有下标与查询的元素值相同。所有查询的结果均为 -1。

<strong>提示：</strong>

- `1 <= queries.length <= nums.length <= 10⁵`

- `1 <= nums[i] <= 10⁶`

- `0 <= queries[i] < nums.length`

## 二、思考过程

先抓住题目的对象与目标：**距离最小相等元素查询**。它被标记为「数组、哈希表、二分查找」，难度为「中等」。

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
import bisect
class Solution:
    def solveQueries(self, nums: List[int], queries: List[int]) -> List[int]:
        n = len(nums)
        pos = {}
        for i, v in enumerate(nums):
            pos.setdefault(v, []).append(i)
        ans = []
        for q in queries:
            lst = pos[nums[q]]
            if len(lst) < 2:
                ans.append(-1)
                continue
            k = bisect.bisect_left(lst, q)
            # same position appears once; neighbors cyclic
            prev = lst[k - 1] if k - 1 >= 0 else lst[-1]
            nxt = lst[k + 1] if k + 1 < len(lst) else lst[0]
            d1 = (q - prev) % n
            d2 = (nxt - q) % n
            ans.append(min(d1, d2))
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 6 行：`for i, v in enumerate(nums):` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 21 行 `return ans` |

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
    A["读题：距离最小相等元素查询"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

