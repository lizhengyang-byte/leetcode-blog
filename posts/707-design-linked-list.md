---
title: "707. 设计链表"
problem_id: "707"
slug: "design-linked-list"
difficulty: "中等"
category: "链表与指针"
tags: ["设计", "链表"]
language: "Python 3"
source: "https://leetcode.cn/problems/design-linked-list/"
generated: "2026-12-05"
---

# 707. 设计链表

> **难度**：中等　**主题**：设计 · 链表　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/design-linked-list/)

## 一、题意与约束

你可以选择使用单链表或者双链表，设计并实现自己的链表。

单链表中的节点应该具备两个属性：`val` 和 `next` 。`val` 是当前节点的值，`next` 是指向下一个节点的指针/引用。

如果是双向链表，则还需要属性 `prev` 以指示链表中的上一个节点。假设链表中的所有节点下标从 <strong>0</strong> 开始。

实现 `MyLinkedList` 类：

- `MyLinkedList()` 初始化 `MyLinkedList` 对象。

- `int get(int index)` 获取链表中下标为 `index` 的节点的值。如果下标无效，则返回 `-1` 。

- `void addAtHead(int val)` 将一个值为 `val` 的节点插入到链表中第一个元素之前。在插入完成后，新节点会成为链表的第一个节点。

- `void addAtTail(int val)` 将一个值为 `val` 的节点追加到链表中作为链表的最后一个元素。

- `void addAtIndex(int index, int val)` 将一个值为 `val` 的节点插入到链表中下标为 `index` 的节点之前。如果 `index` 等于链表的长度，那么该节点会被追加到链表的末尾。如果 `index` 比长度更大，该节点将 <strong>不会插入</strong> 到链表中。

- `void deleteAtIndex(int index)` 如果下标有效，则删除链表中下标为 `index` 的节点。

<strong>示例：</strong>

```
输入
["MyLinkedList", "addAtHead", "addAtTail", "addAtIndex", "get", "deleteAtIndex", "get"]
[[], [1], [3], [1, 2], [1], [1], [1]]
输出
[null, null, null, null, 2, null, 3]

解释
MyLinkedList myLinkedList = new MyLinkedList();
myLinkedList.addAtHead(1);
myLinkedList.addAtTail(3);
myLinkedList.addAtIndex(1, 2); // 链表变为 1->2->3
myLinkedList.get(1); // 返回 2
myLinkedList.deleteAtIndex(1); // 现在，链表变为 1->3
myLinkedList.get(1); // 返回 3
```

<strong>提示：</strong>

- `0 <= index, val <= 1000`

- 请不要使用内置的 LinkedList 库。

- 调用 `get`、`addAtHead`、`addAtTail`、`addAtIndex` 和 `deleteAtIndex` 的次数不超过 `2000` 。

## 二、思考过程

先抓住题目的对象与目标：**设计链表**。它被标记为「设计、链表」，难度为「中等」。

第一层思考：链表不能随机访问，必须依靠指针顺序推进。虚拟头节点、快慢指针和局部反转是三类最常用的不变量操作。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **链表与指针**。形式化建模如下：

链表节点为 $node=(val,next)$。虚拟头节点 $dummy\to head$ 把“删除头节点”和“删除中间节点”统一为同一转移。快慢指针满足
$$v_{fast}=2v_{slow},$$
相遇即说明存在环或找到了中点。

![链表与指针结构示意图](../assets/diagrams/linked-list.svg)

*图：指针改链：先保存后继，再改指向。*

## 四、算法设计

1. 建立虚拟头或快慢指针
2. 按指针推进
3. 局部改链
4. 返回新头

## 五、代码实现

```python3
class MyLinkedList:

    def __init__(self):
        self.head = None
        self.size = 0

    def get(self, index: int) -> int:
        if index < 0 or index >= self.size:
            return -1
        p = self.head
        for _ in range(index):
            p = p[1]
        return p[0]

    def addAtHead(self, val: int) -> None:
        self.head = [val, self.head]
        self.size += 1

    def addAtTail(self, val: int) -> None:
        node = self.head
        if not node:
            self.head = [val, None]
        else:
            while node[1]:
                node = node[1]
            node[1] = [val, None]
        self.size += 1

    def addAtIndex(self, index: int, val: int) -> None:
        if index < 0:
            index = 0
        if index > self.size:
            return
        if index == 0:
            self.addAtHead(val)
            return
        p = self.head
        for _ in range(index-1):
            p = p[1]
        p[1] = [val, p[1]]
        self.size += 1

    def deleteAtIndex(self, index: int) -> None:
        if index < 0 or index >= self.size:
            return
        if index == 0:
            self.head = self.head[1]
        else:
            p = self.head
            for _ in range(index-1):
                p = p[1]
            p[1] = p[1][1]
        self.size -= 1

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 11 行：`for _ in range(index):` |
| 分支 | 9 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 9 行 `return -1`；第 13 行 `return p[0]` |

代码的骨架是“维护 链表与指针 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

虚拟头节点保持前驱引用；局部反转逐个改 `next`，反转段与未反转段始终由两个指针分隔。

## 八、复杂度分析

- **时间**：O(n)（指针单向前进）
- **空间**：O(1)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 空链表
- 删除头节点
- 成环导致死循环

## 十、算法地图

```mermaid
flowchart LR
    A["读题：设计链表"] --> B["抽象：链表与指针"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **链表与指针** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

