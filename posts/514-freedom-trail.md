---
title: "514. 自由之路"
problem_id: "514"
slug: "freedom-trail"
difficulty: "困难"
category: "动态规划"
tags: ["深度优先搜索", "广度优先搜索", "字符串", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/freedom-trail/"
generated: "2026-12-05"
---

# 514. 自由之路

> **难度**：困难　**主题**：深度优先搜索 · 广度优先搜索 · 字符串 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/freedom-trail/)

## 一、题意与约束

电子游戏“辐射4”中，任务 <strong>“通向自由”</strong> 要求玩家到达名为 “<strong>Freedom Trail Ring”</strong> 的金属表盘，并使用表盘拼写特定关键词才能开门。

给定一个字符串 `ring` ，表示刻在外环上的编码；给定另一个字符串 `key` ，表示需要拼写的关键词。您需要算出能够拼写关键词中所有字符的<strong>最少</strong>步数。

最初，<strong>ring</strong>的第一个字符与 `12:00` 方向对齐。您需要顺时针或逆时针旋转 `ring` 以使 <strong>key</strong>的一个字符在 `12:00` 方向对齐，然后按下中心按钮，以此逐个拼写完 <strong>`key`</strong>中的所有字符。

旋转 `ring`<strong></strong>拼出 key 字符 `key[i]`<strong></strong>的阶段中：

- 您可以将 <strong>ring</strong>顺时针或逆时针旋转 <strong>一个位置</strong>，计为1步。旋转的最终目的是将字符串 <strong>`ring`</strong>的一个字符与 `12:00` 方向对齐，并且这个字符必须等于字符 <strong>`key[i]`。</strong>

- 如果字符 <strong>`key[i]`</strong>已经对齐到12:00方向，您需要按下中心按钮进行拼写，这也将算作 <strong>1 步</strong>。按完之后，您可以开始拼写 <strong>key</strong>的下一个字符（下一阶段）, 直至完成所有拼写。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2018/10/22/ring.jpg)

```
输入: ring = "godding", key = "gd"
输出: 4
解释:
 对于 key 的第一个字符 'g'，已经在正确的位置, 我们只需要1步来拼写这个字符。 
 对于 key 的第二个字符 'd'，我们需要逆时针旋转 ring "godding" 2步使它变成 "ddinggo"。
 当然, 我们还需要1步进行拼写。
 因此最终的输出是 4。
```

<strong>示例 2:</strong>

```
输入: ring = "godding", key = "godding"
输出: 13
```

<strong>提示：</strong>

- `1 <= ring.length, key.length <= 100`

- `ring` 和 `key` 只包含小写英文字母

- <strong>保证</strong> 字符串 `key` 一定可以由字符串 `ring` 旋转拼出

## 二、思考过程

先抓住题目的对象与目标：**自由之路**。它被标记为「深度优先搜索、广度优先搜索、字符串、动态规划」，难度为「困难」。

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
from collections import deque

class Solution:
    def findRotateSteps(self, ring: str, key: str) -> int:
        n = len(ring)
        pos = {}
        for i, ch in enumerate(ring):
            pos.setdefault(ch, []).append(i)
        memo = {}
        def dist(a, b):
            d = abs(a - b)
            return min(d, n - d)
        def dfs(i, k):
            if k == len(key):
                return 0
            if (i, k) in memo:
                return memo[(i, k)]
            best = float('inf')
            for j in pos[key[k]]:
                best = min(best, dist(i, j) + 1 + dfs(j, k + 1))
            memo[(i, k)] = best
            return best
        return dfs(0, 0)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 7 行：`for i, ch in enumerate(ring):` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；哈希容器去重/索引；队列控制搜索顺序；搜索函数展开状态空间 |
| 返回 | 第 12 行 `return min(d, n - d)`；第 15 行 `return 0` |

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
    A["读题：自由之路"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

