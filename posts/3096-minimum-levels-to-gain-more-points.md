---
title: "3096. 得到更多分数的最少关卡数目"
problem_id: "3096"
slug: "minimum-levels-to-gain-more-points"
difficulty: "中等"
category: "数组与序列"
tags: ["数组", "前缀和"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-levels-to-gain-more-points/"
generated: "2026-12-04"
---

# 3096. 得到更多分数的最少关卡数目

> **难度**：中等　**主题**：数组 · 前缀和　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-levels-to-gain-more-points/)

## 一、题意与约束

给你一个长度为 `n` 的二进制数组 `possible` 。

Alice 和 Bob 正在玩一个有 `n` 个关卡的游戏，游戏中有一些关卡是 <strong>困难</strong> 模式，其他的关卡是 <strong>简单</strong> 模式。如果 `possible[i] == 0` ，那么第 `i` 个关卡是 <strong>困难</strong> 模式，两个玩家 <strong>都不可能</strong> 通过。一个玩家通过一个简单模式的关卡可以获得 `1` 分，遇到困难模式的关卡将失去 `1` 分。

游戏的一开始，Alice 将从第 `0` 级开始 <strong>按顺序</strong> 完成一些关卡，然后 Bob 会完成剩下的所有关卡。

假设两名玩家都采取最优策略，目的是 <strong>最大化</strong> 自己的得分，Alice 想知道自己 <strong>最少</strong> 需要完成多少个关卡，才能获得比 Bob 更多的分数。

请你返回 Alice 获得比 Bob 更多的分数所需要完成的 <strong>最少</strong> 关卡数目，如果 <strong>无法</strong> 达成，那么返回 `-1` 。

<strong>注意</strong>，每个玩家都至少需要完成 `1` 个关卡。

<strong>示例 1：</strong>

<strong>输入：</strong>possible = [1,0,1,0]

<strong>输出：</strong>1

<strong>解释：</strong>

我们来看一下 Alice 可以完成的关卡数目：

- 如果 Alice 只完成关卡 0 ，Bob 完成剩下的所有关卡，那么 Alice 获得 1 分，Bob 获得 -1 + 1 - 1 = -1 分。

- 如果 Alice 完成到关卡 1 ，Bob 完成剩下的所有关卡，那么 Alice 获得 1 - 1 = 0 分，Bob 获得 1 - 1 = 0 分。

- 如果 Alice 完成到关卡 2 ，Bob 完成剩下的所有关卡，那么 Alice 获得 1 - 1 + 1 = 1 分，Bob 获得 -1 分。

Alice 需要完成至少一个关卡获得更多的分数。

<strong>示例 2：</strong>

<strong>输入：</strong>possible = [1,1,1,1,1]

<strong>输出：</strong>3

<strong>解释：</strong>

我们来看一下 Alice 可以完成的关卡数目：

- 如果 Alice 只完成关卡 0 ，Bob 完成剩下的所有关卡，那么 Alice 获得 1 分，Bob 获得 4 分。

- 如果 Alice 完成到关卡 1 ，Bob 完成剩下的所有关卡，那么 Alice 获得 2 分，Bob 获得 3 分。

- 如果 Alice 完成到关卡 2 ，Bob 完成剩下的所有关卡，那么 Alice 获得 3 分，Bob 获得 2 分。

- 如果 Alice 完成到关卡 3 ，Bob 完成剩下的所有关卡，那么 Alice 获得 4 分，Bob 获得 1 分。

Alice 需要完成至少三个关卡获得更多的分数。

<strong>示例 3：</strong>

<strong>输入：</strong>possible = [0,0]

<strong>输出：</strong>-1

<strong>解释：</strong>

两名玩家只能各完成 1 个关卡，Alice 完成关卡 0 得到 -1 分，Bob 完成关卡 1 得到 -1 分。两名玩家得分相同，所以 Alice 无法得到更多分数。

<strong>提示：</strong>

- `2 <= n == possible.length <= 10⁵`

- `possible[i]` 要么是 `0` 要么是 `1` 。

## 二、思考过程

先抓住题目的对象与目标：**得到更多分数的最少关卡数目**。它被标记为「数组、前缀和」，难度为「中等」。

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
    def minimumLevels(self, possible):
        tot=sum(1 if v==1 else -1 for v in possible); cur=0; n=len(possible)
        for i,v in enumerate(possible[:-1]):
            cur+=(1 if v==1 else -1)
            if cur>tot-cur: return i+1
        return -1
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 3 行：`tot=sum(1 if v==1 else -1 for v in possible); cur=0; n=len(possible)` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 6 行 `if cur>tot-cur: return i+1`；第 7 行 `return -1` |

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
    A["读题：得到更多分数的最少关卡数目"] --> B["抽象：数组与序列"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数组与序列** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

