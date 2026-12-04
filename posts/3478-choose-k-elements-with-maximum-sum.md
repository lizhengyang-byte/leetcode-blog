---
title: "3478. 选出和最大的 K 个元素"
problem_id: "3478"
slug: "choose-k-elements-with-maximum-sum"
difficulty: "中等"
category: "堆与有序集合"
tags: ["数组", "排序", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/choose-k-elements-with-maximum-sum/"
generated: "2026-12-04"
---

# 3478. 选出和最大的 K 个元素

> **难度**：中等　**主题**：数组 · 排序 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/choose-k-elements-with-maximum-sum/)

## 一、题意与约束

给你两个整数数组，`nums1` 和 `nums2`，长度均为 `n`，以及一个正整数 `k` 。

对从 `0` 到 `n - 1` 每个下标 `i` ，执行下述操作：

- 找出所有满足 `nums1[j]` 小于 `nums1[i]` 的下标 `j` 。

- 从这些下标对应的 `nums2[j]` 中选出 <strong>至多</strong> `k` 个，并 <strong>最大化</strong> 这些值的总和作为结果。

返回一个长度为 `n` 的数组 `answer` ，其中 `answer[i]` 表示对应下标 `i` 的结果。

<strong>示例 1：</strong>

<strong>输入：</strong>nums1 = [4,2,1,5,3], nums2 = [10,20,30,40,50], k = 2

<strong>输出：</strong>[80,30,0,80,50]

<strong>解释：</strong>

- 对于 `i = 0` ：满足 `nums1[j] < nums1[0]` 的下标为 `[1, 2, 4]` ，选出其中值最大的两个，结果为 `50 + 30 = 80` 。

- 对于 `i = 1` ：满足 `nums1[j] < nums1[1]` 的下标为 `[2]` ，只能选择这个值，结果为 `30` 。

- 对于 `i = 2` ：不存在满足 `nums1[j] < nums1[2]` 的下标，结果为 `0` 。

- 对于 `i = 3` ：满足 `nums1[j] < nums1[3]` 的下标为 `[0, 1, 2, 4]` ，选出其中值最大的两个，结果为 `50 + 30 = 80` 。

- 对于 `i = 4` ：满足 `nums1[j] < nums1[4]` 的下标为 `[1, 2]` ，选出其中值最大的两个，结果为 `30 + 20 = 50` 。

<strong>示例 2：</strong>

<strong>输入：</strong>nums1 = [2,2,2,2], nums2 = [3,1,2,3], k = 1

<strong>输出：</strong>[0,0,0,0]

<strong>解释：</strong>由于 `nums1` 中的所有元素相等，不存在满足条件 `nums1[j] < nums1[i]`，所有位置的结果都是 0 。

<strong>提示：</strong>

- `n == nums1.length == nums2.length`

- `1 <= n <= 10⁵`

- `1 <= nums1[i], nums2[i] <= 10⁶`

- `1 <= k <= n`

## 二、思考过程

先抓住题目的对象与目标：**选出和最大的 K 个元素**。它被标记为「数组、排序、堆」，难度为「中等」。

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
import heapq
class Solution:
    def findMaxSum(self, nums1: List[int], nums2: List[int], k: int) -> List[int]:
        n = len(nums1)
        order = sorted(range(n), key=lambda i: nums1[i])
        heap = []
        s = 0
        ans = [0] * n
        i = 0
        while i < n:
            j = i
            v = nums1[order[i]]
            # 处理所有 nums1 值严格小于 v 的
            while j < n and nums1[order[j]] == v:
                j += 1
            for t in range(i, j):
                ans[order[t]] = s
            for t in range(i, j):
                idx = order[t]
                heapq.heappush(heap, nums2[idx])
                s += nums2[idx]
                if len(heap) > k:
                    s -= heapq.heappop(heap)
            i = j
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 10 行：`while i < n:` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 堆维护候选顺序 |
| 返回 | 第 25 行 `return ans` |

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
    A["读题：选出和最大的 K 个元素"] --> B["抽象：堆与有序集合"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **堆与有序集合** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

