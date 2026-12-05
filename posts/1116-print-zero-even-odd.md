---
title: "1116. 打印零与奇偶数"
problem_id: "1116"
slug: "print-zero-even-odd"
difficulty: "中等"
category: "设计"
tags: ["多线程"]
language: "Python 3"
source: "https://leetcode.cn/problems/print-zero-even-odd/"
generated: "2026-12-05"
---

# 1116. 打印零与奇偶数

> **难度**：中等　**主题**：多线程　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/print-zero-even-odd/)

## 一、题意与约束

现有函数 `printNumber` 可以用一个整数参数调用，并输出该整数到控制台。

- 例如，调用 `printNumber(7)` 将会输出 `7` 到控制台。

给你类 `ZeroEvenOdd` 的一个实例，该类中有三个函数：`zero`、`even` 和 `odd` 。`ZeroEvenOdd` 的相同实例将会传递给三个不同线程：

- <strong>线程 A：</strong>调用 `zero()` ，只输出 `0`

- <strong>线程 B：</strong>调用 `even()` ，只输出偶数

- <strong>线程 C：</strong>调用 `odd()` ，只输出奇数

修改给出的类，以输出序列 `"010203040506..."` ，其中序列的长度必须为 `2n` 。

实现 `ZeroEvenOdd` 类：

- `ZeroEvenOdd(int n)` 用数字 `n` 初始化对象，表示需要输出的数。

- `void zero(printNumber)` 调用 `printNumber` 以输出一个 0 。

- `void even(printNumber)` 调用`printNumber` 以输出偶数。

- `void odd(printNumber)` 调用 `printNumber` 以输出奇数。

<strong>示例 1：</strong>

```
输入：n = 2
输出："0102"
解释：三条线程异步执行，其中一个调用 zero()，另一个线程调用 even()，最后一个线程调用odd()。正确的输出为 "0102"。
```

<strong>示例 2：</strong>

```
输入：n = 5
输出："0102030405"
```

<strong>提示：</strong>

- `1 <= n <= 1000`

## 二、思考过程

先抓住题目的对象与目标：**打印零与奇偶数**。它被标记为「多线程」，难度为「中等」。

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
import threading

class ZeroEvenOdd:
    def __init__(self, n):
        self.n = n
        self.z = threading.Lock()
        self.e = threading.Lock()
        self.o = threading.Lock()
        self.e.acquire()
        self.o.acquire()

    def zero(self, printNumber):
        for i in range(1, self.n + 1):
            self.z.acquire()
            printNumber(0)
            if i % 2 == 0:
                self.e.release()
            else:
                self.o.release()

    def even(self, printNumber):
        for i in range(2, self.n + 1, 2):
            self.e.acquire()
            printNumber(i)
            self.z.release()

    def odd(self, printNumber):
        for i in range(1, self.n + 1, 2):
            self.o.acquire()
            printNumber(i)
            self.z.release()

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 13 行：`for i in range(1, self.n + 1):` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |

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
    A["读题：打印零与奇偶数"] --> B["抽象：设计"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **设计** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。


## 十二、深读：从会写到写对

这道题适合作为 **设计** 的迁移训练。深读要用均摊分析而不是单次最坏。动态数组扩容把复制成本摊到每次插入；LRU 用哈希定位节点、双向链表维护顺序，get/put 都是 $O(1)$。先写不变量，再证明每个操作恢复它。

把当前解法拆成三层：

1. **表示层**：输入被压缩成什么状态？状态必须足够小，且能区分不同答案。
2. **转移层**：每一步只改变常数个状态；若一次改变太多，说明状态定义还不够抽象。
3. **证明层**：用「初始成立 → 转移保持 → 终止给出答案」三段式检查，而不是只靠样例。

进一步追问：如果数据规模扩大十倍，当前最昂贵的操作是什么？能否用预处理、单调性、空间换时间或在线维护把它压掉？把答案写进代码注释，下一篇同类题就能直接复用这套骨架。
