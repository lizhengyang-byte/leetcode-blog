---
title: "3878. 统计好子数组"
problem_id: "3878"
slug: "count-good-subarrays"
difficulty: "困难"
category: "堆与有序集合"
tags: ["栈", "位运算", "数组", "单调栈"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-good-subarrays/"
generated: "2026-12-05"
---

# 3878. 统计好子数组

> **难度**：困难　**主题**：栈 · 位运算 · 数组 · 单调栈　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-good-subarrays/)

## 一、题意与约束

给你一个整数数组 `nums`。

如果一个 <strong>子数组</strong> 中所有元素的 <strong>按位或</strong> 等于该子数组中 <strong>至少出现一次</strong> 的元素，则称其为 <strong>好</strong> 子数组。

返回 `nums` 中好子数组的数量。

<strong>子数组</strong> 是数组中一段连续的 <strong>非空</strong> 元素序列。

这里，两个整数 `a` 和 `b` 的按位或表示为 `a | b`。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [4,2,3]

<strong>输出：</strong> 4

<strong>解释：</strong>

`nums` 的子数组有：

| 子数组 | 按位或 | 存在于子数组中 |
| --- | --- | --- |
| [4] | 4 = 4 | 是 |
| [2] | 2 = 2 | 是 |
| [3] | 3 = 3 | 是 |
| [4, 2] | 4 | 2 = 6 | 否 |
| [2, 3] | 2 | 3 = 3 | 是 |
| [4, 2, 3] | 4 | 2 | 3 = 7 | 否 |

因此，`nums` 的好子数组是 `[4]`、`[2]`、`[3]` 和 `[2, 3]`。所以答案为 4。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [1,3,1]

<strong>输出：</strong> 6

<strong>解释：</strong>

`nums` 中任何包含 3 的子数组的按位或都等于 3，只包含 1 的子数组的按位或都等于 1。

在这两种情况下，结果都存在于子数组中，因此所有子数组都是好子数组，答案为 6。

<strong>提示：</strong>

- `1 <= nums.length <= 10⁵`

- `0 <= nums[i] <= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**统计好子数组**。它被标记为「栈、位运算、数组、单调栈」，难度为「困难」。

第一层思考：每次只需要当前最小/最大候选，而不需要完整排序。堆用局部有序性换取更低的维护成本；有序集合则支持排名与前后驱查询。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **堆与有序集合**。形式化建模如下：

堆维护偏序：父节点不大于（或不小于）子节点。插入与删除堆顶的代价为 $O(\log n)$，取极值为 $O(1)$。若只需前 $k$ 个候选，保留大小为 $k$ 的堆即可把空间压到 $O(k)$。

![堆与有序集合结构示意图](../assets/diagrams/heap.svg)

*图：局部堆序：堆顶始终是当前最优候选。*

## 四、算法设计

1. 选择极值方向
2. 维护容量或堆序
3. 弹出无效候选
4. 取堆顶作为答案

## 五、代码实现

```python3

class Solution:
    def countGoodSubarrays(self, nums: List[int]) -> int:
        last = {}
        segs = []      # (value, lo, hi) ordered by hi descending
        total = 0
        for r, x in enumerate(nums):
            last[x] = r
            newsegs = [(x, r, r)]
            for v, lo, hi in segs:
                nv = v | x
                if newsegs[-1][0] == nv:
                    newsegs[-1] = (nv, lo, newsegs[-1][2])
                else:
                    newsegs.append((nv, lo, hi))
            segs = newsegs
            for v, lo, hi in segs:
                q = last.get(v, -1)
                if q >= lo:
                    if q > hi:
                        q = hi
                    total += q - lo + 1
        return total

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 7 行：`for r, x in enumerate(nums):` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 23 行 `return total` |

代码的骨架是“维护 堆与有序集合 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

堆序保证堆顶是当前极值；每次弹出后下沉恢复堆序，因此连续取出的序列单调。

## 八、复杂度分析

- **时间**：O(n log n)（堆操作）或 O(n log k)
- **空间**：O(n) 或 O(k)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 堆顶为空
- 相同优先级元素的稳定性
- 容量 k 大于元素数

## 十、算法地图

```mermaid
flowchart LR
    A["读题：统计好子数组"] --> B["抽象：堆与有序集合"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **堆与有序集合** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

