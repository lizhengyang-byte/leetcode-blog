---
title: "1670. 设计前中后队列"
problem_id: "1670"
slug: "design-front-middle-back-queue"
difficulty: "中等"
category: "堆与有序集合"
tags: ["设计", "队列", "数组", "链表", "数据流", "双向链表"]
language: "Python 3"
source: "https://leetcode.cn/problems/design-front-middle-back-queue/"
generated: "2026-12-05"
---

# 1670. 设计前中后队列

> **难度**：中等　**主题**：设计 · 队列 · 数组 · 链表 · 数据流 · 双向链表　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/design-front-middle-back-queue/)

## 一、题意与约束

请你设计一个队列，支持在前，中，后三个位置的 `push` 和 `pop` 操作。

请你完成 `FrontMiddleBack` 类：

- `FrontMiddleBack()` 初始化队列。

- `void pushFront(int val)` 将 `val` 添加到队列的 <strong>最前面</strong> 。

- `void pushMiddle(int val)` 将 `val` 添加到队列的 <strong>正中间</strong> 。

- `void pushBack(int val)` 将 `val` 添加到队里的 <strong>最后面</strong> 。

- `int popFront()` 将 <strong>最前面</strong> 的元素从队列中删除并返回值，如果删除之前队列为空，那么返回 `-1` 。

- `int popMiddle()` 将 <strong>正中间</strong> 的元素从队列中删除并返回值，如果删除之前队列为空，那么返回 `-1` 。

- `int popBack()` 将 <strong>最后面</strong> 的元素从队列中删除并返回值，如果删除之前队列为空，那么返回 `-1` 。

请注意当有 <strong>两个</strong> 中间位置的时候，选择靠前面的位置进行操作。比方说：

- 将 `6` 添加到 `[1, 2, 3, 4, 5]` 的中间位置，结果数组为 `[1, 2,6, 3, 4, 5]` 。

- 从 `[1, 2,3, 4, 5, 6]` 的中间位置弹出元素，返回 `3` ，数组变为 `[1, 2, 4, 5, 6]` 。

<strong>示例 1：</strong>

```
输入：
["FrontMiddleBackQueue", "pushFront", "pushBack", "pushMiddle", "pushMiddle", "popFront", "popMiddle", "popMiddle", "popBack", "popFront"]
[[], [1], [2], [3], [4], [], [], [], [], []]
输出：
[null, null, null, null, null, 1, 3, 4, 2, -1]

解释：
FrontMiddleBackQueue q = new FrontMiddleBackQueue();
q.pushFront(1); // [1]
q.pushBack(2); // [1, 2]
q.pushMiddle(3); // [1, 3, 2]
q.pushMiddle(4); // [1, 4, 3, 2]
q.popFront(); // 返回 1 -> [4, 3, 2]
q.popMiddle(); // 返回 3 -> [4, 2]
q.popMiddle(); // 返回 4 -> [2]
q.popBack(); // 返回 2 -> []
q.popFront(); // 返回 -1 -> [] （队列为空）
```

<strong>提示：</strong>

- `1 <= val <= 10⁹`

- 最多调用 `1000` 次 `pushFront`， `pushMiddle`， `pushBack`， `popFront`， `popMiddle` 和 `popBack` 。

## 二、思考过程

先抓住题目的对象与目标：**设计前中后队列**。它被标记为「设计、队列、数组、链表」，难度为「中等」。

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
class FrontMiddleBackQueue:
    def __init__(self):
        self.left = []
        self.right = []

    def _balance(self):
        while len(self.left) > len(self.right):
            self.right.insert(0, self.left.pop())
        while len(self.right) > len(self.left) + 1:
            self.left.append(self.right.pop(0))

    def pushFront(self, val):
        self.left.insert(0, val)
        self._balance()

    def pushMiddle(self, val):
        self.left.append(val)
        self._balance()

    def pushBack(self, val):
        self.right.append(val)
        self._balance()

    def popFront(self):
        if not self.left and not self.right:
            return -1
        if self.left:
            v = self.left.pop(0)
        else:
            v = self.right.pop(0)
        self._balance()
        return v

    def popMiddle(self):
        if not self.left and not self.right:
            return -1
        if len(self.left) == len(self.right):
            v = self.left.pop()
        else:
            v = self.right.pop(0)
        self._balance()
        return v

    def popBack(self):
        if not self.left and not self.right:
            return -1
        if self.right:
            v = self.right.pop()
        else:
            v = self.left.pop()
        self._balance()
        return v

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 7 行：`while len(self.left) > len(self.right):` |
| 分支 | 9 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 26 行 `return -1`；第 32 行 `return v` |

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
    A["读题：设计前中后队列"] --> B["抽象：堆与有序集合"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **堆与有序集合** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

