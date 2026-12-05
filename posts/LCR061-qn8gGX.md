---
title: "LCR 061. 查找和最小的 K 对数字"
problem_id: "LCR 061"
slug: "qn8gGX"
difficulty: "中等"
category: "堆与有序集合"
tags: ["数组", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/qn8gGX/"
generated: "2026-12-05"
---

# LCR 061. 查找和最小的 K 对数字

> **难度**：中等　**主题**：数组 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/qn8gGX/)

## 一、题意与约束

给定两个以升序排列的整数数组 `nums1` 和<strong></strong>`nums2`<strong></strong>, 以及一个整数 `k`<strong></strong>。

定义一对值 `(u,v)`，其中第一个元素来自 `nums1`，第二个元素来自 `nums2`<strong></strong>。

请找到和最小的 `k` 个数对 `(u<sub>1</sub>,v<sub>1</sub>)`, `(u<sub>2</sub>,v<sub>2</sub>)` ... `(u<sub>k</sub>,v<sub>k</sub>)` 。

<strong>示例 1：</strong>

```
输入: nums1 = [1,7,11], nums2 = [2,4,6], k = 3
输出: [1,2],[1,4],[1,6]
解释: 返回序列中的前 3 对数：
 [1,2],[1,4],[1,6],[7,2],[7,4],[11,2],[7,6],[11,4],[11,6]
```

<strong>示例 2：</strong>

```
输入: nums1 = [1,1,2], nums2 = [1,2,3], k = 2
输出: [1,1],[1,1]
解释: 返回序列中的前 2 对数：
 [1,1],[1,1],[1,2],[2,1],[1,2],[2,2],[1,3],[1,3],[2,3]
```

<strong>示例 3：</strong>

```
输入: nums1 = [1,2], nums2 = [3], k = 3 
输出: [1,3],[2,3]
解释: 也可能序列中所有的数对都被返回:[1,3],[2,3]
```

<strong>提示：</strong>

- `1 <= nums1.length, nums2.length <= 10⁴`

- `-10⁹<= nums1[i], nums2[i] <= 10⁹`

- `nums1`, `nums2` 均为升序排列

- `1 <= k <= 1000`

注意：本题与主站 373 题相同：[https://leetcode.cn/problems/find-k-pairs-with-smallest-sums/](https://leetcode.cn/problems/find-k-pairs-with-smallest-sums/)

## 二、思考过程

先抓住题目的对象与目标：**查找和最小的 K 对数字**。它被标记为「数组、堆」，难度为「中等」。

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
    def kSmallestPairs(self, nums1: list, nums2: list, k: int) -> list:
        if not nums1 or not nums2:
            return []
        heap = [(nums1[0] + nums2[0], 0, 0)]
        seen = {(0, 0)}
        res = []
        while heap and len(res) < k:
            s, i, j = heapq.heappop(heap)
            res.append([nums1[i], nums2[j]])
            if i + 1 < len(nums1) and (i + 1, j) not in seen:
                seen.add((i + 1, j))
                heapq.heappush(heap, (nums1[i + 1] + nums2[j], i + 1, j))
            if j + 1 < len(nums2) and (i, j + 1) not in seen:
                seen.add((i, j + 1))
                heapq.heappush(heap, (nums1[i] + nums2[j + 1], i, j + 1))
        return res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 10 行：`while heap and len(res) < k:` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引；堆维护候选顺序 |
| 返回 | 第 6 行 `return []`；第 19 行 `return res` |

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
    A["读题：查找和最小的 K 对数字"] --> B["抽象：堆与有序集合"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **堆与有序集合** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

