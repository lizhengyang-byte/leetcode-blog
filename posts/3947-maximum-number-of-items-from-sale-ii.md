---
title: "3947. 购买最多物品数目 II"
problem_id: "3947"
slug: "maximum-number-of-items-from-sale-ii"
difficulty: "中等"
category: "堆与有序集合"
tags: ["贪心", "数组", "排序", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-number-of-items-from-sale-ii/"
generated: "2026-12-05"
---

# 3947. 购买最多物品数目 II

> **难度**：中等　**主题**：贪心 · 数组 · 排序 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-number-of-items-from-sale-ii/)

## 一、题意与约束

给你一个二维整数数组 `items`，其中 `items[i] = [factor<sub>i</sub>, price<sub>i</sub>]` 表示下标为 `i` 的物品。同时给你一个整数 `budget`。

每种物品都有无限个可供购买。你可以购买任意数量的任意物品，但购买物品的总花费最多为 `budget`。

购买物品后，你可以根据以下规则获得免费的物品：

- 购买的每一份物品 `i` <strong>最多</strong>可以让你获得 <strong>一份</strong> 免费的其他物品 `j`。

- 免费物品必须满足 `i != j` 且 `factor<sub>i</sub>` 可以整除 `factor<sub>j</sub>`。

- 对于每个有序对 `(i, j)`，无论你购买了多少个物品 `i`，你从物品 `i` 的购买中 <strong>最多只能一次</strong>免费获得物品 `j`。

- 如果免费物品 `j` 是通过购买不同种类的物品获得的，那么同一种物品 `j` 可以被免费获得多次。

返回你在购买物品花费最多为 `budget` 的前提下，能够获得的 <strong>物品最大总数</strong>，包括购买的物品和免费的物品。

<strong>示例 1：</strong>

<strong>输入：</strong> items = [[1,6],[2,4],[3,5]], budget = 19

<strong>输出：</strong> 5

<strong>解释：</strong>

- 你可以购买 2 个物品 0 和 1 个物品 1，总花费为 `2 * 6 + 4 = 16`，不超过 `budget = 19`。

- 购买的其中 1 个物品 0 可以免费获得 1 个物品 1，因为 `factor<sub>0</sub>= 1` 可以整除 `factor<sub>1</sub>= 2`。

- 购买的另一个物品 0 可以免费获得 1 个物品 2，因为 `factor<sub>0</sub>= 1` 可以整除 `factor<sub>2</sub>= 3`。

- 你最终拥有 3 个购买的物品和 2 个免费物品，总共 5 个物品。

<strong>示例 2：</strong>

<strong>输入：</strong> items = [[2,8],[1,10],[6,6],[4,12],[5,20],[5,17]], budget = 35

<strong>输出：</strong> 7

<strong>解释：</strong>

- 你可以购买 2 个物品 0、1 个物品 1 以及 1 个物品 2，总花费为 `2 * 8 + 10 + 6 = 32`，不超过 `budget = 35`。

- 购买的其中 1 个物品 0 可以免费获得 1 个物品 2，因为 `factor<sub>0</sub>= 2` 可以整除 `factor<sub>2</sub>= 6`。

- 购买的另一个物品 0 可以免费获得 1 个物品 3，因为 `factor<sub>0</sub>= 2` 可以整除 `factor<sub>3</sub>= 4`。

- 购买的 1 个物品 1 可以免费获得 1 个物品 2，因为 `factor<sub>1</sub>= 1` 可以整除 `factor<sub>2</sub>= 6`。

- 购买物品 2 没有获得免费物品，因为 `factor<sub>2</sub>= 6` 不能整除任何其他物品的 factor。

- 你最终拥有 4 个购买的物品和 3 个免费物品，总共 7 个物品。

<strong>提示：</strong>

- `1 <= items.length <= 10⁵`

- `items[i] = [factor<sub>i</sub>, price<sub>i</sub>]`

- `1 <= factor<sub>i</sub><= items.length`

- `1 <= price<sub>i</sub><= 10⁹`

- `1 <= budget <= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**购买最多物品数目 II**。它被标记为「贪心、数组、排序、堆」，难度为「中等」。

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
from typing import List

class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)
        cnt = [0] * (n + 2)
        for f, _ in items:
            cnt[f] += 1
        mult = [0] * (n + 2)
        for f in range(1, n + 1):
            s = 0
            for k in range(f, n + 1, f):
                s += cnt[k]
            mult[f] = s

        m = min(p for _, p in items)
        limit = 2 * m

        arr = sorted((p, mult[f] - 1) for f, p in items if p < limit)
        ans = 0
        rem = budget
        for p, c in arr:
            if c <= 0:
                continue
            if rem < p:
                break
            t = rem // p
            if t > c:
                t = c
            ans += 2 * t
            rem -= t * p
            if t < c:
                break
        ans += rem // m
        return ans

s=Solution()
print(s.maximumSaleItems([[1,6],[2,4],[3,5]],19))
print(s.maximumSaleItems([[2,8],[1,10],[6,6],[4,12],[5,20],[5,17]],35))

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 7 行：`for f, _ in items:` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 35 行 `return ans` |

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
    A["读题：购买最多物品数目 II"] --> B["抽象：堆与有序集合"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **堆与有序集合** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

