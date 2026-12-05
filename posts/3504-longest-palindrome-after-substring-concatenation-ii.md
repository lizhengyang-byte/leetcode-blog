---
title: "3504. 子字符串连接后的最长回文串 II"
problem_id: "3504"
slug: "longest-palindrome-after-substring-concatenation-ii"
difficulty: "困难"
category: "动态规划"
tags: ["双指针", "字符串", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/longest-palindrome-after-substring-concatenation-ii/"
generated: "2026-12-05"
---

# 3504. 子字符串连接后的最长回文串 II

> **难度**：困难　**主题**：双指针 · 字符串 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/longest-palindrome-after-substring-concatenation-ii/)

## 一、题意与约束

给你两个字符串 `s` 和 `t`。

你可以从 `s` 中选择一个子串（可以为空）以及从 `t` 中选择一个子串（可以为空），然后将它们<strong>按顺序</strong>连接，得到一个新的字符串。

返回可以由上述方法构造出的<strong>最长</strong> 回文串的长度。

<strong>回文串</strong> 是指正着读和反着读都相同的字符串。

<strong>子字符串</strong>是指字符串中的一个连续字符序列。

<strong>示例 1：</strong>

<strong>输入：</strong> s = "a", t = "a"

<strong>输出：</strong> 2

<strong>解释：</strong>

从 `s` 中选择 `"a"`，从 `t` 中选择 `"a"`，拼接得到 `"aa"`，这是一个长度为 2 的回文串。

<strong>示例 2：</strong>

<strong>输入：</strong> s = "abc", t = "def"

<strong>输出：</strong> 1

<strong>解释：</strong>

由于两个字符串的所有字符都不同，最长的回文串只能是任意一个单独的字符，因此答案是 1。

<strong>示例 3：</strong>

<strong>输入：</strong> s = "b", t = "aaaa"

<strong>输出：</strong> 4

<strong>解释：</strong>

可以选择 `"aaaa"` 作为回文串，其长度为 4。

<strong>示例 4：</strong>

<strong>输入：</strong> s = "abcde", t = "ecdba"

<strong>输出：</strong> 5

<strong>解释：</strong>

从 `s` 中选择 `"abc"`，从 `t` 中选择 `"ba"`，拼接得到 `"abcba"`，这是一个长度为 5 的回文串。

<strong>提示：</strong>

- `1 <= s.length, t.length <= 1000`

- `s` 和 `t` 仅由小写英文字母组成。

## 二、思考过程

先抓住题目的对象与目标：**子字符串连接后的最长回文串 II**。它被标记为「双指针、字符串、动态规划」，难度为「困难」。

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
    def longestPalindrome(self, s: str, t: str) -> int:
        m=len(s);n=len(t);tr=t[::-1]
        def calc(a):
            L=len(a);g=[0]*L
            for c in range(L):
                l=r=c
                while l>=0 and r<L and a[l]==a[r]:
                    if r-l+1>g[l]:g[l]=r-l+1
                    l-=1;r+=1
                l=c;r=c+1
                while l>=0 and r<L and a[l]==a[r]:
                    if r-l+1>g[l]:g[l]=r-l+1
                    l-=1;r+=1
            return g
        g1=calc(s);g2=calc(tr)
        ans=max(max(g1),max(g2))
        dp=[0]*(n+1)
        for i in range(1,m+1):
            diag=0
            a=s[i-1]
            for j in range(1,n+1):
                old=dp[j]
                if a==tr[j-1]:
                    cur=diag+1;dp[j]=cur
                    v=cur*2
                    if i<m and g1[i]>0: v+=g1[i]
                    if v>ans:ans=v
                    v=cur*2
                    if j<n and g2[j]>0: v+=g2[j]
                    if v>ans:ans=v
                else:
                    dp[j]=0
                diag=old
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 6 行：`for c in range(L):` |
| 分支 | 8 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 15 行 `return g`；第 35 行 `return ans` |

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
    A["读题：子字符串连接后的最长回文串 II"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

