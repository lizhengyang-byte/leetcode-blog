---
title: "641. 设计循环双端队列"
problem_id: "641"
slug: "design-circular-deque"
difficulty: "中等"
category: "堆与有序集合"
tags: ["设计", "队列", "数组", "链表"]
language: "Python 3"
source: "https://leetcode.cn/problems/design-circular-deque/"
generated: "2026-12-05"
---

# 641. 设计循环双端队列

> **难度**：中等　**主题**：设计 · 队列 · 数组 · 链表　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/design-circular-deque/)

## 一、题意与约束

设计实现双端队列。

实现 `MyCircularDeque` 类:

- `MyCircularDeque(int k)` ：构造函数,双端队列最大为 `k` 。

- `boolean insertFront()`：将一个元素添加到双端队列头部。 如果操作成功返回 `true` ，否则返回 `false` 。

- `boolean insertLast()` ：将一个元素添加到双端队列尾部。如果操作成功返回 `true` ，否则返回 `false` 。

- `boolean deleteFront()` ：从双端队列头部删除一个元素。 如果操作成功返回 `true` ，否则返回 `false` 。

- `boolean deleteLast()` ：从双端队列尾部删除一个元素。如果操作成功返回 `true` ，否则返回 `false` 。

- `int getFront()` )：从双端队列头部获得一个元素。如果双端队列为空，返回 `-1` 。

- `int getRear()` ：获得双端队列的最后一个元素。 如果双端队列为空，返回 `-1` 。

- `boolean isEmpty()` ：若双端队列为空，则返回 `true` ，否则返回 `false` 。

- `boolean isFull()` ：若双端队列满了，则返回 `true` ，否则返回 `false` 。

<strong>示例 1：</strong>

```
输入
["MyCircularDeque", "insertLast", "insertLast", "insertFront", "insertFront", "getRear", "isFull", "deleteLast", "insertFront", "getFront"]
[[3], [1], [2], [3], [4], [], [], [], [4], []]
输出
[null, true, true, true, false, 2, true, true, true, 4]

解释
MyCircularDeque circularDeque = new MycircularDeque(3); // 设置容量大小为3
circularDeque.insertLast(1); // 返回 true
circularDeque.insertLast(2); // 返回 true
circularDeque.insertFront(3); // 返回 true
circularDeque.insertFront(4); // 已经满了，返回 false
circularDeque.getRear(); // 返回 2
circularDeque.isFull(); // 返回 true
circularDeque.deleteLast(); // 返回 true
circularDeque.insertFront(4); // 返回 true
circularDeque.getFront(); // 返回 4

```

<strong>提示：</strong>

- `1 <= k <= 1000`

- `0 <= value <= 1000`

- `insertFront`, `insertLast`, `deleteFront`, `deleteLast`, `getFront`, `getRear`, `isEmpty`, `isFull` 调用次数不大于 `2000` 次

## 二、思考过程

先抓住题目的对象与目标：**设计循环双端队列**。它被标记为「设计、队列、数组、链表」，难度为「中等」。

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
class MyCircularDeque:

    def __init__(self, k: int):
        self.q = [0]*k
        self.k = k
        self.head = 0
        self.cnt = 0

    def insertFront(self, value: int) -> bool:
        if self.cnt == self.k:
            return False
        self.head = (self.head - 1) % self.k
        self.q[self.head] = value
        self.cnt += 1
        return True

    def insertLast(self, value: int) -> bool:
        if self.cnt == self.k:
            return False
        self.q[(self.head + self.cnt) % self.k] = value
        self.cnt += 1
        return True

    def deleteFront(self) -> bool:
        if self.cnt == 0:
            return False
        self.head = (self.head + 1) % self.k
        self.cnt -= 1
        return True

    def deleteLast(self) -> bool:
        if self.cnt == 0:
            return False
        self.cnt -= 1
        return True

    def getFront(self) -> int:
        return -1 if self.cnt == 0 else self.q[self.head]

    def getRear(self) -> int:
        return -1 if self.cnt == 0 else self.q[(self.head + self.cnt - 1) % self.k]

    def isEmpty(self) -> bool:
        return self.cnt == 0

    def isFull(self) -> bool:
        return self.cnt == self.k

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 没有显式循环，逻辑由常数次分支或库函数完成 |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 11 行 `return False`；第 15 行 `return True` |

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
    A["读题：设计循环双端队列"] --> B["抽象：堆与有序集合"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **堆与有序集合** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

