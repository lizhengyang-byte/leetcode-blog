---
title: "3285. 找到稳定山的下标"
problem_id: "3285"
slug: "find-indices-of-stable-mountains"
difficulty: "简单"
category: "数组与序列"
tags: ["数组"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-indices-of-stable-mountains/"
generated: "2026-12-05"
---

# 3285. 找到稳定山的下标

> **难度**：简单　**主题**：数组　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-indices-of-stable-mountains/)

## 一、题意与约束

有 `n` 座山排成一列，每座山都有一个高度。给你一个整数数组 `height` ，其中 `height[i]` 表示第 `i` 座山的高度，再给你一个整数 `threshold` 。

对于下标不为 `0` 的一座山，如果它左侧相邻的山的高度 <strong>严格</strong><strong>大于</strong> `threshold` ，那么我们称它是 <strong>稳定</strong> 的。我们定义下标为 `0` 的山 <strong>不是</strong> 稳定的。

请你返回一个数组，包含所有 <strong>稳定</strong> 山的下标，你可以以 <strong>任意</strong> 顺序返回下标数组。

<strong>示例 1：</strong>

<strong>输入：</strong>height = [1,2,3,4,5], threshold = 2

<strong>输出：</strong>[3,4]

<strong>解释：</strong>

- 下标为 3 的山是稳定的，因为 `height[2] == 3` 大于 `threshold == 2` 。

- 下标为 4 的山是稳定的，因为 `height[3] == 4` 大于 `threshold == 2`.

<strong>示例 2：</strong>

<strong>输入：</strong>height = [10,1,10,1,10], threshold = 3

<strong>输出：</strong>[1,3]

<strong>示例 3：</strong>

<strong>输入：</strong>height = [10,1,10,1,10], threshold = 10

<strong>输出：</strong>[]

<strong>提示：</strong>

- `2 <= n == height.length <= 100`

- `1 <= height[i] <= 100`

- `1 <= threshold <= 100`

## 二、思考过程

先抓住题目的对象与目标：**找到稳定山的下标**。它被标记为「数组」，难度为「简单」。

第一层思考：数组问题的第一抓手是下标与区间。先明确要维护的是前缀、后缀、窗口还是差分，再决定扫描方向。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **数组与序列**。形式化建模如下：

数组 $a_0,\ldots,a_{n-1}$ 的前缀和定义为
$$S_i=\sum_{j<i}a_j,\qquad \sum_{j=l}^{r-1}a_j=S_r-S_l.$$
差分是其逆运算：区间加 $x$ 只需修改 $d_l+=x,\ d_r-=x$，最后前缀还原。

![数组与序列结构示意图](../assets/diagrams/array.svg)

*图：前缀和：区间和化为两个前缀之差。*

## 四、算法设计

1. 确定扫描方向
2. 维护前缀/差分/窗口
3. 逐元素更新
4. 输出区间结果

## 五、代码实现

```python3
class Solution:
    def stableMountains(self, height, threshold):
        out=[]
        for i in range(1,len(height)):
            if height[i-1]>threshold: out.append(i)
        return out
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 4 行：`for i in range(1,len(height)):` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 6 行 `return out` |

代码的骨架是“维护 数组与序列 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

前缀和归纳：$S_{i+1}=S_i+a_i$，故任意区间和可由两个前缀相减得到；差分与前缀互为逆运算。

## 八、复杂度分析

- **时间**：O(n)（线性扫描）
- **空间**：O(1) 或 O(n)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 空数组
- 单元素
- 下标越界与负数下标

## 十、算法地图

```mermaid
flowchart LR
    A["读题：找到稳定山的下标"] --> B["抽象：数组与序列"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数组与序列** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

