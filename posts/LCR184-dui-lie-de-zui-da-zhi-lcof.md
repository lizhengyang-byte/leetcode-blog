---
title: "LCR 184. 设计自助结算系统"
problem_id: "LCR 184"
slug: "dui-lie-de-zui-da-zhi-lcof"
difficulty: "中等"
category: "堆与有序集合"
tags: ["设计", "队列", "Monotonic Queue"]
language: "Python 3"
source: "https://leetcode.cn/problems/dui-lie-de-zui-da-zhi-lcof/"
generated: "2026-12-05"
---

# LCR 184. 设计自助结算系统

> **难度**：中等　**主题**：设计 · 队列 · Monotonic Queue　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/dui-lie-de-zui-da-zhi-lcof/)

## 一、题意与约束

请设计一个自助结账系统，该系统需要通过一个队列来模拟顾客通过购物车的结算过程，需要实现的功能有：

- `get_max()`：获取结算商品中的最高价格，如果队列为空，则返回 -1

- `add(value)`：将价格为 `value` 的商品加入待结算商品队列的尾部

- `remove()`：移除第一个待结算的商品价格，如果队列为空，则返回 -1

注意，为保证该系统运转高效性，以上函数的均摊时间复杂度均为 O(1)

<strong>示例 1：</strong>

```
输入: 
["Checkout","add","add","get_max","remove","get_max"]
[[],[4],[7],[],[],[]]

输出: [null,null,null,7,4,7]
```

<strong>示例 2：</strong>

```
输入: 
["Checkout","remove","get_max"]
[[],[],[]]

输出: [null,-1,-1]
```

<strong>提示：</strong>

- `1 <= get_max, add, remove 的总操作数 <= 10000`

- `1 <= value <= 10^5`

## 二、思考过程

先抓住题目的对象与目标：**设计自助结算系统**。它被标记为「设计、队列、Monotonic Queue」，难度为「中等」。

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
from collections import deque

class Checkout:

    def __init__(self):
        self.q = deque()
        self.mx = deque()

    def get_max(self) -> int:
        return self.mx[0] if self.mx else -1

    def add(self, value: int) -> None:
        self.q.append(value)
        while self.mx and self.mx[-1] < value:
            self.mx.pop()
        self.mx.append(value)

    def remove(self) -> int:
        if not self.q:
            return -1
        v = self.q.popleft()
        if self.mx and self.mx[0] == v:
            self.mx.popleft()
        return v

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 14 行：`while self.mx and self.mx[-1] < value:` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 队列控制搜索顺序 |
| 返回 | 第 10 行 `return self.mx[0] if self.mx else -1`；第 20 行 `return -1` |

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
    A["读题：设计自助结算系统"] --> B["抽象：堆与有序集合"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **堆与有序集合** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

