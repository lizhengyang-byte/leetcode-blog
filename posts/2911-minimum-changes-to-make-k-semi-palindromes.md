---
title: "2911. 得到 K 个半回文串的最少修改次数"
problem_id: "2911"
slug: "minimum-changes-to-make-k-semi-palindromes"
difficulty: "困难"
category: "动态规划"
tags: ["双指针", "字符串", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-changes-to-make-k-semi-palindromes/"
generated: "2026-12-05"
---

# 2911. 得到 K 个半回文串的最少修改次数

> **难度**：困难　**主题**：双指针 · 字符串 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-changes-to-make-k-semi-palindromes/)

## 一、题意与约束

给你一个字符串 `s` 和一个整数 `k`，请将 `s` 划分为 `k` 个 <strong>非空子串</strong> ，使得将每个子串变为 <strong>半回文串</strong> 所需的字符修改次数之和最小。

返回所需的<em><strong>最少</strong>字符修改次数</em>。

<strong>半回文串</strong>是一类特殊的字符串：它可以按照某种重复模式拆分后，使每一组都成为 <strong>回文串</strong> 。判断一个字符串是否为半回文串的方法如下：

- 选择该字符串长度的一个正因数 `d`。其中，`d` 的取值范围是从 `1` 到严格小于字符串长度的所有正因数。对于长度为 `1` 的字符串，根据这一定义，它不存在合法的因数，因为唯一的因数就是其长度本身，而这是不允许的。

- 对于给定的因数 `d`，将字符串按长度为 `d` 的重复模式分组。具体来说，第 1 组由位置 `1`、`1 + d`、`1 + 2d`、…… 上的字符组成；第 2 组由位置 `2`、`2 + d`、`2 + 2d`、…… 上的字符组成；以此类推。

- 如果这些分组中的每一组都是回文串，则该字符串被视为半回文串。

以字符串 `"abcabc"` 为例：

- `"abcabc"` 的长度为 `6`。合法的因数有 `1`、`2` 和 `3`。

- 当 `d = 1` 时：整个字符串 `"abcabc"` 构成一组。它不是回文串。

- 当 `d = 2` 时：

- 第 1 组（位置 `1, 3, 5`）：`"acb"`

- 第 2 组（位置 `2, 4, 6`）：`"bac"`

- 这两组都不是回文串。

- 当 `d = 3` 时：

- 第 1 组（位置 `1, 4`）：`"aa"`

- 第 2 组（位置 `2, 5`）：`"bb"`

- 第 3 组（位置 `3, 6`）：`"cc"`

- 所有分组都是回文串。因此，`"abcabc"` 是一个半回文串。

<strong>示例 1：</strong>

<strong>输入：</strong> s = "abcac", k = 2 

<strong>输出：</strong> 1 

<strong>解释：</strong> 将 `s` 划分为 `"ab"` 和 `"cac"`。`"cac"` 本身已经是半回文串。将 `"ab"` 改为 `"aa"` 后，它在 `d = 1` 时成为半回文串。

<strong>示例 2：</strong>

<strong>输入：</strong> s = "abcdef", k = 2 

<strong>输出：</strong> 2 

<strong>解释：</strong> 将其划分为子串 `"abc"` 和 `"def"`。这两个子串各自都需要修改 1 个字符才能变成半回文串。

<strong>示例 3：</strong>

<strong>输入：</strong> s = "aabbaa", k = 3 

<strong>输出：</strong> 0 

<strong>解释：</strong> 将其划分为子串 `"aa"`、`"bb"` 和 `"aa"`。它们都已经是半回文串。

<strong>提示：</strong>

- `2 <= s.length <= 200`

- `1 <= k <= s.length / 2`

- `s` 仅由小写英文字母组成。

## 二、思考过程

先抓住题目的对象与目标：**得到 K 个半回文串的最少修改次数**。它被标记为「双指针、字符串、动态规划」，难度为「困难」。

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
    def minimumChanges(self, s: str, k: int) -> int:
        n=len(s)
        INF=10**9
        cost=[[0]*(n+1) for _ in range(n)]
        for l in range(n):
            for r in range(l+1,n+1):
                L=r-l
                if L==1:
                    cost[l][r]=0; continue
                best=INF
                for d in range(1,L):
                    if L%d: continue
                    ch=0
                    for rem in range(d):
                        seq=s[l+rem:r:d]
                        for a in range(len(seq)//2):
                            if seq[a]!=seq[-1-a]: ch+=1
                    if ch<best: best=ch
                cost[l][r]=best
        dp=[[INF]*(k+1) for _ in range(n+1)]
        dp[0][0]=0
        for i in range(1,n+1):
            for j in range(1,min(i,k)+1):
                for p in range(j-1,i-1):
                    v=dp[p][j-1]+cost[p][i]
                    if v<dp[i][j]: dp[i][j]=v
        return dp[n][k]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 10 处循环；首个循环在第 5 行：`cost=[[0]*(n+1) for _ in range(n)]` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 28 行 `return dp[n][k]` |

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
    A["读题：得到 K 个半回文串的最少修改次数"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

