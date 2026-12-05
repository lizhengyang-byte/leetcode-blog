---
title: "LCP 69. Hello LeetCode!"
problem_id: "LCP 69"
slug: "rMeRt2"
difficulty: "困难"
category: "动态规划"
tags: ["位运算", "数组", "字符串", "动态规划", "位掩码"]
language: "Python 3"
source: "https://leetcode.cn/problems/rMeRt2/"
generated: "2026-12-05"
---

# LCP 69. Hello LeetCode!

> **难度**：困难　**主题**：位运算 · 数组 · 字符串 · 动态规划 · 位掩码　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/rMeRt2/)

## 一、题意与约束

力扣嘉年华同样准备了纪念品展位，参观者只需要集齐 `helloleetcode` 的 `13` 张字母卡片即可获得力扣纪念章。

在展位上有一些由字母卡片拼成的单词，`words[i][j]` 表示第 `i` 个单词的第 `j` 个字母。

你可以从这些单词中取出一些卡片，但每次拿取卡片都需要消耗游戏代币，规则如下：

- 从一个单词中取一个字母所需要的代币数量，为该字母左边和右边字母数量之积

- 可以从一个单词中多次取字母，每个字母仅可被取一次

> 例如：从 `example` 中取出字母 `a`，需要消耗代币 `2*4=8`，字母取出后单词变为 `exmple`；
再从中取出字母 `m`，需要消耗代币 `2*3=6`，字母取出后单词变为 `exple`；

请返回取得 `helloleetcode` 这些字母需要消耗代币的 **最少** 数量。如果无法取得，返回 `-1`。

**注意：**
- 取出字母的顺序没有要求
- 取出的所有字母恰好可以拼成 `helloleetcode` 

**示例 1：**
>输入：`words = ["hold","engineer","cost","level"]`
>
>输出：`5`
>
>解释：最优方法为：
>从 `hold` 依次取出 `h`、`o`、`l`、`d`， 代价均为 `0`
>从 `engineer` 依次取出第 `1` 个 `e` 与最后一个 `e`， 代价为 `0` 和 `5*1=5`
>从 `cost` 取出 `c`、`o`、`t`， 代价均为 `0`
>从 `level` 依次取出 `l`、`l`、`e`、`e`， 代价均为 `0`
>所有字母恰好可以拼成 `helloleetcode`，因此最小的代价为 `5`

**示例 2：**
>输入：`words = ["hello","leetcode"]`
>
>输出：`0`

**提示：**
+ `n == words.length`
+ `m == words[i].length`
+ `1 <= n <= 24`
+ `1 <= m <= 8`
+ `words[i][j]` 仅为小写字母

## 二、思考过程

先抓住题目的对象与目标：**Hello LeetCode!**。它被标记为「位运算、数组、字符串、动态规划」，难度为「困难」。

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
    def Leetcode(self, words) -> int:
        target={'h':1,'e':4,'l':3,'o':2,'c':1,'d':1,'t':1}
        order=['h','e','l','o','c','d','t'];lim=tuple(target[c] for c in order)
        INF=10**18
        dp={(0,0,0,0,0,0,0):0}
        for s in words:
            m=len(s);cost=[0]*(1<<m)
            for mask in range(1,1<<m):
                best=INF;mm=mask
                while mm:
                    lb=mm&-mm;i=lb.bit_length()-1;prev=mask^lb
                    left=i-(prev&(lb-1)).bit_count()
                    right=(m-1-i)-(prev>>(i+1)).bit_count()
                    v=cost[prev]+left*right
                    if v<best:best=v
                    mm^=lb
                cost[mask]=best
            items=[]
            for mask in range(1,1<<m):
                cnt=[0]*7;ok=True
                for i,ch in enumerate(s):
                    if mask>>i&1:
                        j=order.index(ch) if ch in target else -1
                        if j<0:ok=False;break
                        cnt[j]+=1
                if not ok:continue
                if any(cnt[j]>lim[j] for j in range(7)):continue
                items.append((tuple(cnt),cost[mask]))
            if not items:continue
            ndp=dp.copy()
            for st,base in dp.items():
                for add,c in items:
                    ns=tuple(st[j]+add[j] for j in range(7))
                    if all(ns[j]<=lim[j] for j in range(7)):
                        v=base+c
                        if v<ndp.get(ns,INF):ndp[ns]=v
            dp=ndp
        return dp.get(lim,-1)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 11 处循环；首个循环在第 4 行：`order=['h','e','l','o','c','d','t'];lim=tuple(target[c] for c in order)` |
| 分支 | 9 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；哈希容器去重/索引 |
| 返回 | 第 39 行 `return dp.get(lim,-1)` |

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
    A["读题：Hello LeetCode!"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

