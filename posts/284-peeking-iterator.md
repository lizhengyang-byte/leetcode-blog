---
title: "284. 窥视迭代器"
problem_id: "284"
slug: "peeking-iterator"
difficulty: "中等"
category: "设计"
tags: ["设计", "数组", "迭代器"]
language: "Python 3"
source: "https://leetcode.cn/problems/peeking-iterator/"
generated: "2026-12-05"
---

# 284. 窥视迭代器

> **难度**：中等　**主题**：设计 · 数组 · 迭代器　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/peeking-iterator/)

## 一、题意与约束

请你在设计一个迭代器，在集成现有迭代器拥有的 `hasNext` 和 `next` 操作的基础上，还额外支持 `peek` 操作。

实现 `PeekingIterator` 类：

- `PeekingIterator(Iterator<int> nums)` 使用指定整数迭代器 `nums` 初始化迭代器。

- `int next()` 返回数组中的下一个元素，并将指针移动到下个元素处。

- `bool hasNext()` 如果数组中存在下一个元素，返回 `true` ；否则，返回 `false` 。

- `int peek()` 返回数组中的下一个元素，但 <strong>不</strong> 移动指针。

<strong>注意：</strong>每种语言可能有不同的构造函数和迭代器 `Iterator`，但均支持 `int next()` 和 `boolean hasNext()` 函数。

<strong>示例 1：</strong>

```
输入：
["PeekingIterator", "next", "peek", "next", "next", "hasNext"]
[[[1, 2, 3]], [], [], [], [], []]
输出：
[null, 1, 2, 2, 3, false]

解释：
PeekingIterator peekingIterator = new PeekingIterator([1, 2, 3]); // [1,2,3]
peekingIterator.next(); // 返回 1 ，指针移动到下一个元素 [1,2,3]
peekingIterator.peek(); // 返回 2 ，指针未发生移动 [1,2,3]
peekingIterator.next(); // 返回 2 ，指针移动到下一个元素 [1,2,3]
peekingIterator.next(); // 返回 3 ，指针移动到下一个元素 [1,2,3]
peekingIterator.hasNext(); // 返回 False
```

<strong>提示：</strong>

- `1 <= nums.length <= 1000`

- `1 <= nums[i] <= 1000`

- 对 `next` 和 `peek` 的调用均有效

- `next`、`hasNext` 和 `peek`最多调用 `1000` 次

<strong>进阶：</strong>你将如何拓展你的设计？使之变得通用化，从而适应所有的类型，而不只是整数型？

## 二、思考过程

先抓住题目的对象与目标：**窥视迭代器**。它被标记为「设计、数组、迭代器」，难度为「中等」。

第一层思考：设计题的关键不是单次操作，而是操作序列的均摊代价。用合适的容器维护不变量，保证每个元素最多被移动常数次。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **设计**。形式化建模如下：

均摊分析用势函数 $\Phi$ 描述数据结构状态。若第 $i$ 次操作实际代价为 $c_i$，均摊代价
$$\hat c_i=c_i+\Phi_i-\Phi_{i-1},$$
且总势能非负，则总代价被均摊代价之和控制。

![设计结构示意图](../assets/diagrams/design.svg)

*图：不变量驱动：每个操作后恢复公开状态。*

## 四、算法设计

1. 确定容器与不变量
2. 实现单次操作
3. 维护容量/顺序
4. 返回查询结果

## 五、代码实现

```python3
class PeekingIterator:
    def __init__(self, iterator):
        self.it = iterator
        self.cache = None
        self.has_cache = False

    def peek(self):
        if not self.has_cache:
            self.cache = self.it.next()
            self.has_cache = True
        return self.cache

    def next(self):
        if self.has_cache:
            self.has_cache = False
            return self.cache
        return self.it.next()

    def hasNext(self):
        return self.has_cache or self.it.hasNext()

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 没有显式循环，逻辑由常数次分支或库函数完成 |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 11 行 `return self.cache`；第 16 行 `return self.cache` |

代码的骨架是“维护 设计 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

每个操作维护公开不变量；势函数表明昂贵操作之前已积累足够“信用”，故操作序列总代价有上界。

## 八、复杂度分析

- **时间**：操作次数 × 单次操作代价；关键是均摊分析
- **空间**：按容器规模

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 操作序列的并发
- 容量上限
- 删除后迭代器失效

## 十、算法地图

```mermaid
flowchart LR
    A["读题：窥视迭代器"] --> B["抽象：设计"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **设计** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

