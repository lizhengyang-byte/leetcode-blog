---
title: "307. 区域和检索 - 数组可修改"
problem_id: "307"
slug: "range-sum-query-mutable"
difficulty: "中等"
category: "二分查找"
tags: ["设计", "树状数组", "线段树", "数组", "分治", "Sqrt Decomposition"]
language: "Python 3"
source: "https://leetcode.cn/problems/range-sum-query-mutable/"
generated: "2026-12-05"
---

# 307. 区域和检索 - 数组可修改

> **难度**：中等　**主题**：设计 · 树状数组 · 线段树 · 数组 · 分治 · Sqrt Decomposition　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/range-sum-query-mutable/)

## 一、题意与约束

给你一个数组 `nums` ，请你完成两类查询。

- 其中一类查询要求 <strong>更新</strong> 数组 `nums` 下标对应的值

- 另一类查询要求返回数组 `nums` 中索引 `left` 和索引 `right` 之间（ <strong>包含</strong>）的nums元素的 <strong>和</strong> ，其中 `left <= right`

实现 `NumArray` 类：

- `NumArray(int[] nums)` 用整数数组 `nums` 初始化对象

- `void update(int index, int val)` 将 `nums[index]` 的值 <strong>更新</strong> 为 `val`

- `int sumRange(int left, int right)` 返回数组 `nums` 中索引 `left` 和索引 `right` 之间（ <strong>包含</strong>）的nums元素的 <strong>和</strong> （即，`nums[left] + nums[left + 1], ..., nums[right]`）

<strong>示例 1：</strong>

```
输入：
["NumArray", "sumRange", "update", "sumRange"]
[[[1, 3, 5]], [0, 2], [1, 2], [0, 2]]
输出：
[null, 9, null, 8]

解释：
NumArray numArray = new NumArray([1, 3, 5]);
numArray.sumRange(0, 2); // 返回 1 + 3 + 5 = 9
numArray.update(1, 2); // nums = [1,2,5]
numArray.sumRange(0, 2); // 返回 1 + 2 + 5 = 8
```

<strong>提示：</strong>

- `1 <= nums.length <= 3 * 10⁴`

- `-100 <= nums[i] <= 100`

- `0 <= index < nums.length`

- `-100 <= val <= 100`

- `0 <= left <= right < nums.length`

- 调用 `update` 和 `sumRange` 方法次数不大于 `3 * 10⁴`

## 二、思考过程

先抓住题目的对象与目标：**区域和检索 - 数组可修改**。它被标记为「设计、树状数组、线段树、数组」，难度为「中等」。

第一层思考：答案空间具有单调性：若某个候选可行，则比它更保守的候选也可行（或反之）。于是不必逐项枚举，只需维护一个始终包含答案的区间。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **二分查找**。形式化建模如下：

设候选域为有序集合 $A$，谓词 $P:A\to\lbrace 0,1\rbrace$ 单调：$P(x)=1\Rightarrow P(y)=1\ (y\ge x)$。二分维护区间 $[L,R]$，并保持“答案始终在区间内”的不变量：
$$L\le x^{*}<R,\qquad mid=\left\lfloor\frac{L+R}{2}\right\rfloor.$$
每轮排除一半，区间长度满足 $R-L\le 2^{-t}(R_0-L_0)$，故至多 $O(\log n)$ 轮。

![二分查找结构示意图](../assets/diagrams/binary.svg)

*图：区间折半：每轮排除一半候选。*

## 四、算法设计

1. 确定单调谓词
2. 设定闭/半开区间
3. 循环折半并保持不变量
4. 返回边界答案

## 五、代码实现

```python3
class NumArray:

    def __init__(self, nums: list[int]):
        self.n = len(nums)
        self.tree = [0] * (self.n + 1)
        for i, x in enumerate(nums):
            self._add(i + 1, x)

    def _add(self, i, delta):
        while i <= self.n:
            self.tree[i] += delta
            i += i & -i

    def _sum(self, i):
        s = 0
        while i > 0:
            s += self.tree[i]
            i -= i & -i
        return s

    def update(self, index: int, val: int) -> None:
        old = self._sum(index + 1) - self._sum(index)
        self._add(index + 1, val - old)

    def sumRange(self, left: int, right: int) -> int:
        return self._sum(right + 1) - self._sum(left)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 6 行：`for i, x in enumerate(nums):` |
| 分支 | 0 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 19 行 `return s`；第 26 行 `return self._sum(right + 1) - self._sum(left)` |

代码的骨架是“维护 二分查找 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

不变量：答案始终位于当前区间。折半时被排除的一半不可能含答案，归纳得区间收敛到唯一答案。

## 八、复杂度分析

- **时间**：O(log n) 量级（每次把候选区间折半）
- **空间**：O(1) 或 O(log n)（取决于是否保留辅助数组）

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 区间取闭还是半开
- `mid` 是否可能死循环
- 谓词等号边界

## 十、算法地图

```mermaid
flowchart LR
    A["读题：区域和检索 - 数组可修改"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

