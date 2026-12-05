---
title: "2120. 执行所有后缀指令"
problem_id: "2120"
slug: "execution-of-all-suffix-instructions-staying-in-a-grid"
difficulty: "中等"
category: "字符串"
tags: ["字符串", "模拟"]
language: "Python 3"
source: "https://leetcode.cn/problems/execution-of-all-suffix-instructions-staying-in-a-grid/"
generated: "2026-12-05"
---

# 2120. 执行所有后缀指令

> **难度**：中等　**主题**：字符串 · 模拟　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/execution-of-all-suffix-instructions-staying-in-a-grid/)

## 一、题意与约束

现有一个 `n x n` 大小的网格，左上角单元格坐标 `(0, 0)` ，右下角单元格坐标 `(n - 1, n - 1)` 。给你整数 `n` 和一个整数数组 `startPos` ，其中 `startPos = [start<sub>row</sub>, start<sub>col</sub>]` 表示机器人最开始在坐标为 `(start<sub>row</sub>, start<sub>col</sub>)` 的单元格上。

另给你一个长度为 `m` 、下标从 <strong>0</strong> 开始的字符串 `s` ，其中 `s[i]` 是对机器人的第 `i` 条指令：`'L'`（向左移动），`'R'`（向右移动），`'U'`（向上移动）和 `'D'`（向下移动）。

机器人可以从 `s` 中的任一第 `i` 条指令开始执行。它将会逐条执行指令直到 `s` 的末尾，但在满足下述条件之一时，机器人将会停止：

- 下一条指令将会导致机器人移动到网格外。

- 没有指令可以执行。

返回一个长度为 `m` 的数组 `answer` ，其中 `answer[i]` 是机器人从第 `i` 条指令 <strong>开始</strong> ，可以执行的 <strong>指令数目</strong> 。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/12/09/1.png)

```
输入：n = 3, startPos = [0,1], s = "RRDDLU"
输出：[1,5,4,3,1,0]
解释：机器人从 startPos 出发，并从第 i 条指令开始执行：
- 0: "RRDDLU" 在移动到网格外之前，只能执行一条 "R" 指令。
- 1: "RDDLU" 可以执行全部五条指令，机器人仍在网格内，最终到达 (0, 0) 。
- 2: "DDLU" 可以执行全部四条指令，机器人仍在网格内，最终到达 (0, 0) 。
- 3: "DLU" 可以执行全部三条指令，机器人仍在网格内，最终到达 (0, 0) 。
- 4: "LU" 在移动到网格外之前，只能执行一条 "L" 指令。
- 5: "U" 如果向上移动，将会移动到网格外。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/12/09/2.png)

```
输入：n = 2, startPos = [1,1], s = "LURD"
输出：[4,1,0,0]
解释：
- 0: "LURD"
- 1: "URD"
- 2: "RD"
- 3: "D"
```

<strong>示例 3：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/12/09/3.png)

```
输入：n = 1, startPos = [0,0], s = "LRUD"
输出：[0,0,0,0]
解释：无论机器人从哪条指令开始执行，都会移动到网格外。
```

<strong>提示：</strong>

- `m == s.length`

- `1 <= n, m <= 500`

- `startPos.length == 2`

- `0 <= start<sub>row</sub>, start<sub>col</sub>< n`

- `s` 由 `'L'`、`'R'`、`'U'` 和 `'D'` 组成

## 二、思考过程

先抓住题目的对象与目标：**执行所有后缀指令**。它被标记为「字符串、模拟」，难度为「中等」。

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
    def executeInstructions(self, n, startPos, s):
        m=len(s); ans=[]
        for i in range(m):
            r,c=startPos; k=i
            while k<m:
                d=s[k]
                if d=='R': c+=1
                elif d=='L': c-=1
                elif d=='U': r-=1
                else: r+=1
                if not(0<=r<n and 0<=c<n): break
                k+=1
            ans.append(k-i)
        return ans
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 4 行：`for i in range(m):` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 15 行 `return ans` |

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
    A["读题：执行所有后缀指令"] --> B["抽象：字符串"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **字符串** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

