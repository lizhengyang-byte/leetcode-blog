---
title: "2024. 考试的最大困扰度"
problem_id: "2024"
slug: "maximize-the-confusion-of-an-exam"
difficulty: "中等"
category: "二分查找"
tags: ["字符串", "二分查找", "前缀和", "滑动窗口"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximize-the-confusion-of-an-exam/"
generated: "2026-12-05"
---

# 2024. 考试的最大困扰度

> **难度**：中等　**主题**：字符串 · 二分查找 · 前缀和 · 滑动窗口　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximize-the-confusion-of-an-exam/)

## 一、题意与约束

一位老师正在出一场由 `n` 道判断题构成的考试，每道题的答案为 true （用 `'T'` 表示）或者 false （用 `'F'` 表示）。老师想增加学生对自己做出答案的不确定性，方法是 <strong>最大化</strong>有 <strong>连续相同</strong> 结果的题数。（也就是连续出现 true 或者连续出现 false）。

给你一个字符串 `answerKey` ，其中 `answerKey[i]` 是第 `i` 个问题的正确结果。除此以外，还给你一个整数 `k` ，表示你能进行以下操作的最多次数：

- 每次操作中，将问题的正确答案改为 `'T'` 或者 `'F'` （也就是将 `answerKey[i]` 改为 `'T'` 或者 `'F'` ）。

请你返回在不超过 `k` 次操作的情况下，<strong>最大</strong> 连续 `'T'` 或者 `'F'` 的数目。

<strong>示例 1：</strong>

```
输入：answerKey = "TTFF", k = 2
输出：4
解释：我们可以将两个 'F' 都变为 'T' ，得到 answerKey = "TTTT" 。
总共有四个连续的 'T' 。
```

<strong>示例 2：</strong>

```
输入：answerKey = "TFFT", k = 1
输出：3
解释：我们可以将最前面的 'T' 换成 'F' ，得到 answerKey = "FFFT" 。
或者，我们可以将第二个 'T' 换成 'F' ，得到 answerKey = "TFFF" 。
两种情况下，都有三个连续的 'F' 。
```

<strong>示例 3：</strong>

```
输入：answerKey = "TTFTTFTT", k = 1
输出：5
解释：我们可以将第一个 'F' 换成 'T' ，得到 answerKey = "TTTTTFTT" 。
或者我们可以将第二个 'F' 换成 'T' ，得到 answerKey = "TTFTTTTT" 。
两种情况下，都有五个连续的 'T' 。
```

<strong>提示：</strong>

- `n == answerKey.length`

- `1 <= n <= 5 * 10⁴`

- `answerKey[i]` 要么是 `'T'` ，要么是 `'F'`

- `1 <= k <= n`

## 二、思考过程

先抓住题目的对象与目标：**考试的最大困扰度**。它被标记为「字符串、二分查找、前缀和、滑动窗口」，难度为「中等」。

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
    def maxConsecutiveAnswers(self, answerKey, k):
        def best(ch):
            l=0; cnt=0; mx=0
            for r,c in enumerate(answerKey):
                if c!=ch: cnt+=1
                while cnt>k:
                    if answerKey[l]!=ch: cnt-=1
                    l+=1
                mx=max(mx,r-l+1)
            return mx
        return max(best('T'),best('F'))
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 5 行：`for r,c in enumerate(answerKey):` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 11 行 `return mx`；第 12 行 `return max(best('T'),best('F'))` |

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
    A["读题：考试的最大困扰度"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

