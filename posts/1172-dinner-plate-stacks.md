---
title: "1172. 餐盘栈"
problem_id: "1172"
slug: "dinner-plate-stacks"
difficulty: "困难"
category: "哈希表"
tags: ["栈", "设计", "哈希表", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/dinner-plate-stacks/"
generated: "2026-12-05"
---

# 1172. 餐盘栈

> **难度**：困难　**主题**：栈 · 设计 · 哈希表 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/dinner-plate-stacks/)

## 一、题意与约束

我们把无限数量 ∞ 的栈排成一行，按从左到右的次序从 0 开始编号。每个栈的的最大容量 `capacity` 都相同。

实现一个叫「餐盘」的类 `DinnerPlates`：

- `DinnerPlates(int capacity)` - 给出栈的最大容量 `capacity`。

- `void push(int val)` - 将给出的正整数 `val` 推入 <strong>从左往右第一个</strong>没有满的栈。

- `int pop()` - 返回 <strong>从右往左第一个</strong>非空栈顶部的值，并将其从栈中删除；如果所有的栈都是空的，请返回 `-1`。

- `int popAtStack(int index)` - 返回编号 `index` 的栈顶部的值，并将其从栈中删除；如果编号 `index` 的栈是空的，请返回 `-1`。

<strong>示例：</strong>

```
输入： 
["DinnerPlates","push","push","push","push","push","popAtStack","push","push","popAtStack","popAtStack","pop","pop","pop","pop","pop"]
[[2],[1],[2],[3],[4],[5],[0],[20],[21],[0],[2],[],[],[],[],[]]
输出：
[null,null,null,null,null,null,2,null,null,20,21,5,4,3,1,-1]

解释：
DinnerPlates D = DinnerPlates(2); // 初始化，栈最大容量 capacity = 2
D.push(1);
D.push(2);
D.push(3);
D.push(4);
D.push(5); // 栈的现状为： 2 4
 1 3 5
 ﹈ ﹈ ﹈
D.popAtStack(0); // 返回 2。栈的现状为： 4
 1 3 5
 ﹈ ﹈ ﹈
D.push(20); // 栈的现状为： 20 4
 1 3 5
 ﹈ ﹈ ﹈
D.push(21); // 栈的现状为： 20 4 21
 1 3 5
 ﹈ ﹈ ﹈
D.popAtStack(0); // 返回 20。栈的现状为： 4 21
 1 3 5
 ﹈ ﹈ ﹈
D.popAtStack(2); // 返回 21。栈的现状为： 4
 1 3 5
 ﹈ ﹈ ﹈ 
D.pop() // 返回 5。栈的现状为： 4
 1 3 
 ﹈ ﹈ 
D.pop() // 返回 4。栈的现状为： 1 3 
 ﹈ ﹈ 
D.pop() // 返回 3。栈的现状为： 1 
 ﹈ 
D.pop() // 返回 1。现在没有栈。
D.pop() // 返回 -1。仍然没有栈。
```

<strong>提示：</strong>

- `1 <= capacity <= 20000`

- `1 <= val <= 20000`

- `0 <= index <= 100000`

- 最多会对 `push`，`pop`，和 `popAtStack` 进行 `200000` 次调用。

## 二、思考过程

先抓住题目的对象与目标：**餐盘栈**。它被标记为「栈、设计、哈希表、堆」，难度为「困难」。

第一层思考：需要频繁回答“这个值出现过吗/出现几次/上次在哪里”。哈希表把查询从线性比较降为期望常数时间，用空间换时间。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **哈希表**。形式化建模如下：

把值域 $U$ 映射到桶数组 $B[0..m-1]$：
$$h:U\to\lbrace 0,\ldots,m-1\rbrace.$$
理想均匀假设下，单次查找的期望代价为 $O(1+\alpha)$，其中 $\alpha=n/m$ 为装载因子。若用链地址法，桶内比较次数服从参数很小的分布。

![哈希表结构示意图](../assets/diagrams/hash.svg)

*图：桶与链地址法：键经哈希进入桶，冲突串成链。*

## 四、算法设计

1. 选择键与值
2. 边扫描边插入/查询
3. 命中时更新答案
4. 处理重复键

## 五、代码实现

```python3
import heapq

class DinnerPlates:
    def __init__(self, capacity):
        self.cap = capacity
        self.stacks = []
        self.heap = []

    def _clean(self):
        while self.heap:
            idx = self.heap[0]
            if idx >= len(self.stacks) or len(self.stacks[idx]) >= self.cap:
                heapq.heappop(self.heap)
            else:
                break

    def push(self, val):
        self._clean()
        if self.heap:
            idx = heapq.heappop(self.heap)
            self.stacks[idx].append(val)
            if len(self.stacks[idx]) < self.cap:
                heapq.heappush(self.heap, idx)
        else:
            self.stacks.append([val])
            if self.cap > 1:
                heapq.heappush(self.heap, len(self.stacks) - 1)

    def pop(self):
        while self.stacks and not self.stacks[-1]:
            self.stacks.pop()
        if not self.stacks:
            return -1
        v = self.stacks[-1].pop()
        if not self.stacks[-1]:
            self.stacks.pop()
        else:
            heapq.heappush(self.heap, len(self.stacks) - 1)
        return v

    def popAtStack(self, index):
        if index >= len(self.stacks) or not self.stacks[index]:
            return -1
        v = self.stacks[index].pop()
        heapq.heappush(self.heap, index)
        return v

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 10 行：`while self.heap:` |
| 分支 | 10 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 堆维护候选顺序 |
| 返回 | 第 33 行 `return -1`；第 39 行 `return v` |

代码的骨架是“维护 哈希表 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

每个键经同一哈希函数落入唯一桶；插入与查询访问同一桶，故能找回全部同键记录。

## 八、复杂度分析

- **时间**：期望 O(n)，最坏 O(n²)（哈希退化时）
- **空间**：O(n)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 键是否存在与键值为 0 的区分
- 重复元素计数
- 哈希冲突与最坏复杂度

## 十、算法地图

```mermaid
flowchart LR
    A["读题：餐盘栈"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

