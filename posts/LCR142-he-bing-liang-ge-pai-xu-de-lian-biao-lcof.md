---
title: "LCR 142. 训练计划 IV"
problem_id: "LCR 142"
slug: "he-bing-liang-ge-pai-xu-de-lian-biao-lcof"
difficulty: "简单"
category: "链表与指针"
tags: ["递归", "链表"]
language: "Python 3"
source: "https://leetcode.cn/problems/he-bing-liang-ge-pai-xu-de-lian-biao-lcof/"
generated: "2026-12-04"
---

# LCR 142. 训练计划 IV

> **难度**：简单　**主题**：递归 · 链表　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/he-bing-liang-ge-pai-xu-de-lian-biao-lcof/)

## 一、题意与约束

给定两个以 <strong>有序链表</strong> 形式记录的训练计划 `l1`、`l2`，分别记录了两套核心肌群训练项目编号，请合并这两个训练计划，按训练项目编号 <strong>升序</strong> 记录于链表并返回。

<strong>注意</strong>：新链表是通过拼接给定的两个链表的所有节点组成的。

<strong>示例 1：</strong>

```
输入：l1 = [1,2,4], l2 = [1,3,4]
输出：[1,1,2,3,4,4]
```

<strong>示例 2：</strong>

```
输入：l1 = [], l2 = []
输出：[]
```

<strong>示例 3：</strong>

```
输入：l1 = [], l2 = [0]
输出：[0]
```

<strong>提示：</strong>

`0 <= 链表长度 <= 1000`

注意：本题与主站 21 题相同：[https://leetcode.cn/problems/merge-two-sorted-lists/](https://leetcode.cn/problems/merge-two-sorted-lists/)

## 二、思考过程

先抓住题目的对象与目标：**训练计划 IV**。它被标记为「递归、链表」，难度为「简单」。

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
class Solution:
    def trainningPlan(self, l1, l2):
        dummy = ListNode()
        cur = dummy
        while l1 and l2:
            if l1.val <= l2.val:
                cur.next = l1; l1 = l1.next
            else:
                cur.next = l2; l2 = l2.next
            cur = cur.next
        cur.next = l1 or l2
        return dummy.next

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 5 行：`while l1 and l2:` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 12 行 `return dummy.next` |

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
    A["读题：训练计划 IV"] --> B["抽象：链表与指针"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **链表与指针** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

