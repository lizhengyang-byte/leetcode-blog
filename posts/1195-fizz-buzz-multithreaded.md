---
title: "1195. 多线程 Fizz Buzz"
problem_id: "1195"
slug: "fizz-buzz-multithreaded"
difficulty: "中等"
category: "设计"
tags: ["多线程"]
language: "Python 3"
source: "https://leetcode.cn/problems/fizz-buzz-multithreaded/"
generated: "2026-12-04"
---

# 1195. 多线程 Fizz Buzz

> **难度**：中等　**主题**：多线程　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/fizz-buzz-multithreaded/)

## 一、题意与约束

编写一个可以从 1 到 n 输出代表这个数字的字符串的程序，但是：

- 如果这个数字可以被 3 整除，输出 "fizz"。

- 如果这个数字可以被 5 整除，输出 "buzz"。

- 如果这个数字可以同时被 3 和 5 整除，输出 "fizzbuzz"。

例如，当 `n = 15`，输出： `1, 2, fizz, 4, buzz, fizz, 7, 8, fizz, buzz, 11, fizz, 13, 14, fizzbuzz`。

假设有这么一个类：

```
class FizzBuzz {
 public FizzBuzz(int n) { ... } // constructor
 public void fizz(printFizz) { ... } // only output "fizz"
 public void buzz(printBuzz) { ... } // only output "buzz"
 public void fizzbuzz(printFizzBuzz) { ... } // only output "fizzbuzz"
 public void number(printNumber) { ... } // only output the numbers
}
```

请你实现一个有四个线程的多线程版 `FizzBuzz`， 同一个 `FizzBuzz` 实例会被如下四个线程使用：

- 线程A将调用 `fizz()` 来判断是否能被 3 整除，如果可以，则输出 `fizz`。

- 线程B将调用 `buzz()` 来判断是否能被 5 整除，如果可以，则输出 `buzz`。

- 线程C将调用 `fizzbuzz()` 来判断是否同时能被 3 和 5 整除，如果可以，则输出 `fizzbuzz`。

- 线程D将调用 `number()` 来实现输出既不能被 3 整除也不能被 5 整除的数字。

<strong>提示：</strong>

- 本题已经提供了打印字符串的相关方法，如 `printFizz()` 等，具体方法名请参考答题模板中的注释部分。

## 二、思考过程

先抓住题目的对象与目标：**多线程 Fizz Buzz**。它被标记为「多线程」，难度为「中等」。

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

class FizzBuzz:
    def __init__(self, n: int):
        self.n = n
        self.cv = threading.Condition()
        self.i = 1

    def fizz(self, printFizz):
        while True:
            with self.cv:
                while self.i <= self.n and not (self.i % 3 == 0 and self.i % 5 != 0):
                    self.cv.wait()
                if self.i > self.n:
                    break
                printFizz()
                self.i += 1
                self.cv.notify_all()

    def buzz(self, printBuzz):
        while True:
            with self.cv:
                while self.i <= self.n and not (self.i % 5 == 0 and self.i % 3 != 0):
                    self.cv.wait()
                if self.i > self.n:
                    break
                printBuzz()
                self.i += 1
                self.cv.notify_all()

    def fizzbuzz(self, printFizzBuzz):
        while True:
            with self.cv:
                while self.i <= self.n and not (self.i % 15 == 0):
                    self.cv.wait()
                if self.i > self.n:
                    break
                printFizzBuzz()
                self.i += 1
                self.cv.notify_all()

    def number(self, printNumber):
        while True:
            with self.cv:
                while self.i <= self.n and (self.i % 3 == 0 or self.i % 5 == 0):
                    self.cv.wait()
                if self.i > self.n:
                    break
                printNumber(self.i)
                self.i += 1
                self.cv.notify_all()

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 8 处循环；首个循环在第 10 行：`while True:` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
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
    A["读题：多线程 Fizz Buzz"] --> B["抽象：设计"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **设计** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

