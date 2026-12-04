---
title: "1206. 设计跳表"
problem_id: "1206"
slug: "design-skiplist"
difficulty: "困难"
category: "链表与指针"
tags: ["设计", "链表"]
language: "Python 3"
source: "https://leetcode.cn/problems/design-skiplist/"
generated: "2026-12-04"
---

# 1206. 设计跳表

> **难度**：困难　**主题**：设计 · 链表　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/design-skiplist/)

## 一、题意与约束

不使用任何库函数，设计一个 <strong>跳表</strong> 。

<strong>跳表</strong> 是在 `O(log(n))` 时间内完成增加、删除、搜索操作的数据结构。跳表相比于树堆与红黑树，其功能与性能相当，并且跳表的代码长度相较下更短，其设计思想与链表相似。

例如，一个跳表包含 `[30, 40, 50, 60, 70, 90]` ，然后增加 `80`、`45` 到跳表中，以下图的方式操作：

![题面示意图](https://pic.leetcode.cn/1702370216-mKQcTt-1506_skiplist.gif)

跳表中有很多层，每一层是一个短的链表。在第一层的作用下，增加、删除和搜索操作的时间复杂度不超过 `O(n)`。跳表的每一个操作的平均时间复杂度是 `O(log(n))`，空间复杂度是 `O(n)`。

了解更多 : [https://oi-wiki.org/ds/skiplist/](https://oi-wiki.org/ds/skiplist/)

在本题中，你的设计应该要包含这些函数：

- `bool search(int target)` : 返回target是否存在于跳表中。

- `void add(int num)`: 插入一个元素到跳表。

- `bool erase(int num)`: 在跳表中删除一个值，如果 `num` 不存在，直接返回false. 如果存在多个 `num` ，删除其中任意一个即可。

注意，跳表中可能存在多个相同的值，你的代码需要处理这种情况。

<strong>示例 1:</strong>

```
输入
["Skiplist", "add", "add", "add", "search", "add", "search", "erase", "erase", "search"]
[[], [1], [2], [3], [0], [4], [1], [0], [1], [1]]
输出
[null, null, null, null, false, null, true, false, true, false]

解释
Skiplist skiplist = new Skiplist();
skiplist.add(1);
skiplist.add(2);
skiplist.add(3);
skiplist.search(0); // 返回 false
skiplist.add(4);
skiplist.search(1); // 返回 true
skiplist.erase(0); // 返回 false，0 不在跳表中
skiplist.erase(1); // 返回 true
skiplist.search(1); // 返回 false，1 已被擦除
```

<strong>提示:</strong>

- `0 <= num, target <= 2 * 10⁴`

- 调用`search`, `add`, `erase`操作次数不大于 `5 * 10⁴`

## 二、思考过程

先抓住题目的对象与目标：**设计跳表**。它被标记为「设计、链表」，难度为「困难」。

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
import random
class Skiplist:
    def __init__(self):
        self.MAXL = 16
        self.sent = [-1, [None] * self.MAXL]
        self.lvl = 1
    def search(self, target: int) -> bool:
        x = self.sent
        for i in range(self.lvl - 1, -1, -1):
            while x[1][i] is not None and x[1][i][0] < target:
                x = x[1][i]
            if x[1][i] is not None and x[1][i][0] == target:
                return True
        return False
    def add(self, num: int) -> None:
        preds = [self.sent] * self.MAXL
        x = self.sent
        for i in range(self.lvl - 1, -1, -1):
            while x[1][i] is not None and x[1][i][0] < num:
                x = x[1][i]
            preds[i] = x
        lvl = 1
        while random.random() < 0.5 and lvl < self.MAXL:
            lvl += 1
        node = [num, [None] * lvl]
        for i in range(lvl):
            node[1][i] = preds[i][1][i]
            preds[i][1][i] = node
        if lvl > self.lvl:
            self.lvl = lvl
    def erase(self, num: int) -> bool:
        preds = [self.sent] * self.MAXL
        x = self.sent
        for i in range(self.lvl - 1, -1, -1):
            while x[1][i] is not None and x[1][i][0] < num:
                x = x[1][i]
            preds[i] = x
        tgt = preds[0][1][0]
        if tgt is None or tgt[0] != num:
            return False
        for i in range(len(tgt[1])):
            if preds[i][1][i] is tgt:
                preds[i][1][i] = tgt[1][i]
        return True

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 9 处循环；首个循环在第 9 行：`for i in range(self.lvl - 1, -1, -1):` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 13 行 `return True`；第 14 行 `return False` |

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
    A["读题：设计跳表"] --> B["抽象：链表与指针"]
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
