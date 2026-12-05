---
title: "3152. 特殊数组 II"
problem_id: "3152"
slug: "special-array-ii"
difficulty: "中等"
category: "二分查找"
tags: ["数组", "二分查找", "前缀和"]
language: "Python 3"
source: "https://leetcode.cn/problems/special-array-ii/"
generated: "2026-12-05"
---

# 3152. 特殊数组 II

> **难度**：中等　**主题**：数组 · 二分查找 · 前缀和　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/special-array-ii/)

## 一、题意与约束

如果数组的每一对相邻元素都是两个奇偶性不同的数字，则该数组被认为是一个 <strong>特殊数组</strong> 。

你有一个整数数组 `nums` 和一个二维整数矩阵 `queries`，对于 `queries[i] = [from<sub>i</sub>, to<sub>i</sub>]`，请你帮助你检查 子数组 `nums[from<sub>i</sub>..to<sub>i</sub>]` 是不是一个 <strong>特殊数组</strong>。

返回布尔数组 `answer`，如果 `nums[from<sub>i</sub>..to<sub>i</sub>]` 是特殊数组，则 `answer[i]` 为 `true` ，否则，`answer[i]` 为 `false` 。

<strong>示例 1：</strong>

<strong>输入：</strong>nums = [3,4,1,2,6], queries = [[0,4]]

<strong>输出：</strong>[false]

<strong>解释：</strong>

子数组是 `[3,4,1,2,6]`。2 和 6 都是偶数。

<strong>示例 2：</strong>

<strong>输入：</strong>nums = [4,3,1,6], queries = [[0,2],[2,3]]

<strong>输出：</strong>[false,true]

<strong>解释：</strong>

- 子数组是 `[4,3,1]`。3 和 1 都是奇数。因此这个查询的答案是 `false`。

- 子数组是 `[1,6]`。只有一对：`(1,6)`，且包含了奇偶性不同的数字。因此这个查询的答案是 `true`。

<strong>提示：</strong>

- `1 <= nums.length <= 10⁵`

- `1 <= nums[i] <= 10⁵`

- `1 <= queries.length <= 10⁵`

- `queries[i].length == 2`

- `0 <= queries[i][0] <= queries[i][1] <= nums.length - 1`

## 二、思考过程

先抓住题目的对象与目标：**特殊数组 II**。它被标记为「数组、二分查找、前缀和」，难度为「中等」。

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
class Solution:
    def isArraySpecial(self, nums, queries):
        n=len(nums); bad=[0]*(n)
        for i in range(1,n): bad[i]=bad[i-1]+(1 if (nums[i]-nums[i-1])%2==0 else 0)
        out=[]
        for l,r in queries:
            out.append(bad[r]-bad[l]==0)
        return out
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 4 行：`for i in range(1,n): bad[i]=bad[i-1]+(1 if (nums[i]-nums[i-1])%2==0 else 0)` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 8 行 `return out` |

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
    A["读题：特殊数组 II"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

