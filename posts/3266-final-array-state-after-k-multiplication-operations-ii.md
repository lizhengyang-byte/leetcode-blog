---
title: "3266. K 次乘运算后的最终数组 II"
problem_id: "3266"
slug: "final-array-state-after-k-multiplication-operations-ii"
difficulty: "困难"
category: "堆与有序集合"
tags: ["数组", "模拟", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/final-array-state-after-k-multiplication-operations-ii/"
generated: "2026-12-05"
---

# 3266. K 次乘运算后的最终数组 II

> **难度**：困难　**主题**：数组 · 模拟 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/final-array-state-after-k-multiplication-operations-ii/)

## 一、题意与约束

给你一个整数数组 `nums` ，一个整数 `k` 和一个整数 `multiplier` 。

你需要对 `nums` 执行 `k` 次操作，每次操作中：

- 找到 `nums` 中的 <strong>最小</strong> 值 `x` ，如果存在多个最小值，选择最 <strong>前面</strong> 的一个。

- 将 `x` 替换为 `x * multiplier` 。

`k` 次操作以后，你需要将 `nums` 中每一个数值对 `10⁹+ 7` 取余。

请你返回执行完 `k` 次乘运算以及取余运算之后，最终的 `nums` 数组。

<strong>示例 1：</strong>

<strong>输入：</strong>nums = [2,1,3,5,6], k = 5, multiplier = 2

<strong>输出：</strong>[8,4,6,5,6]

<strong>解释：</strong>

| 操作 | 结果 |
| --- | --- |
| 1 次操作后 | [2, 2, 3, 5, 6] |
| 2 次操作后 | [4, 2, 3, 5, 6] |
| 3 次操作后 | [4, 4, 3, 5, 6] |
| 4 次操作后 | [4, 4, 6, 5, 6] |
| 5 次操作后 | [8, 4, 6, 5, 6] |
| 取余操作后 | [8, 4, 6, 5, 6] |

<strong>示例 2：</strong>

<strong>输入：</strong>nums = [100000,2000], k = 2, multiplier = 1000000

<strong>输出：</strong>[999999307,999999993]

<strong>解释：</strong>

| 操作 | 结果 |
| --- | --- |
| 1 次操作后 | [100000, 2000000000] |
| 2 次操作后 | [100000000000, 2000000000] |
| 取余操作后 | [999999307, 999999993] |

<strong>提示：</strong>

- `1 <= nums.length <= 10⁴`

- `1 <= nums[i] <= 10⁹`

- `1 <= k <= 10⁹`

- `1 <= multiplier <= 10⁶`

## 二、思考过程

先抓住题目的对象与目标：**K 次乘运算后的最终数组 II**。它被标记为「数组、模拟、堆」，难度为「困难」。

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
    def getFinalState(self, nums: List[int], k: int, multiplier: int) -> List[int]:
        MOD = 10 ** 9 + 7
        n = len(nums)
        if multiplier == 1:
            return [x % MOD for x in nums]
        mx0 = max(nums)
        h = [(nums[i], i) for i in range(n)]
        heapq.heapify(h)
        while k > 0 and h[0][0] < mx0:
            v, i = heapq.heappop(h)
            nums[i] = v * multiplier
            heapq.heappush(h, (nums[i], i))
            k -= 1
        if k > 0:
            q, r = divmod(k, n)
            ord_idx = [i for v, i in sorted((nums[i], i) for i in range(n))]
            p = pow(multiplier, q, MOD)
            for i in range(n):
                nums[i] = (nums[i] % MOD) * p % MOD
            for t in range(r):
                i = ord_idx[t]
                nums[i] = nums[i] * multiplier % MOD
        return [x % MOD for x in nums]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 7 处循环；首个循环在第 7 行：`return [x % MOD for x in nums]` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 堆维护候选顺序 |
| 返回 | 第 7 行 `return [x % MOD for x in nums]`；第 25 行 `return [x % MOD for x in nums]` |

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
    A["读题：K 次乘运算后的最终数组 II"] --> B["抽象：堆与有序集合"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **堆与有序集合** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。


## 十二、深读：从会写到写对

这道题适合作为 **堆与有序集合** 的迁移训练。深读要问“为什么只需要局部有序”。堆只保证父节点优于子节点，因此堆顶是极值，但堆内没有全序；若题目需要排名、区间第 k 或前后驱，就必须用有序集合或树状结构。复杂度差在 $O(\log n)$ 的常数与可用的操作集合。

把当前解法拆成三层：

1. **表示层**：输入被压缩成什么状态？状态必须足够小，且能区分不同答案。
2. **转移层**：每一步只改变常数个状态；若一次改变太多，说明状态定义还不够抽象。
3. **证明层**：用「初始成立 → 转移保持 → 终止给出答案」三段式检查，而不是只靠样例。

进一步追问：如果数据规模扩大十倍，当前最昂贵的操作是什么？能否用预处理、单调性、空间换时间或在线维护把它压掉？把答案写进代码注释，下一篇同类题就能直接复用这套骨架。
