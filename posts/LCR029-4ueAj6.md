---
title: "LCR 029. 循环有序列表的插入"
problem_id: "LCR 029"
slug: "4ueAj6"
difficulty: "中等"
category: "链表与指针"
tags: ["链表"]
language: "Python 3"
source: "https://leetcode.cn/problems/4ueAj6/"
generated: "2026-12-04"
---

# LCR 029. 循环有序列表的插入

> **难度**：中等　**主题**：链表　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/4ueAj6/)

## 一、题意与约束

给定<strong>循环单调非递减列表</strong>中的一个点，写一个函数向这个列表中插入一个新元素 `insertVal` ，使这个列表仍然是循环升序的。

给定的可以是这个列表中任意一个顶点的指针，并不一定是这个列表中最小元素的指针。

如果有多个满足条件的插入位置，可以选择任意一个位置插入新的值，插入后整个列表仍然保持有序。

如果列表为空（给定的节点是 `null`），需要创建一个循环有序列表并返回这个节点。否则。请返回原先给定的节点。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2019/01/19/example_1_before_65p.jpg)

```
输入：head = [3,4,1], insertVal = 2
输出：[3,4,1,2]
解释：在上图中，有一个包含三个元素的循环有序列表，你获得值为 3 的节点的指针，我们需要向表中插入元素 2 。新插入的节点应该在 1 和 3 之间，插入之后，整个列表如上图所示，最后返回节点 3 。
```

<strong>示例 2：</strong>

```
输入：head = [], insertVal = 1
输出：[1]
解释：列表为空（给定的节点是 null），创建一个循环有序列表并返回这个节点。
```

<strong>示例 3：</strong>

```
输入：head = [1], insertVal = 0
输出：[1,0]
```

<strong>提示：</strong>

- `0 <= Number of Nodes <= 5 * 10^4`

- `-10^6 <= Node.val <= 10^6`

- `-10^6 <= insertVal <= 10^6`

注意：本题与主站 708 题相同： [https://leetcode.cn/problems/insert-into-a-sorted-circular-linked-list/](https://leetcode.cn/problems/insert-into-a-sorted-circular-linked-list/)

## 二、思考过程

先抓住题目的对象与目标：**循环有序列表的插入**。它被标记为「链表」，难度为「中等」。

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
# Definition for a Node.
# class Node:
#     def __init__(self, val=None, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def insert(self, head: 'Node', insertVal: int) -> 'Node':
        if not head:
            node = Node(insertVal)
            node.next = node
            return node
        cur = head
        while True:
            if cur.val <= insertVal <= cur.next.val:
                break
            if cur.val > cur.next.val and (insertVal >= cur.val or insertVal <= cur.next.val):
                break
            if cur.next is head:
                break
            cur = cur.next
        node = Node(insertVal)
        node.next = cur.next
        cur.next = node
        return head

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 1 行：`# Definition for a Node.` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 12 行 `return node`；第 25 行 `return head` |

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
    A["读题：循环有序列表的插入"] --> B["抽象：链表与指针"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **链表与指针** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。


## 十二、深读：从会写到写对

这道题适合作为 **链表与指针** 的迁移训练。深读要画“改链前 / 改链后”的指针图。任何一次 `next` 赋值前，必须确认后继已被保存；虚拟头节点把“删除头节点”变成普通删除。快慢指针的正确性来自速度差，环检测则是追及问题的离散版本。

把当前解法拆成三层：

1. **表示层**：输入被压缩成什么状态？状态必须足够小，且能区分不同答案。
2. **转移层**：每一步只改变常数个状态；若一次改变太多，说明状态定义还不够抽象。
3. **证明层**：用「初始成立 → 转移保持 → 终止给出答案」三段式检查，而不是只靠样例。

进一步追问：如果数据规模扩大十倍，当前最昂贵的操作是什么？能否用预处理、单调性、空间换时间或在线维护把它压掉？把答案写进代码注释，下一篇同类题就能直接复用这套骨架。
