---
title: "303. 区域和检索 - 数组不可变"
problem_id: "303"
slug: "range-sum-query-immutable"
difficulty: "简单"
category: "设计"
tags: ["设计", "数组", "前缀和"]
language: "Python 3"
source: "https://leetcode.cn/problems/range-sum-query-immutable/"
generated: "2026-12-05"
---

# 303. 区域和检索 - 数组不可变

> **难度**：简单　**主题**：设计 · 数组 · 前缀和　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/range-sum-query-immutable/)

## 一、题意与约束

给定一个整数数组 `nums`，处理以下类型的多个查询:

- 计算索引 `left` 和 `right` （包含 `left` 和 `right`）之间的 `nums` 元素的 <strong>和</strong> ，其中 `left <= right`

实现 `NumArray` 类：

- `NumArray(int[] nums)` 使用数组 `nums` 初始化对象

- `int sumRange(int left, int right)` 返回数组 `nums` 中索引 `left` 和 `right` 之间的元素的 <strong>总和</strong> ，包含 `left` 和 `right` 两点（也就是 `nums[left] + nums[left + 1] + ... + nums[right]` )

<strong>示例 1：</strong>

```
输入：
["NumArray", "sumRange", "sumRange", "sumRange"]
[[[-2, 0, 3, -5, 2, -1]], [0, 2], [2, 5], [0, 5]]
输出：
[null, 1, -1, -3]

解释：
NumArray numArray = new NumArray([-2, 0, 3, -5, 2, -1]);
numArray.sumRange(0, 2); // return 1 ((-2) + 0 + 3)
numArray.sumRange(2, 5); // return -1 (3 + (-5) + 2 + (-1)) 
numArray.sumRange(0, 5); // return -3 ((-2) + 0 + 3 + (-5) + 2 + (-1))
```

<strong>提示：</strong>

- `1 <= nums.length <= 10⁴`

- `-10⁵<= nums[i] <= 10⁵`

- `0 <= left <= right < nums.length`

- 最多调用 `10⁴` 次 `sumRange`<strong></strong>方法

## 二、思考过程

先抓住题目的对象与目标：**区域和检索 - 数组不可变**。它被标记为「设计、数组、前缀和」，难度为「简单」。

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
class NumArray:

    def __init__(self, nums: list):
        self.pre = [0]
        for v in nums:
            self.pre.append(self.pre[-1] + v)

    def sumRange(self, left: int, right: int) -> int:
        return self.pre[right + 1] - self.pre[left]
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 5 行：`for v in nums:` |
| 分支 | 0 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 9 行 `return self.pre[right + 1] - self.pre[left]` |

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
    A["读题：区域和检索 - 数组不可变"] --> B["抽象：设计"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **设计** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

