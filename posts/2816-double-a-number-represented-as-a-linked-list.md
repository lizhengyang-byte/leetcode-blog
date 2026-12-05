---
title: "2816. 翻倍以链表形式表示的数字"
problem_id: "2816"
slug: "double-a-number-represented-as-a-linked-list"
difficulty: "中等"
category: "堆与有序集合"
tags: ["栈", "链表", "数学"]
language: "Python 3"
source: "https://leetcode.cn/problems/double-a-number-represented-as-a-linked-list/"
generated: "2026-12-05"
---

# 2816. 翻倍以链表形式表示的数字

> **难度**：中等　**主题**：栈 · 链表 · 数学　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/double-a-number-represented-as-a-linked-list/)

## 一、题意与约束

给你一个 <strong>非空</strong> 链表的头节点 `head` ，表示一个不含前导零的非负数整数。

将链表 <strong>翻倍</strong> 后，返回头节点<em></em>`head`<em></em>。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2023/05/28/example.png)

```
输入：head = [1,8,9]
输出：[3,7,8]
解释：上图中给出的链表，表示数字 189 。返回的链表表示数字 189 * 2 = 378 。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2023/05/28/example2.png)

```
输入：head = [9,9,9]
输出：[1,9,9,8]
解释：上图中给出的链表，表示数字 999 。返回的链表表示数字 999 * 2 = 1998 。
```

<strong>提示：</strong>

- 链表中节点的数目在范围 `[1, 10⁴]` 内

- `0 <= Node.val <= 9`

- 生成的输入满足：链表表示一个不含前导零的数字，除了数字 `0` 本身。

## 二、思考过程

先抓住题目的对象与目标：**翻倍以链表形式表示的数字**。它被标记为「栈、链表、数学」，难度为「中等」。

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
    def doubleIt(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        cur = head
        while cur:
            nxt = cur.next
            cur.next = prev
            prev = cur
            cur = nxt
        carry = 0
        cur = prev
        tail = None
        while cur:
            v = cur.val * 2 + carry
            cur.val = v % 10
            carry = v // 10
            nxt = cur.next
            cur.next = tail
            tail = cur
            cur = nxt
        if carry:
            node = ListNode(carry)
            node.next = tail
            tail = node
        return tail

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 5 行：`while cur:` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 25 行 `return tail` |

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
    A["读题：翻倍以链表形式表示的数字"] --> B["抽象：堆与有序集合"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **堆与有序集合** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

