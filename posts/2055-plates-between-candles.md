---
title: "2055. 蜡烛之间的盘子"
problem_id: "2055"
slug: "plates-between-candles"
difficulty: "中等"
category: "二分查找"
tags: ["数组", "字符串", "二分查找", "前缀和"]
language: "Python 3"
source: "https://leetcode.cn/problems/plates-between-candles/"
generated: "2026-12-05"
---

# 2055. 蜡烛之间的盘子

> **难度**：中等　**主题**：数组 · 字符串 · 二分查找 · 前缀和　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/plates-between-candles/)

## 一、题意与约束

给你一个长桌子，桌子上盘子和蜡烛排成一列。给你一个下标从 <strong>0</strong> 开始的字符串 `s` ，它只包含字符 `'*'` 和 `'|'` ，其中 `'*'` 表示一个 <strong>盘子</strong> ，`'|'` 表示一支 <strong>蜡烛</strong> 。

同时给你一个下标从 <strong>0</strong> 开始的二维整数数组 `queries` ，其中 `queries[i] = [left<sub>i</sub>, right<sub>i</sub>]` 表示 <strong>子字符串</strong> `s[left<sub>i</sub>...right<sub>i</sub>]` （<strong>包含左右端点的字符</strong>）。对于每个查询，你需要找到 <strong>子字符串中</strong> 在 <strong>两支蜡烛之间</strong> 的盘子的 <strong>数目</strong> 。如果一个盘子在 <strong>子字符串中</strong> 左边和右边 <strong>都</strong> 至少有一支蜡烛，那么这个盘子满足在 <strong>两支蜡烛之间</strong> 。

- 比方说，`s = "||**||**|*"` ，查询 `[3, 8]` ，表示的是子字符串 `"*||**|"` 。子字符串中在两支蜡烛之间的盘子数目为 `2` ，子字符串中右边两个盘子在它们左边和右边 <strong>都</strong>至少有一支蜡烛。

请你返回一个整数数组 `answer` ，其中 `answer[i]` 是第 `i` 个查询的答案。

<strong>示例 1:</strong>

![ex-1](https://assets.leetcode.com/uploads/2021/10/04/ex-1.png)

```
输入：s = "**|**|***|", queries = [[2,5],[5,9]]
输出：[2,3]
解释：
- queries[0] 有两个盘子在蜡烛之间。
- queries[1] 有三个盘子在蜡烛之间。
```

<strong>示例 2:</strong>

![ex-2](https://assets.leetcode.com/uploads/2021/10/04/ex-2.png)

```
输入：s = "***|**|*****|**||**|*", queries = [[1,17],[4,5],[14,17],[5,11],[15,16]]
输出：[9,0,0,0,0]
解释：
- queries[0] 有 9 个盘子在蜡烛之间。
- 另一个查询没有盘子在蜡烛之间。
```

<strong>提示：</strong>

- `3 <= s.length <= 10⁵`

- `s` 只包含字符 `'*'` 和 `'|'` 。

- `1 <= queries.length <= 10⁵`

- `queries[i].length == 2`

- `0 <= left<sub>i</sub><= right<sub>i</sub>< s.length`

## 二、思考过程

先抓住题目的对象与目标：**蜡烛之间的盘子**。它被标记为「数组、字符串、二分查找、前缀和」，难度为「中等」。

第一层思考：答案空间具有单调性：若某个候选可行，则比它更保守的候选也可行（或反之）。于是不必逐项枚举，只需维护一个始终包含答案的区间。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **二分查找**。形式化建模如下：

设候选域为有序集合 $A$，谓词 $P:A\to\lbrace 0,1\rbrace$ 单调：$P(x)=1\Rightarrow P(y)=1\ (y\ge x)$。二分维护区间 $[L,R]$，并保持“答案始终在区间内”的不变量：
$$L\le x^{*}<R,\qquad mid=\left\lfloor\frac{L+R}{2}\right\rfloor.$$
每轮排除一半，区间长度满足 $R-L\le 2^{-t}(R_0-L_0)$，故至多 $O(\log n)$ 轮。

![二分查找结构示意图](../assets/diagrams/binary.svg)

*图：区间折半：每轮排除一半候选。*

## 四、算法设计

1. 确定单调谓词
2. 设定闭/半开区间
3. 循环折半并保持不变量
4. 返回边界答案

## 五、代码实现

```python3
class Solution:
    def platesBetweenCandles(self, s, queries):
        n=len(s)
        pre=[0]*(n)
        c=0
        for i,ch in enumerate(s):
            if ch=='*': c+=1
            pre[i]=c
        left=[-1]*n; l=-1
        for i in range(n):
            if s[i]=='|': l=i
            left[i]=l
        right=[-1]*n; r=-1
        for i in range(n-1,-1,-1):
            if s[i]=='|': r=i
            right[i]=r
        ans=[]
        for a,b in queries:
            lc=right[a]; rc=left[b]
            if lc==-1 or rc==-1 or lc>=rc: ans.append(0)
            else: ans.append(pre[rc]-pre[lc])
        return ans
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 6 行：`for i,ch in enumerate(s):` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 22 行 `return ans` |

代码的骨架是“维护 二分查找 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

不变量：答案始终位于当前区间。折半时被排除的一半不可能含答案，归纳得区间收敛到唯一答案。

## 八、复杂度分析

- **时间**：O(log n) 量级（每次把候选区间折半）
- **空间**：O(1) 或 O(log n)（取决于是否保留辅助数组）

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 区间取闭还是半开
- `mid` 是否可能死循环
- 谓词等号边界

## 十、算法地图

```mermaid
flowchart LR
    A["读题：蜡烛之间的盘子"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

