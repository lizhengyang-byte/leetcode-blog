---
title: "900. RLE 迭代器"
problem_id: "900"
slug: "rle-iterator"
difficulty: "中等"
category: "排序与选择"
tags: ["设计", "数组", "计数", "迭代器"]
language: "Python 3"
source: "https://leetcode.cn/problems/rle-iterator/"
generated: "2026-12-05"
---

# 900. RLE 迭代器

> **难度**：中等　**主题**：设计 · 数组 · 计数 · 迭代器　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/rle-iterator/)

## 一、题意与约束

我们可以使用游程编码(即 <strong>RLE</strong>)来编码一个整数序列。在偶数长度 `encoding` ( <strong>从 0 开始</strong> )的游程编码数组中，对于所有偶数 `i` ，`encoding[i]` 告诉我们非负整数 `encoding[i + 1]` 在序列中重复的次数。

- 例如，序列 `arr = [8,8,8,5,5]` 可以被编码为 `encoding =[3,8,2,5]` 。`encoding =[3,8,0,9,2,5]` 和 `encoding =[2,8,1,8,2,5]` 也是 `arr` 有效的 <strong>RLE</strong> 。

给定一个游程长度的编码数组，设计一个迭代器来遍历它。

实现 `RLEIterator` 类:

- `RLEIterator(int[] encoded)` 用编码后的数组初始化对象。

- `int next(int n)` 以这种方式耗尽后 `n` 个元素并返回最后一个耗尽的元素。如果没有剩余的元素要耗尽，则返回 `-1` 。

<strong>示例 1：</strong>

```
输入：
["RLEIterator","next","next","next","next"]
[[[3,8,0,9,2,5]],[2],[1],[1],[2]]
输出：
[null,8,8,5,-1]
解释：
RLEIterator rLEIterator = new RLEIterator([3, 8, 0, 9, 2, 5]); // 这映射到序列 [8,8,8,5,5]。
rLEIterator.next(2); // 耗去序列的 2 个项，返回 8。现在剩下的序列是 [8, 5, 5]。
rLEIterator.next(1); // 耗去序列的 1 个项，返回 8。现在剩下的序列是 [5, 5]。
rLEIterator.next(1); // 耗去序列的 1 个项，返回 5。现在剩下的序列是 [5]。
rLEIterator.next(2); // 耗去序列的 2 个项，返回 -1。 这是由于第一个被耗去的项是 5，
但第二个项并不存在。由于最后一个要耗去的项不存在，我们返回 -1。
```

<strong>提示：</strong>

- `2 <= encoding.length <= 1000`

- `encoding.length` 为偶

- `0 <= encoding[i] <= 10⁹`

- `1 <= n <= 10⁹`

- 每个测试用例调用`next`不高于 `1000` 次

## 二、思考过程

先抓住题目的对象与目标：**RLE 迭代器**。它被标记为「设计、数组、计数、迭代器」，难度为「中等」。

第一层思考：排序把无序集合变成可利用的单调结构；很多“第 k 小/相邻差/区间合并”问题在排序后只需一次线性扫描。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **排序与选择**。形式化建模如下：

排序建立全序关系 $\preceq$，使任意相邻元素满足 $a_i\preceq a_{i+1}$。比较排序的决策树下界为
$$T(n)\ge \log_2(n!)=\Theta(n\log n).$$
排序后，第 $k$ 小、相邻差与区间合并都可在线性扫描中解决。

![排序与选择结构示意图](../assets/diagrams/sort.svg)

*图：排序把无序集合变成单调序列。*

## 四、算法设计

1. 确定排序键
2. 排序或维护前 k
3. 线性扫描统计
4. 输出结果

## 五、代码实现

```python3
class RLEIterator:
    def __init__(self, encoding):
        self.enc = encoding
        self.i = 0
    def next(self, n):
        while self.i < len(self.enc):
            if self.enc[self.i] == 0:
                self.i += 2
                continue
            if self.enc[self.i] >= n:
                self.enc[self.i] -= n
                return self.enc[self.i + 1]
            n -= self.enc[self.i]
            self.i += 2
        return -1

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 6 行：`while self.i < len(self.enc):` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 12 行 `return self.enc[self.i + 1]`；第 15 行 `return -1` |

代码的骨架是“维护 排序与选择 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

比较排序的每次交换消除一个逆序；排序后全序成立。基于比较的决策树下界由 $n!$ 种可能排列推出。

## 八、复杂度分析

- **时间**：O(n log n)（比较排序）或 O(n + k)（计数排序）
- **空间**：O(n) 或 O(1)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 比较器是否满足全序
- 相同键的稳定性
- 第 k 小从 0 还是 1 开始

## 十、算法地图

```mermaid
flowchart LR
    A["读题：RLE 迭代器"] --> B["抽象：排序与选择"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **排序与选择** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

