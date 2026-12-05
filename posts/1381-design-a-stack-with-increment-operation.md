---
title: "1381. 设计一个支持增量操作的栈"
problem_id: "1381"
slug: "design-a-stack-with-increment-operation"
difficulty: "中等"
category: "堆与有序集合"
tags: ["栈", "设计", "数组"]
language: "Python 3"
source: "https://leetcode.cn/problems/design-a-stack-with-increment-operation/"
generated: "2026-12-05"
---

# 1381. 设计一个支持增量操作的栈

> **难度**：中等　**主题**：栈 · 设计 · 数组　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/design-a-stack-with-increment-operation/)

## 一、题意与约束

请你设计一个支持对其元素进行增量操作的栈。

实现自定义栈类 `CustomStack` ：

- `CustomStack(int maxSize)`：用 `maxSize` 初始化对象，`maxSize` 是栈中最多能容纳的元素数量。

- `void push(int x)`：如果栈还未增长到 `maxSize` ，就将 `x` 添加到栈顶。

- `int pop()`：弹出栈顶元素，并返回栈顶的值，或栈为空时返回 <strong>-1</strong> 。

- `void inc(int k, int val)`：栈底的 `k` 个元素的值都增加 `val` 。如果栈中元素总数小于 `k` ，则栈中的所有元素都增加 `val` 。

<strong>示例：</strong>

```
输入：
["CustomStack","push","push","pop","push","push","push","increment","increment","pop","pop","pop","pop"]
[[3],[1],[2],[],[2],[3],[4],[5,100],[2,100],[],[],[],[]]
输出：
[null,null,null,2,null,null,null,null,null,103,202,201,-1]
解释：
CustomStack stk = new CustomStack(3); // 栈是空的 []
stk.push(1); // 栈变为 [1]
stk.push(2); // 栈变为 [1, 2]
stk.pop(); // 返回 2 --> 返回栈顶值 2，栈变为 [1]
stk.push(2); // 栈变为 [1, 2]
stk.push(3); // 栈变为 [1, 2, 3]
stk.push(4); // 栈仍然是 [1, 2, 3]，不能添加其他元素使栈大小变为 4
stk.increment(5, 100); // 栈变为 [101, 102, 103]
stk.increment(2, 100); // 栈变为 [201, 202, 103]
stk.pop(); // 返回 103 --> 返回栈顶值 103，栈变为 [201, 202]
stk.pop(); // 返回 202 --> 返回栈顶值 202，栈变为 [201]
stk.pop(); // 返回 201 --> 返回栈顶值 201，栈变为 []
stk.pop(); // 返回 -1 --> 栈为空，返回 -1
```

<strong>提示：</strong>

- `1 <= maxSize, x, k <= 1000`

- `0 <= val <= 100`

- 每种方法 `increment`，`push` 以及 `pop` 分别最多调用 `1000` 次

## 二、思考过程

先抓住题目的对象与目标：**设计一个支持增量操作的栈**。它被标记为「栈、设计、数组」，难度为「中等」。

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
class CustomStack:
    def __init__(self, maxSize):
        self.max = maxSize
        self.st = []

    def push(self, x):
        if len(self.st) < self.max:
            self.st.append(x)

    def pop(self):
        if not self.st:
            return -1
        return self.st.pop()

    def increment(self, k, val):
        for i in range(min(k, len(self.st))):
            self.st[i] += val

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 16 行：`for i in range(min(k, len(self.st))):` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 12 行 `return -1`；第 13 行 `return self.st.pop()` |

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
    A["读题：设计一个支持增量操作的栈"] --> B["抽象：堆与有序集合"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **堆与有序集合** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

