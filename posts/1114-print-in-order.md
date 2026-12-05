---
title: "1114. 按序打印"
problem_id: "1114"
slug: "print-in-order"
difficulty: "简单"
category: "设计"
tags: ["多线程"]
language: "Python 3"
source: "https://leetcode.cn/problems/print-in-order/"
generated: "2026-12-05"
---

# 1114. 按序打印

> **难度**：简单　**主题**：多线程　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/print-in-order/)

## 一、题意与约束

给你一个类：

```
public class Foo {
 public void first() { print("first"); }
 public void second() { print("second"); }
 public void third() { print("third"); }
}
```

三个不同的线程 A、B、C 将会共用一个 `Foo` 实例。

- 线程 A 将会调用 `first()` 方法

- 线程 B 将会调用 `second()` 方法

- 线程 C 将会调用 `third()` 方法

请设计修改程序，以确保 `second()` 方法在 `first()` 方法之后被执行，`third()` 方法在 `second()` 方法之后被执行。

<strong>提示：</strong>

- 尽管输入中的数字似乎暗示了顺序，但是我们并不保证线程在操作系统中的调度顺序。

- 你看到的输入格式主要是为了确保测试的全面性。

<strong>示例 1：</strong>

```
输入：nums = [1,2,3]
输出："firstsecondthird"
解释：
有三个线程会被异步启动。输入 [1,2,3] 表示线程 A 将会调用 first() 方法，线程 B 将会调用 second() 方法，线程 C 将会调用 third() 方法。正确的输出是 "firstsecondthird"。
```

<strong>示例 2：</strong>

```
输入：nums = [1,3,2]
输出："firstsecondthird"
解释：
输入 [1,3,2] 表示线程 A 将会调用 first() 方法，线程 B 将会调用 third() 方法，线程 C 将会调用 second() 方法。正确的输出是 "firstsecondthird"。
```

<strong>提示：</strong>

- `nums` 是 `[1, 2, 3]` 的一组排列

## 二、思考过程

先抓住题目的对象与目标：**按序打印**。它被标记为「多线程」，难度为「简单」。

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

class Foo:
    def __init__(self):
        self.e1 = threading.Event()
        self.e2 = threading.Event()

    def first(self, printFirst):
        printFirst()
        self.e1.set()

    def second(self, printSecond):
        self.e1.wait()
        printSecond()
        self.e2.set()

    def third(self, printThird):
        self.e2.wait()
        printThird()

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 没有显式循环，逻辑由常数次分支或库函数完成 |
| 分支 | 0 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |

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
    A["读题：按序打印"] --> B["抽象：设计"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **设计** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

