---
title: "2038. 如果相邻两个颜色均相同则删除当前颜色"
problem_id: "2038"
slug: "remove-colored-pieces-if-both-neighbors-are-the-same-color"
difficulty: "中等"
category: "字符串"
tags: ["贪心", "数学", "字符串", "博弈论"]
language: "Python 3"
source: "https://leetcode.cn/problems/remove-colored-pieces-if-both-neighbors-are-the-same-color/"
generated: "2026-12-05"
---

# 2038. 如果相邻两个颜色均相同则删除当前颜色

> **难度**：中等　**主题**：贪心 · 数学 · 字符串 · 博弈论　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/remove-colored-pieces-if-both-neighbors-are-the-same-color/)

## 一、题意与约束

总共有 `n` 个颜色片段排成一列，每个颜色片段要么是 `'A'` 要么是 `'B'` 。给你一个长度为 `n` 的字符串 `colors` ，其中 `colors[i]` 表示第 `i` 个颜色片段的颜色。

Alice 和 Bob 在玩一个游戏，他们 <strong>轮流</strong> 从这个字符串中删除颜色。Alice <strong>先手</strong> 。

- 如果一个颜色片段为 `'A'` 且 <strong>相邻两个颜色</strong> 都是颜色 `'A'` ，那么 Alice 可以删除该颜色片段。Alice <strong>不可以</strong> 删除任何颜色 `'B'` 片段。

- 如果一个颜色片段为 `'B'` 且 <strong>相邻两个颜色</strong> 都是颜色 `'B'` ，那么 Bob 可以删除该颜色片段。Bob <strong>不可以</strong> 删除任何颜色 `'A'` 片段。

- Alice 和 Bob <strong>不能</strong> 从字符串两端删除颜色片段。

- 如果其中一人无法继续操作，则该玩家 <strong>输</strong> 掉游戏且另一玩家 <strong>获胜</strong> 。

假设 Alice 和 Bob 都采用最优策略，如果 Alice 获胜，请返回 `true`，否则 Bob 获胜，返回<em></em>`false`。

<strong>示例 1：</strong>

```
输入：colors = "AAABABB"
输出：true
解释：
AAABABB -> AABABB
Alice 先操作。
她删除从左数第二个 'A' ，这也是唯一一个相邻颜色片段都是 'A' 的 'A' 。

现在轮到 Bob 操作。
Bob 无法执行任何操作，因为没有相邻位置都是 'B' 的颜色片段 'B' 。
因此，Alice 获胜，返回 true 。
```

<strong>示例 2：</strong>

```
输入：colors = "AA"
输出：false
解释：
Alice 先操作。
只有 2 个 'A' 且它们都在字符串的两端，所以她无法执行任何操作。
因此，Bob 获胜，返回 false 。
```

<strong>示例 3：</strong>

```
输入：colors = "ABBBBBBBAAA"
输出：false
解释：
ABBBBBBBAAA -> ABBBBBBBAA
Alice 先操作。
她唯一的选择是删除从右数起第二个 'A' 。

ABBBBBBBAA -> ABBBBBBAA
接下来轮到 Bob 操作。
他有许多选择，他可以选择任何一个 'B' 删除。

然后轮到 Alice 操作，她无法删除任何片段。
所以 Bob 获胜，返回 false 。
```

<strong>提示：</strong>

- `1 <= colors.length <= 10⁵`

- `colors` 只包含字母 `'A'` 和 `'B'`

## 二、思考过程

先抓住题目的对象与目标：**如果相邻两个颜色均相同则删除当前颜色**。它被标记为「贪心、数学、字符串、博弈论」，难度为「中等」。

第一层思考：字符串问题的核心是“前缀/后缀/模式”的复用。哈希、KMP、字典树或后缀结构都是把重复比较压缩成可复用的信息。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **字符串**。形式化建模如下：

字符串 $s=s_0s_1\cdots s_{n-1}$ 的前缀函数定义为
$$\pi[i]=\max\lbrace k<i: s[0..k-1]=s[i-k+1..i]\rbrace.$$
它刻画“既是前缀又是后缀”的最长长度，使模式匹配在均摊 $O(n)$ 内完成。

![字符串结构示意图](../assets/diagrams/string.svg)

*图：前缀复用：预处理模式，文本指针不回溯。*

## 四、算法设计

1. 确定前缀/模式结构
2. 预处理哈希或前缀函数
3. 线性扫描匹配
4. 汇总匹配位置

## 五、代码实现

```python3
class Solution:
    def winnerOfGame(self, colors):
        a=b=0
        for i in range(1,len(colors)-1):
            if colors[i-1]==colors[i]==colors[i+1]:
                if colors[i]=='A': a+=1
                else: b+=1
        return a>b
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 4 行：`for i in range(1,len(colors)-1):` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 8 行 `return a>b` |

代码的骨架是“维护 字符串 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

前缀函数保持“最长真前缀等于后缀”的定义；失配时沿 border 链回退不会跳过可行长度。

## 八、复杂度分析

- **时间**：O(n)（一次扫描）或 O(n log n)
- **空间**：O(n)（前缀/后缀结构）

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 空串
- 大小写与字符集
- 前缀函数下标偏移

## 十、算法地图

```mermaid
flowchart LR
    A["读题：如果相邻两个颜色均相同则删除当前颜色"] --> B["抽象：字符串"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **字符串** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

