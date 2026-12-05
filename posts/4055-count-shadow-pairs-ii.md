---
title: "4055. 统计影子数对 II"
problem_id: "4055"
slug: "count-shadow-pairs-ii"
difficulty: "困难"
category: "二分查找"
tags: ["栈", "树状数组", "线段树", "数组", "二分查找", "分治", "排序", "单调栈"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-shadow-pairs-ii/"
generated: "2026-12-05"
---

# 4055. 统计影子数对 II

> **难度**：困难　**主题**：栈 · 树状数组 · 线段树 · 数组 · 二分查找 · 分治 · 排序 · 单调栈　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-shadow-pairs-ii/)

## 一、题意与约束

给你一个长度为 `n` 的整数数组 `nums`。

如果一对下标 `(i, j)` 满足以下所有条件，则称其为一个<strong>影子对</strong>：

- `0 <= i < j < n`

- `nums[i] < nums[j]`

- <strong>不存在</strong>下标 `k`，使得 `i < k < j` 且 `nums[i] < nums[k] < nums[j]`。

返回<strong>影子对</strong>的总数。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [3,1,4,2,5]

<strong>输出：</strong> 5

<strong>解释：</strong>

| (i, j) | nums[i] | nums[j] | 为何是影子对 |
| --- | --- | --- | --- |
| (0, 2) | 3 | 4 | nums[1] = 1 不严格位于 3 和 4 之间 |
| (1, 2) | 1 | 4 | 不存在满足 1 < k < 2 的下标 k |
| (1, 3) | 1 | 2 | nums[2] = 4 不严格位于 1 和 2 之间 |
| (2, 4) | 4 | 5 | nums[3] = 2 不严格位于 4 和 5 之间 |
| (3, 4) | 2 | 5 | 不存在满足 3 < k < 4 的下标 k |

因此，答案为 5。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [6,7,8,9]

<strong>输出：</strong> 3

<strong>解释：</strong>

| (i, j) | nums[i] | nums[j] | 为何是影子对 |
| --- | --- | --- | --- |
| (0, 1) | 6 | 7 | 不存在满足 0 < k < 1 的下标 k |
| (1, 2) | 7 | 8 | 不存在满足 1 < k < 2 的下标 k |
| (2, 3) | 8 | 9 | 不存在满足 2 < k < 3 的下标 k |

因此，答案为 3。

<strong>提示：</strong>

- `3 <= n == nums.length <= 5 * 10⁴`

- `1 <= nums[i] <= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**统计影子数对 II**。它被标记为「栈、树状数组、线段树、数组」，难度为「困难」。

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
from bisect import bisect_left

class Solution:
    def shadowPairs(self, nums: list[int]) -> int:
        n=len(nums)
        vals=sorted(set(nums)); m=len(vals)
        INF=10**18; NEG=-10**18
        rank=[bisect_left(vals,x) for x in nums]
        def calc(L,mid,R):
            # successor > a[i] within i+1..mid
            fw=[0]*(m+1); total=0
            def add(p):
                nonlocal total
                total+=1; p+=1
                while p<=m:
                    fw[p]+=1; p+=p&-p
            def summ(p): # first p ranks [0,p)
                s=0
                while p>0:
                    s+=fw[p]; p-=p&-p
                return s
            def kth(k):
                idx=0; bit=1<<(m.bit_length()-1)
                while bit:
                    nxt=idx+bit
                    if nxt<=m and fw[nxt]<k:
                        idx=nxt; k-=fw[nxt]
                    bit>>=1
                return idx # 0-based rank
            ups=[0]*(mid-L+1)
            for i in range(mid,L-1,-1):
                r=rank[i]
                c=summ(r+1)
                if c==total: ups[i-L]=INF
                else: ups[i-L]=vals[kth(c+1)]
                add(r)
            # predecessor < a[j] within mid+1..j-1
            fw=[0]*(m+1); total=0
            lows=[0]*(R-mid)
            for j in range(mid+1,R+1):
                r=rank[j]
                c=summ(r)
                if c==0: lows[j-mid-1]=NEG
                else: lows[j-mid-1]=vals[kth(c)]
                add(r)
            pts=[(ups[i-L],rank[i]) for i in range(L,mid+1)]
            qs=[(nums[j],lows[j-mid-1],rank[j]) for j in range(mid+1,R+1)]
            pts.sort(reverse=True)
            qs.sort(reverse=True)
            fw=[0]*(m+1); p=0; res=0
            def add2(p):
                p+=1
                while p<=m:
                    fw[p]+=1; p+=p&-p
            def sum2(p):
                s=0
                while p>0:
                    s+=fw[p]; p-=p&-p
                return s
            for aj,low,rj in qs:
                while p<len(pts) and pts[p][0]>=aj:
                    add2(pts[p][1]); p+=1
                lr=bisect_left(vals,low) if low!=NEG else 0
                res += sum2(rj)-sum2(lr)
            return res
        def rec(L,R):
            if L>=R: return 0
            mid=(L+R)//2
            return rec(L,mid)+rec(mid+1,R)+calc(L,mid,R)
        return rec(0,n-1)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 12 处循环；首个循环在第 8 行：`rank=[bisect_left(vals,x) for x in nums]` |
| 分支 | 7 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 21 行 `return s`；第 29 行 `return idx # 0-based rank` |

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
    A["读题：统计影子数对 II"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

