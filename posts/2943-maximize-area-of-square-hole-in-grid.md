---
title: "2943. 最大化网格图中正方形空洞的面积"
problem_id: "2943"
slug: "maximize-area-of-square-hole-in-grid"
difficulty: "中等"
category: "排序与选择"
tags: ["数组", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximize-area-of-square-hole-in-grid/"
generated: "2026-12-04"
---

# 2943. 最大化网格图中正方形空洞的面积

> **难度**：中等　**主题**：数组 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximize-area-of-square-hole-in-grid/)

## 一、题意与约束

给你两个整数 `n` 和 `m`，以及两个整数数组 `hBars` 和 `vBars`。网格由 `n + 2` 条水平线和 `m + 2` 条竖直线组成，形成 1x1 的单元格。网格中的线条从 `1` 开始编号。

你可以从 `hBars` 中 <strong>删除</strong> 一些水平线条，并从 `vBars` 中删除一些竖直线条。注意，其他线条是固定的，无法删除。

返回一个整数表示移除一些线条（可以不移除任何线条）后，网格中<strong>正方形空洞的最大面积</strong>。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2023/11/05/screenshot-from-2023-11-05-22-40-25.png)

<strong>输入:</strong>n = 2, m = 1, hBars = [2,3], vBars = [2]

<strong>输出:</strong>4

<strong>解释:</strong>

左侧图片展示了网格的初始状态。水平线是 `[1,2,3,4]`，竖直线是 `[1,2,3]`。

构造最大正方形空洞的一种方法是移除水平线 2 和竖直线 2。

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2023/11/04/screenshot-from-2023-11-04-17-01-02.png)

<strong>输入:</strong>n = 1, m = 1, hBars = [2], vBars = [2]

<strong>输出:</strong>4

<strong>解释:</strong>

移除水平线 2 和竖直线 2，可以得到最大正方形空洞。

<strong>示例 3：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/03/12/unsaved-image-2.png)

<strong>输入:</strong>n = 2, m = 3, hBars = [2,3], vBars = [2,4]

<strong>输出:</strong>4

<strong>解释:</strong>

构造最大正方形空洞的一种方法是移除水平线 3 和竖直线 4。

<strong>提示：</strong>

- `1 <= n <= 10⁹`

- `1 <= m <= 10⁹`

- `1 <= hBars.length <= 100`

- `2 <= hBars[i] <= n + 1`

- `1 <= vBars.length <= 100`

- `2 <= vBars[i] <= m + 1`

- `hBars` 中所有值互不相同。

- `vBars` 中所有值互不相同。

## 二、思考过程

先抓住题目的对象与目标：**最大化网格图中正方形空洞的面积**。它被标记为「数组、排序」，难度为「中等」。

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
class Solution:
    def maximizeSquareHoleArea(self, n, m, hBars, vBars):
        def run(a):
            a=sorted(a); best=cur=1
            for i in range(1,len(a)):
                if a[i]-a[i-1]==1: cur+=1
                else: cur=1
                best=max(best,cur)
            return best+1
        k=min(run(hBars),run(vBars))
        return k*k
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 5 行：`for i in range(1,len(a)):` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 9 行 `return best+1`；第 11 行 `return k*k` |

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
    A["读题：最大化网格图中正方形空洞的面积"] --> B["抽象：排序与选择"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **排序与选择** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

