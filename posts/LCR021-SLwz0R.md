---
title: "LCR 021. 删除链表的倒数第 N 个结点"
problem_id: "LCR 021"
slug: "SLwz0R"
difficulty: "中等"
category: "链表与指针"
tags: ["链表", "双指针"]
language: "Python 3"
source: "https://leetcode.cn/problems/SLwz0R/"
generated: "2026-12-04"
---

# LCR 021. 删除链表的倒数第 N 个结点

> **难度**：中等　**主题**：链表 · 双指针　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/SLwz0R/)

## 一、题意与约束

给定一个链表，删除链表的倒数第 `n`<em></em>个结点，并且返回链表的头结点。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2020/10/03/remove_ex1.jpg)

```
输入：head = [1,2,3,4,5], n = 2
输出：[1,2,3,5]
```

<strong>示例 2：</strong>

```
输入：head = [1], n = 1
输出：[]
```

<strong>示例 3：</strong>

```
输入：head = [1,2], n = 1
输出：[1]
```

<strong>提示：</strong>

- 链表中结点的数目为 `sz`

- `1 <= sz <= 30`

- `0 <= Node.val <= 100`

- `1 <= n <= sz`

<strong>进阶：</strong>能尝试使用一趟扫描实现吗？

注意：本题与主站 19 题相同： [https://leetcode.cn/problems/remove-nth-node-from-end-of-list/](https://leetcode.cn/problems/remove-nth-node-from-end-of-list/)

## 二、思考过程

先抓住题目的对象与目标：**删除链表的倒数第 N 个结点**。它被标记为「链表、双指针」，难度为「中等」。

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
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: ListNode, n: int) -> ListNode:
        dummy = ListNode(0, head)
        fast = slow = dummy
        for _ in range(n):
            fast = fast.next
        while fast.next:
            fast = fast.next
            slow = slow.next
        slow.next = slow.next.next
        return dummy.next

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 1 行：`# Definition for singly-linked list.` |
| 分支 | 0 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 17 行 `return dummy.next` |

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
    A["读题：删除链表的倒数第 N 个结点"] --> B["抽象：链表与指针"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **链表与指针** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

