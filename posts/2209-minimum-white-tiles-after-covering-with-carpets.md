---
title: "2209. 用地毯覆盖后的最少白色砖块"
problem_id: "2209"
slug: "minimum-white-tiles-after-covering-with-carpets"
difficulty: "困难"
category: "动态规划"
tags: ["字符串", "动态规划", "前缀和"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-white-tiles-after-covering-with-carpets/"
generated: "2026-12-05"
---

# 2209. 用地毯覆盖后的最少白色砖块

> **难度**：困难　**主题**：字符串 · 动态规划 · 前缀和　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-white-tiles-after-covering-with-carpets/)

## 一、题意与约束

给你一个下标从<strong>0</strong> 开始的 <strong>二进制</strong> 字符串 `floor` ，它表示地板上砖块的颜色。

- `floor[i] = '0'` 表示地板上第 `i` 块砖块的颜色是 <strong>黑色</strong> 。

- `floor[i] = '1'` 表示地板上第 `i` 块砖块的颜色是 <strong>白色</strong> 。

同时给你 `numCarpets` 和 `carpetLen` 。你有 `numCarpets` 条 <strong>黑色</strong> 的地毯，每一条 <strong>黑色</strong> 的地毯长度都为 `carpetLen` 块砖块。请你使用这些地毯去覆盖砖块，使得未被覆盖的剩余 <strong>白色</strong> 砖块的数目 <strong>最小</strong> 。地毯相互之间可以覆盖。

请你返回没被覆盖的白色砖块的 <strong>最少</strong> 数目。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/02/10/ex1-1.png)

```
输入：floor = "10110101", numCarpets = 2, carpetLen = 2
输出：2
解释：
上图展示了剩余 2 块白色砖块的方案。
没有其他方案可以使未被覆盖的白色砖块少于 2 块。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/02/10/ex2.png)

```
输入：floor = "11111", numCarpets = 2, carpetLen = 3
输出：0
解释：
上图展示了所有白色砖块都被覆盖的一种方案。
注意，地毯相互之间可以覆盖。
```

<strong>提示：</strong>

- `1 <= carpetLen <= floor.length <= 1000`

- `floor[i]` 要么是 `'0'` ，要么是 `'1'` 。

- `1 <= numCarpets <= 1000`

## 二、思考过程

先抓住题目的对象与目标：**用地毯覆盖后的最少白色砖块**。它被标记为「字符串、动态规划、前缀和」，难度为「困难」。

第一层思考：把“求一个最优值/方案数”转成“求一组状态的值”。先确定最后一步从哪里来，再倒推状态转移；用表格保存重叠子问题的答案，避免重复搜索。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **动态规划**。形式化建模如下：

设状态集合为 $S$，$dp[s]$ 表示到达状态 $s$ 的最优值或方案数。转移写作
$$dp[s]=\operatorname*{opt}_{t\in \operatorname{pre}(s)}\lbrace dp[t]\oplus w(t,s)\rbrace,$$
其中 $\operatorname{pre}(s)$ 是前驱集合，$\oplus$ 依题意取加、取最小或计数相加。初始状态满足 $dp[s_0]=base$，最终答案是目标状态的值。

![动态规划结构示意图](../assets/diagrams/dp.svg)

*图：状态依赖图：先算前驱，再算当前状态。*

## 四、算法设计

1. 定义状态与答案的对应关系
2. 写出转移方程和初值
3. 按依赖顺序递推
4. 从目标状态取答案

## 五、代码实现

```python3

class Solution:
    def minimumWhiteTiles(self, floor: str, numCarpets: int, carpetLen: int) -> int:
        n = len(floor)
        if numCarpets * carpetLen >= n:
            return 0
        w = [1 if c == '1' else 0 for c in floor]
        prev = [0] * (n + 1)
        for i in range(1, n + 1):
            prev[i] = prev[i - 1] + w[i - 1]
        for _ in range(numCarpets):
            cur = [0] * (n + 1)
            for i in range(1, n + 1):
                a = cur[i - 1] + w[i - 1]
                p = i - carpetLen
                if p < 0:
                    p = 0
                b = prev[p]
                cur[i] = a if a < b else b
            prev = cur
        return prev[n]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 7 行：`w = [1 if c == '1' else 0 for c in floor]` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 6 行 `return 0`；第 21 行 `return prev[n]` |

代码的骨架是“维护 动态规划 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

归纳假设：所有前驱状态的最优值已正确。转移枚举了到达当前状态的最后一步，故不漏解；取最优或计数相加保持最优性/计数完备性。

## 八、复杂度分析

- **时间**：O(状态数 × 单状态转移数)，常见为 O(n)、O(n²) 或 O(n·W)
- **空间**：O(状态数)，可用滚动数组压缩

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 初始化是否覆盖空状态/长度为 1 的状态
- 转移顺序是否保证前驱先算
- 答案取最大值还是计数相加

## 十、算法地图

```mermaid
flowchart LR
    A["读题：用地毯覆盖后的最少白色砖块"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

