---
title: "2002. 两个回文子序列长度的最大乘积"
problem_id: "2002"
slug: "maximum-product-of-the-length-of-two-palindromic-subsequences"
difficulty: "中等"
category: "动态规划"
tags: ["位运算", "字符串", "动态规划", "回溯", "位掩码"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-product-of-the-length-of-two-palindromic-subsequences/"
generated: "2026-12-05"
---

# 2002. 两个回文子序列长度的最大乘积

> **难度**：中等　**主题**：位运算 · 字符串 · 动态规划 · 回溯 · 位掩码　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-product-of-the-length-of-two-palindromic-subsequences/)

## 一、题意与约束

给你一个字符串 `s` ，请你找到 `s` 中两个 <strong>不相交回文子序列</strong> ，使得它们长度的 <strong>乘积最大</strong> 。两个子序列在原字符串中如果没有任何相同下标的字符，则它们是 <strong>不相交</strong> 的。

请你返回两个回文子序列长度可以达到的<strong>最大乘积</strong> 。

<strong>子序列</strong> 指的是从原字符串中删除若干个字符（可以一个也不删除）后，剩余字符不改变顺序而得到的结果。如果一个字符串从前往后读和从后往前读一模一样，那么这个字符串是一个 <strong>回文字符串</strong> 。

<strong>示例 1：</strong>

![example-1](https://assets.leetcode.com/uploads/2021/08/24/two-palindromic-subsequences.png)

```
输入：s = "leetcodecom"
输出：9
解释：最优方案是选择 "ete" 作为第一个子序列，"cdc" 作为第二个子序列。
它们的乘积为 3 * 3 = 9 。
```

<strong>示例 2：</strong>

```
输入：s = "bb"
输出：1
解释：最优方案为选择 "b" （第一个字符）作为第一个子序列，"b" （第二个字符）作为第二个子序列。
它们的乘积为 1 * 1 = 1 。
```

<strong>示例 3：</strong>

```
输入：s = "accbcaxxcxx"
输出：25
解释：最优方案为选择 "accca" 作为第一个子序列，"xxcxx" 作为第二个子序列。
它们的乘积为 5 * 5 = 25 。
```

<strong>提示：</strong>

- `2 <= s.length <= 12`

- `s` 只含有小写英文字母。

## 二、思考过程

先抓住题目的对象与目标：**两个回文子序列长度的最大乘积**。它被标记为「位运算、字符串、动态规划、回溯」，难度为「中等」。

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
    def maxProduct(self, s):
        n=len(s)
        def lps(t):
            L=len(t)
            if L==0: return 0
            dp=[[0]*L for _ in range(L)]
            for i in range(L-1,-1,-1):
                dp[i][i]=1
                for j in range(i+1,L):
                    if t[i]==t[j]: dp[i][j]=dp[i+1][j-1]+2
                    else: dp[i][j]=max(dp[i+1][j],dp[i][j-1])
            return dp[0][L-1]
        best=0
        for m in range(1,1<<n):
            a=''.join(s[i] for i in range(n) if m>>i&1)
            if a!=a[::-1]: continue
            b=''.join(s[i] for i in range(n) if not (m>>i&1))
            best=max(best,len(a)*lps(b))
        return best
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 7 行：`dp=[[0]*L for _ in range(L)]` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 6 行 `if L==0: return 0`；第 13 行 `return dp[0][L-1]` |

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
    A["读题：两个回文子序列长度的最大乘积"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

