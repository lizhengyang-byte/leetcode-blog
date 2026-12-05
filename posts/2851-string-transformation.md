---
title: "2851. 字符串转换"
problem_id: "2851"
slug: "string-transformation"
difficulty: "困难"
category: "动态规划"
tags: ["数学", "字符串", "动态规划", "String Matching"]
language: "Python 3"
source: "https://leetcode.cn/problems/string-transformation/"
generated: "2026-12-05"
---

# 2851. 字符串转换

> **难度**：困难　**主题**：数学 · 字符串 · 动态规划 · String Matching　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/string-transformation/)

## 一、题意与约束

给你两个长度都为 `n` 的字符串 `s` 和 `t` 。你可以对字符串 `s` 执行以下操作：

- 将 `s` 长度为 `l` （`0 < l < n`）的 <strong>后缀字符串</strong> 删除，并将它添加在 `s` 的开头。

	比方说，`s = 'abcd'` ，那么一次操作中，你可以删除后缀 `'cd'` ，并将它添加到 `s` 的开头，得到 `s = 'cdab'` 。

给你一个整数 `k` ，请你返回 <strong>恰好</strong> `k` 次操作将<em></em>`s` 变为<em></em>`t` 的方案数。

由于答案可能很大，返回答案对 `10⁹+ 7` <strong>取余</strong> 后的结果。

<strong>示例 1：</strong>

```
输入：s = "abcd", t = "cdab", k = 2
输出：2
解释：
第一种方案：
第一次操作，选择 index = 3 开始的后缀，得到 s = "dabc" 。
第二次操作，选择 index = 3 开始的后缀，得到 s = "cdab" 。

第二种方案：
第一次操作，选择 index = 1 开始的后缀，得到 s = "bcda" 。
第二次操作，选择 index = 1 开始的后缀，得到 s = "cdab" 。
```

<strong>示例 2：</strong>

```
输入：s = "ababab", t = "ababab", k = 1
输出：2
解释：
第一种方案：
选择 index = 2 开始的后缀，得到 s = "ababab" 。

第二种方案：
选择 index = 4 开始的后缀，得到 s = "ababab" 。
```

<strong>提示：</strong>

- `2 <= s.length <= 5 * 10⁵`

- `1 <= k <= 10¹⁵`

- `s.length == t.length`

- `s` 和 `t` 都只包含小写英文字母。

## 二、思考过程

先抓住题目的对象与目标：**字符串转换**。它被标记为「数学、字符串、动态规划、String Matching」，难度为「困难」。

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
    def numberOfWays(self, s: str, t: str, k: int) -> int:
        MOD=10**9+7;n=len(s)
        z=[0]*(2*n+1+len(t));x=t+'{'+s+s;L=len(x);l=r=0
        for i in range(1,L):
            if i<r:z[i]=min(r-i,z[i-l])
            while i+z[i]<L and x[z[i]]==x[i+z[i]]:z[i]+=1
            if i+z[i]>r:l=i;r=i+z[i]
        off=len(t)+1;valid=0;zero=False
        for p in range(n):
            if z[off+p]>=n:
                valid+=1
                if p==0:zero=True
        if valid==0:return 0
        def mul(A,B):
            return [[(A[0][0]*B[0][0]+A[0][1]*B[1][0])%MOD,(A[0][0]*B[0][1]+A[0][1]*B[1][1])%MOD],
                    [(A[1][0]*B[0][0]+A[1][1]*B[1][0])%MOD,(A[1][0]*B[0][1]+A[1][1]*B[1][1])%MOD]]
        M=[[0,(n-1)%MOD],[1,(n-2)%MOD]]
        e=k-1;R=[[1,0],[0,1]]
        while e:
            if e&1:R=mul(R,M)
            M=mul(M,M);e>>=1
        a=R[0][1];b=R[1][1]
        ans=(b*(valid-(1 if zero else 0)) + (a if zero else 0))%MOD
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 5 行：`for i in range(1,L):` |
| 分支 | 7 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 14 行 `if valid==0:return 0`；第 16 行 `return [[(A[0][0]*B[0][0]+A[0][1]*B[1][0])%MOD,(A[0][0]*B[0][1]+` |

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
    A["读题：字符串转换"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

