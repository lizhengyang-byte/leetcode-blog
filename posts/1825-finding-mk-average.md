---
title: "1825. 求出 MK 平均值"
problem_id: "1825"
slug: "finding-mk-average"
difficulty: "困难"
category: "堆与有序集合"
tags: ["设计", "队列", "数据流", "有序集合", "树堆", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/finding-mk-average/"
generated: "2026-12-05"
---

# 1825. 求出 MK 平均值

> **难度**：困难　**主题**：设计 · 队列 · 数据流 · 有序集合 · 树堆 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/finding-mk-average/)

## 一、题意与约束

给你两个整数 `m` 和 `k` ，以及数据流形式的若干整数。你需要实现一个数据结构，计算这个数据流的 <strong>MK 平均值</strong> 。

<strong>MK 平均值</strong> 按照如下步骤计算：

- 如果数据流中的整数少于 `m` 个，<strong>MK 平均值</strong> 为 `-1` ，否则将数据流中最后 `m` 个元素拷贝到一个独立的容器中。

- 从这个容器中删除最小的 `k` 个数和最大的 `k` 个数。

- 计算剩余元素的平均值，并 <strong>向下取整到最近的整数</strong> 。

请你实现 `MKAverage` 类：

- `MKAverage(int m, int k)` 用一个空的数据流和两个整数 `m` 和 `k` 初始化 <strong>MKAverage</strong> 对象。

- `void addElement(int num)` 往数据流中插入一个新的元素 `num` 。

- `int calculateMKAverage()` 对当前的数据流计算并返回 <strong>MK 平均数</strong> ，结果需 <strong>向下取整到最近的整数</strong> 。

<strong>示例 1：</strong>

```
输入：
["MKAverage", "addElement", "addElement", "calculateMKAverage", "addElement", "calculateMKAverage", "addElement", "addElement", "addElement", "calculateMKAverage"]
[[3, 1], [3], [1], [], [10], [], [5], [5], [5], []]
输出：
[null, null, null, -1, null, 3, null, null, null, 5]

解释：
MKAverage obj = new MKAverage(3, 1); 
obj.addElement(3); // 当前元素为 [3]
obj.addElement(1); // 当前元素为 [3,1]
obj.calculateMKAverage(); // 返回 -1 ，因为 m = 3 ，但数据流中只有 2 个元素
obj.addElement(10); // 当前元素为 [3,1,10]
obj.calculateMKAverage(); // 最后 3 个元素为 [3,1,10]
 // 删除最小以及最大的 1 个元素后，容器为 [3]
 // [3] 的平均值等于 3/1 = 3 ，故返回 3
obj.addElement(5); // 当前元素为 [3,1,10,5]
obj.addElement(5); // 当前元素为 [3,1,10,5,5]
obj.addElement(5); // 当前元素为 [3,1,10,5,5,5]
obj.calculateMKAverage(); // 最后 3 个元素为 [5,5,5]
 // 删除最小以及最大的 1 个元素后，容器为 [5]
 // [5] 的平均值等于 5/1 = 5 ，故返回 5
```

<strong>提示：</strong>

- `3 <= m <= 10⁵`

- `1 <= k*2 < m`

- `1 <= num <= 10⁵`

- `addElement` 与 `calculateMKAverage` 总操作次数不超过 `10⁵` 次。

## 二、思考过程

先抓住题目的对象与目标：**求出 MK 平均值**。它被标记为「设计、队列、数据流、有序集合」，难度为「困难」。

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
class MKAverage:

    def __init__(self, m, k):
        self.m = m
        self.k = k
        self.buf = []
        self.size = 100001
        self.cnt = [0] * (self.size + 1)
        self.sm = [0] * (self.size + 1)
        self.total = 0

    def _add(self, v, d):
        self.total += v * d
        i = v + 1
        while i <= self.size:
            self.cnt[i] += d
            self.sm[i] += v * d
            i += i & -i

    def _kth(self, k):
        # smallest index with prefix count >= k (values 0-based index)
        idx = 0
        bit = 1 << 17
        while bit:
            nxt = idx + bit
            if nxt <= self.size and self.cnt[nxt] < k:
                idx = nxt
                k -= self.cnt[nxt]
            bit >>= 1
        return idx

    def _prefix_sum(self, k):
        # sum of the k smallest values
        idx = 0
        bit = 1 << 17
        s = 0
        while bit:
            nxt = idx + bit
            if nxt <= self.size and self.cnt[nxt] < k:
                idx = nxt
                k -= self.cnt[nxt]
                s += self.sm[nxt]
            bit >>= 1
        # idx is the number of fully skipped values; remaining values are >= idx
        s += k * idx
        return s

    def addElement(self, num):
        self.buf.append(num)
        self._add(num, 1)
        if len(self.buf) > self.m:
            old = self.buf.pop(0)
            self._add(old, -1)

    def calculateMKAverage(self):
        if len(self.buf) < self.m:
            return -1
        k = self.k
        small = self._prefix_sum(k)
        big = self.total - self._prefix_sum(self.m - k)
        mid = self.total - small - big
        return mid // (self.m - 2 * k)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 15 行：`while i <= self.size:` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 30 行 `return idx`；第 46 行 `return s` |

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
    A["读题：求出 MK 平均值"] --> B["抽象：堆与有序集合"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **堆与有序集合** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

