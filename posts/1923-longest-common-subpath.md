---
title: "1923. 最长公共子路径"
problem_id: "1923"
slug: "longest-common-subpath"
difficulty: "困难"
category: "二分查找"
tags: ["数组", "二分查找", "后缀数组", "Suffix Tree", "哈希函数", "滚动哈希", "Suffix Automato"]
language: "Python 3"
source: "https://leetcode.cn/problems/longest-common-subpath/"
generated: "2026-12-05"
---

# 1923. 最长公共子路径

> **难度**：困难　**主题**：数组 · 二分查找 · 后缀数组 · Suffix Tree · 哈希函数 · 滚动哈希 · Suffix Automato　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/longest-common-subpath/)

## 一、题意与约束

一个国家由 `n` 个编号为 `0` 到 `n - 1` 的城市组成。在这个国家里，<strong>每两个</strong> 城市之间都有一条道路连接。

总共有 `m` 个编号为 `0` 到 `m - 1` 的朋友想在这个国家旅游。他们每一个人的路径都会包含一些城市。每条路径都由一个整数数组表示，每个整数数组表示一个朋友按顺序访问过的城市序列。同一个城市在一条路径中可能 <strong>重复</strong> 出现，但同一个城市在一条路径中不会连续出现。

给你一个整数 `n` 和二维数组 `paths` ，其中 `paths[i]` 是一个整数数组，表示第 `i` 个朋友走过的路径，请你返回 <strong>每一个</strong> 朋友都走过的 <strong>最长公共子路径</strong> 的长度，如果不存在公共子路径，请你返回 `0` 。

一个 <strong>子路径</strong> 指的是一条路径中连续的城市序列。

<strong>示例 1：</strong>

```
输入：n = 5, paths = [[0,1,2,3,4],
 [2,3,4],
 [4,0,1,2,3]]
输出：2
解释：最长公共子路径为 [2,3] 。
```

<strong>示例 2：</strong>

```
输入：n = 3, paths = [[0],[1],[2]]
输出：0
解释：三条路径没有公共子路径。
```

<strong>示例 3：</strong>

```
输入：n = 5, paths = [[0,1,2,3,4],
 [4,3,2,1,0]]
输出：1
解释：最长公共子路径为 [0]，[1]，[2]，[3] 和 [4] 。它们长度都为 1 。
```

<strong>提示：</strong>

- `1 <= n <= 10⁵`

- `m == paths.length`

- `2 <= m <= 10⁵`

- `sum(paths[i].length) <= 10⁵`

- `0 <= paths[i][j] < n`

- `paths[i]` 中同一个城市不会连续重复出现。

## 二、思考过程

先抓住题目的对象与目标：**最长公共子路径**。它被标记为「数组、二分查找、后缀数组、Suffix Tree」，难度为「困难」。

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
    def longestCommonSubpath(self, n, paths):
        mod1=10**9+7; mod2=10**9+9
        base=100003
        def ok(L):
            if L==0: return True
            sets=[]
            for p in paths:
                if len(p)<L: return False
                h1=h2=0; mul1=mul2=1
                for i in range(L):
                    h1=(h1*base+p[i])%mod1; h2=(h2*base+p[i])%mod2
                    if i<L-1: mul1=mul1*base%mod1; mul2=mul2*base%mod2
                seen={(h1,h2)}
                for i in range(L,len(p)):
                    h1=((h1-p[i-L]*mul1)%mod1*base+p[i])%mod1
                    h2=((h2-p[i-L]*mul2)%mod2*base+p[i])%mod2
                    seen.add((h1,h2))
                sets.append(seen)
            common=sets[0]
            for s in sets[1:]:
                common&=s
                if not common: return False
            return True
        lo,hi=0,min(len(p) for p in paths)
        while lo<hi:
            mid=(lo+hi+1)//2
            if ok(mid): lo=mid
            else: hi=mid-1
        return lo
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 8 行：`for p in paths:` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 6 行 `if L==0: return True`；第 9 行 `if len(p)<L: return False` |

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
    A["读题：最长公共子路径"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

