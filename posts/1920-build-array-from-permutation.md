---
title: "1920. 基于排列构建数组"
problem_id: "1920"
slug: "build-array-from-permutation"
difficulty: "简单"
category: "矩阵与网格"
tags: ["数组", "模拟"]
language: "Python 3"
source: "https://leetcode.cn/problems/build-array-from-permutation/"
generated: "2026-12-05"
---

# 1920. 基于排列构建数组

> **难度**：简单　**主题**：数组 · 模拟　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/build-array-from-permutation/)

## 一、题意与约束

给你一个 <strong>从 0 开始的排列</strong> `nums`（<strong>下标也从 0 开始</strong>）。请你构建一个 <strong>同样长度</strong> 的数组 `ans` ，其中，对于每个 `i`（`0 <= i < nums.length`），都满足 `ans[i] = nums[nums[i]]` 。返回构建好的数组 `ans` 。

<strong>从 0 开始的排列</strong> `nums` 是一个由 `0` 到 `nums.length - 1`（`0` 和 `nums.length - 1` 也包含在内）的不同整数组成的数组。

<strong>示例 1：</strong>

```
输入：nums = [0,2,1,5,3,4]
输出：[0,1,2,4,5,3]
解释：数组 ans 构建如下：
ans = [nums[nums[0]], nums[nums[1]], nums[nums[2]], nums[nums[3]], nums[nums[4]], nums[nums[5]]]
 = [nums[0], nums[2], nums[1], nums[5], nums[3], nums[4]]
 = [0,1,2,4,5,3]
```

<strong>示例 2：</strong>

```
输入：nums = [5,0,1,2,3,4]
输出：[4,5,0,1,2,3]
解释：数组 ans 构建如下：
ans = [nums[nums[0]], nums[nums[1]], nums[nums[2]], nums[nums[3]], nums[nums[4]], nums[nums[5]]]
 = [nums[5], nums[0], nums[1], nums[2], nums[3], nums[4]]
 = [4,5,0,1,2,3]
```

<strong>提示：</strong>

- `1 <= nums.length <= 1000`

- `0 <= nums[i] < nums.length`

- `nums` 中的元素 <strong>互不相同</strong>

<strong>进阶：</strong>你能在不使用额外空间的情况下解决此问题吗（即 `O(1)` 内存）？

## 二、思考过程

先抓住题目的对象与目标：**基于排列构建数组**。它被标记为「数组、模拟」，难度为「简单」。

第一层思考：网格是隐式图：每个格子是顶点，上下左右是边。方向数组把邻居枚举标准化，访问标记防止重复。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **矩阵与网格**。形式化建模如下：

网格 $G$ 的顶点为 $(i,j)$，边连接四邻域：
$$(i,j)\sim(i\pm1,j),\quad(i,j)\sim(i,j\pm1).$$
对每个格子做常数次转移，总代价 $O(mn)$；方向数组把邻居枚举写成统一形式。

![矩阵与网格结构示意图](../assets/diagrams/matrix.svg)

*图：网格是隐式图，方向数组枚举四邻。*

## 四、算法设计

1. 定义方向数组
2. 遍历每个格子
3. 向合法邻居转移
4. 汇总目标格

## 五、代码实现

```python3
class Solution:
    def buildArray(self, nums):
        return [nums[nums[i]] for i in range(len(nums))]
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 3 行：`return [nums[nums[i]] for i in range(len(nums))]` |
| 分支 | 0 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 3 行 `return [nums[nums[i]] for i in range(len(nums))]` |

代码的骨架是“维护 矩阵与网格 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

每个格子只由邻居转移一次，访问标记保证不重复；按拓扑顺序（行优先或 BFS 层）递推不漏状态。

## 八、复杂度分析

- **时间**：O(mn)（每个格子常数次访问）
- **空间**：O(mn) 或 O(1)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 边界越界
- 起点/终点是否为障碍
- 重复访问

## 十、算法地图

```mermaid
flowchart LR
    A["读题：基于排列构建数组"] --> B["抽象：矩阵与网格"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **矩阵与网格** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

