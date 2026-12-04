---
title: "2276. 统计区间中的整数数目"
problem_id: "2276"
slug: "count-integers-in-intervals"
difficulty: "困难"
category: "树与递归"
tags: ["设计", "线段树", "有序集合"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-integers-in-intervals/"
generated: "2026-12-04"
---

# 2276. 统计区间中的整数数目

> **难度**：困难　**主题**：设计 · 线段树 · 有序集合　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-integers-in-intervals/)

## 一、题意与约束

给你区间的 <strong>空</strong> 集，请你设计并实现满足要求的数据结构：

- <strong>新增：</strong>添加一个区间到这个区间集合中。

- <strong>统计：</strong>计算出现在 <strong>至少一个</strong> 区间中的整数个数。

实现 `CountIntervals` 类：

- `CountIntervals()` 使用区间的空集初始化对象

- `void add(int left, int right)` 添加区间 `[left, right]` 到区间集合之中。

- `int count()` 返回出现在 <strong>至少一个</strong> 区间中的整数个数。

<strong>注意：</strong>区间 `[left, right]` 表示满足 `left <= x <= right` 的所有整数 `x` 。

<strong>示例 1：</strong>

```
输入
["CountIntervals", "add", "add", "count", "add", "count"]
[[], [2, 3], [7, 10], [], [5, 8], []]
输出
[null, null, null, 6, null, 8]

解释
CountIntervals countIntervals = new CountIntervals(); // 用一个区间空集初始化对象
countIntervals.add(2, 3); // 将 [2, 3] 添加到区间集合中
countIntervals.add(7, 10); // 将 [7, 10] 添加到区间集合中
countIntervals.count(); // 返回 6
 // 整数 2 和 3 出现在区间 [2, 3] 中
 // 整数 7、8、9、10 出现在区间 [7, 10] 中
countIntervals.add(5, 8); // 将 [5, 8] 添加到区间集合中
countIntervals.count(); // 返回 8
 // 整数 2 和 3 出现在区间 [2, 3] 中
 // 整数 5 和 6 出现在区间 [5, 8] 中
 // 整数 7 和 8 出现在区间 [5, 8] 和区间 [7, 10] 中
 // 整数 9 和 10 出现在区间 [7, 10] 中
```

<strong>提示：</strong>

- `1 <= left <= right <= 10⁹`

- 最多调用 `add` 和 `count` 方法 <strong>总计</strong> `10⁵` 次

- 调用 `count` 方法至少一次

## 二、思考过程

先抓住题目的对象与目标：**统计区间中的整数数目**。它被标记为「设计、线段树、有序集合」，难度为「困难」。

第一层思考：树的结构天然递归：整棵树的答案由若干子树的答案组合而成。先定义子问题返回什么，再决定先序、后序或层序合并。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **树与递归**。形式化建模如下：

以 $u$ 为根的子树记为 $T(u)$。若子问题的解为 $F(u)$，常见合并式为
$$F(u)=\bigoplus_{v\in child(u)} F(v)\ \oplus\ val(u),$$
其中 $\oplus$ 依题意取和、最值或计数。递归深度等于树高 $h$，最坏 $h=n$。

![树与递归结构示意图](../assets/diagrams/tree.svg)

*图：子树分解：递归返回值合并为父节点答案。*

## 四、算法设计

1. 定义递归函数返回值
2. 处理空节点
3. 递归子树并合并
4. 返回当前子树答案

## 五、代码实现

```python3

from bisect import bisect_left, insort

class CountIntervals:

    def __init__(self):
        self.st = []
        self.en = []
        self.total = 0

    def add(self, left: int, right: int) -> None:
        st = self.st
        en = self.en
        i = bisect_left(st, left) - 1
        if i < 0:
            i = 0
        j = i
        l = left
        r = right
        while j < len(st) and st[j] <= right:
            if en[j] >= l - 1:
                if st[j] < l:
                    l = st[j]
                if en[j] > r:
                    r = en[j]
                self.total -= en[j] - st[j] + 1
                del st[j]
                del en[j]
                continue
            j += 1
        seg = r - l + 1
        self.total += seg
        pos = bisect_left(st, l)
        st.insert(pos, l)
        en.insert(pos, r)

    def count(self) -> int:
        return self.total

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 20 行：`while j < len(st) and st[j] <= right:` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 38 行 `return self.total` |

代码的骨架是“维护 树与递归 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

对树高归纳：叶子直接成立；若所有子树答案正确，则父节点按定义合并后正确。

## 八、复杂度分析

- **时间**：O(n)（每个节点访问常数次）或 O(n log n)
- **空间**：O(h) 递归栈，h 为树高

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 空节点
- 单节点
- 递归深度与栈溢出

## 十、算法地图

```mermaid
flowchart LR
    A["读题：统计区间中的整数数目"] --> B["抽象：树与递归"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **树与递归** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

