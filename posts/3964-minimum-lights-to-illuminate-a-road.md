---
title: "3964. 照亮道路的最少灯泡数"
problem_id: "3964"
slug: "minimum-lights-to-illuminate-a-road"
difficulty: "中等"
category: "数组与序列"
tags: ["数组", "前缀和"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-lights-to-illuminate-a-road/"
generated: "2026-12-04"
---

# 3964. 照亮道路的最少灯泡数

> **难度**：中等　**主题**：数组 · 前缀和　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-lights-to-illuminate-a-road/)

## 一、题意与约束

给你一个长度为 `n` 的整数数组 `lights`，表示一条路上从 0 到 `n - 1` 有 `n` 个位置。

对于每个位置 `i`：

- 如果 `lights[i] = v`，其中 `v > 0`，则在位置 `i` 有一个正常工作的灯泡，它 <strong>照亮</strong>从 `max(0, i - v)` 到 `min(n - 1, i + v)`（包含边界）的每个位置。

- 如果 `lights[i] = 0`，则在位置 `i` 没有正常工作的灯泡。

如果一个位置被 <strong>至少</strong>一个正常工作的灯泡照亮，则该位置是 <strong>可见的</strong>。

你可以在 <strong>任意</strong>位置安装 <strong>额外的</strong>灯泡。每个安装在位置 `j` 的额外灯泡将<strong>照亮</strong>从 `max(0, j - 1)` 到 `min(n - 1, j + 1)`（包含边界）的位置。

返回使路上 <strong>每个</strong>位置都可见所需安装的最少额外灯泡数量。

<strong>示例 1：</strong>

<strong>输入：</strong> lights = [0,0,0,0]

<strong>输出：</strong> 2

<strong>解释：</strong>

一种最优放置方案是：

- 在位置 1 安装一个额外的灯泡，照亮位置 `[0, 1, 2]`。

- 在位置 3 安装一个额外的灯泡，照亮位置 `[2, 3]`。

因此，所需的最少额外灯泡数量为 2。

<strong>示例 2：</strong>

<strong>输入：</strong> lights = [0,0,0,2,0]

<strong>输出：</strong> 1

<strong>解释：</strong>

- 因为 `lights[3] = 2`，所以位置 3 正常工作的灯泡照亮了位置 `[1, 2, 3, 4]`。

- 在位置 1 安装一个额外的灯泡照亮了位置 `[0, 1, 2]`，使每个位置都可见。

- 因此，所需的最少额外灯泡数量为 1。

<strong>提示：</strong>

- `1 <= n == lights.length <= 10⁵`

- `0 <= lights[i] <= n`

## 二、思考过程

先抓住题目的对象与目标：**照亮道路的最少灯泡数**。它被标记为「数组、前缀和」，难度为「中等」。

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
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)
        for i, v in enumerate(lights):
            if v > 0:
                a = max(0, i - v); b = min(n - 1, i + v)
                diff[a] += 1; diff[b + 1] -= 1
        covered = [False] * n
        cur = 0
        for i in range(n):
            cur += diff[i]
            covered[i] = cur > 0
        ans = 0; i = 0
        while i < n:
            if covered[i]:
                i += 1; continue
            pos = min(i + 1, n - 1)
            ans += 1
            i = pos + 2
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 5 行：`for i, v in enumerate(lights):` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 21 行 `return ans` |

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
    A["读题：照亮道路的最少灯泡数"] --> B["抽象：数组与序列"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数组与序列** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

