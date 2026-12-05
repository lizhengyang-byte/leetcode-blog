---
title: "715. Range 模块"
problem_id: "715"
slug: "range-module"
difficulty: "困难"
category: "树与递归"
tags: ["设计", "线段树", "有序集合"]
language: "Python 3"
source: "https://leetcode.cn/problems/range-module/"
generated: "2026-12-05"
---

# 715. Range 模块

> **难度**：困难　**主题**：设计 · 线段树 · 有序集合　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/range-module/)

## 一、题意与约束

Range模块是跟踪数字范围的模块。设计一个数据结构来跟踪表示为 <strong>半开区间</strong> 的范围并查询它们。

<strong>半开区间</strong> `[left, right)` 表示所有 `left <= x < right` 的实数 `x` 。

实现 `RangeModule` 类:

- `RangeModule()` 初始化数据结构的对象。

- `void addRange(int left, int right)` 添加 <strong>半开区间</strong> `[left, right)`，跟踪该区间中的每个实数。添加与当前跟踪的数字部分重叠的区间时，应当添加在区间 `[left, right)` 中尚未跟踪的任何数字到该区间中。

- `boolean queryRange(int left, int right)` 只有在当前正在跟踪区间 `[left, right)` 中的每一个实数时，才返回 `true` ，否则返回 `false` 。

- `void removeRange(int left, int right)` 停止跟踪 <strong>半开区间</strong> `[left, right)` 中当前正在跟踪的每个实数。

<strong>示例 1：</strong>

```
输入
["RangeModule", "addRange", "removeRange", "queryRange", "queryRange", "queryRange"]
[[], [10, 20], [14, 16], [10, 14], [13, 15], [16, 17]]
输出
[null, null, null, true, false, true]

解释
RangeModule rangeModule = new RangeModule();
rangeModule.addRange(10, 20);
rangeModule.removeRange(14, 16);
rangeModule.queryRange(10, 14); 返回 true （区间 [10, 14) 中的每个数都正在被跟踪）
rangeModule.queryRange(13, 15); 返回 false（未跟踪区间 [13, 15) 中像 14, 14.03, 14.17 这样的数字）
rangeModule.queryRange(16, 17); 返回 true （尽管执行了删除操作，区间 [16, 17) 中的数字 16 仍然会被跟踪）
```

<strong>提示：</strong>

- `1 <= left < right <= 10⁹`

- 在单个测试用例中，对 `addRange` 、 `queryRange` 和 `removeRange` 的调用总数不超过 `10⁴` 次

## 二、思考过程

先抓住题目的对象与目标：**Range 模块**。它被标记为「设计、线段树、有序集合」，难度为「困难」。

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
class RangeModule:

    def __init__(self):
        self.iv = []

    def addRange(self, left: int, right: int) -> None:
        res = []
        placed = False
        for l, r in self.iv:
            if r < left:
                res.append([l, r])
            elif l > right:
                if not placed:
                    res.append([left, right])
                    placed = True
                res.append([l, r])
            else:
                left = min(left, l)
                right = max(right, r)
        if not placed:
            res.append([left, right])
        self.iv = res

    def queryRange(self, left: int, right: int) -> bool:
        import bisect
        i = bisect.bisect_left([l for l, r in self.iv], left)
        if i > 0 and self.iv[i-1][1] >= right:
            return True
        if i < len(self.iv) and self.iv[i][0] <= left and self.iv[i][1] >= right:
            return True
        return False

    def removeRange(self, left: int, right: int) -> None:
        res = []
        for l, r in self.iv:
            if r <= left or l >= right:
                res.append([l, r])
            else:
                if l < left:
                    res.append([l, left])
                if r > right:
                    res.append([right, r])
        self.iv = res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 9 行：`for l, r in self.iv:` |
| 分支 | 11 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 28 行 `return True`；第 30 行 `return True` |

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
    A["读题：Range 模块"] --> B["抽象：树与递归"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **树与递归** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

