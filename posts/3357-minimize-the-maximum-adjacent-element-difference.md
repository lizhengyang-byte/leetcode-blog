---
title: "3357. 最小化相邻元素的最大差值"
problem_id: "3357"
slug: "minimize-the-maximum-adjacent-element-difference"
difficulty: "困难"
category: "二分查找"
tags: ["贪心", "数组", "二分查找"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimize-the-maximum-adjacent-element-difference/"
generated: "2026-12-05"
---

# 3357. 最小化相邻元素的最大差值

> **难度**：困难　**主题**：贪心 · 数组 · 二分查找　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimize-the-maximum-adjacent-element-difference/)

## 一、题意与约束

给你一个整数数组 `nums` 。`nums` 中的一些值 <strong>缺失</strong> 了，缺失的元素标记为 -1 。

你需要选择 <strong>一个</strong><strong>正</strong> 整数数对 `(x, y)` ，并将 `nums` 中每一个 <strong>缺失</strong> 元素用 `x` 或者 `y` 替换。

你的任务是替换 `nums` 中的所有缺失元素，<strong>最小化</strong> 替换后数组中相邻元素 <strong>绝对差值</strong> 的 <strong>最大值</strong> 。

请你返回上述要求下的<strong>最小值</strong> 。

<strong>示例 1：</strong>

<strong>输入：</strong>nums = [1,2,-1,10,8]

<strong>输出：</strong>4

<strong>解释：</strong>

选择数对 `(6, 7)` ，nums 变为 `[1, 2, 6, 10, 8]` 。

相邻元素的绝对差值分别为：

- `|1 - 2| == 1`

- `|2 - 6| == 4`

- `|6 - 10| == 4`

- `|10 - 8| == 2`

<strong>示例 2：</strong>

<strong>输入：</strong>nums = [-1,-1,-1]

<strong>输出：</strong>0

<strong>解释：</strong>

选择数对 `(4, 4)` ，nums 变为 `[4, 4, 4]` 。

<strong>示例 3：</strong>

<strong>输入：</strong>nums = [-1,10,-1,8]

<strong>输出：</strong>1

<strong>解释：</strong>

选择数对 `(11, 9)` ，nums 变为 `[11, 10, 9, 8]` 。

<strong>提示：</strong>

- `2 <= nums.length <= 10⁵`

- `nums[i]` 要么是 -1 ，要么是范围 `[1, 10⁹]` 中的一个整数。

## 二、思考过程

先抓住题目的对象与目标：**最小化相邻元素的最大差值**。它被标记为「贪心、数组、二分查找」，难度为「困难」。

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
    def minDifference(self, nums: list[int]) -> int:
        maxg=0; mn=10**18; mx=0
        for a,b in zip(nums,nums[1:]):
            if (a==-1)!=(b==-1):
                p=max(a,b); mn=min(mn,p); mx=max(mx,p)
            else:
                maxg=max(maxg,abs(a-b))
        l=maxg; r=(mx-mn+1)//2
        while l<r:
            m=(l+r)//2
            if self._check(nums,m,mn+m,mx-m): r=m
            else: l=m+1
        return l
    def _check(self,nums,m,x,y):
        gap=0; prev=0
        for num in nums:
            if num==-1:
                gap+=1; continue
            if prev>0 and gap>0:
                if gap==1 and not self._single(prev,num,m,x,y): return False
                if gap>1 and not self._multi(prev,num,m,x,y): return False
            prev=num; gap=0
        if nums[0]==-1:
            nxt=next((v for v in nums if v!=-1),-1)
            if nxt!=-1 and not self._bound(nxt,m,x,y): return False
        if nums[-1]==-1:
            nxt=next((v for v in reversed(nums) if v!=-1),-1)
            if nxt!=-1 and not self._bound(nxt,m,x,y): return False
        return True
    def _single(self,a,b,m,x,y):
        return min(max(abs(a-x),abs(b-x)),max(abs(a-y),abs(b-y)))<=m
    def _multi(self,a,b,m,x,y):
        ax=abs(a-x);ay=abs(a-y);bx=abs(b-x);by=abs(b-y);xy=abs(x-y)
        return min(max(ax,bx),max(ay,by),max(ax,xy,by),max(ay,xy,bx))<=m
    def _bound(self,a,m,x,y):
        return min(abs(a-x),abs(a-y))<=m

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 4 行：`for a,b in zip(nums,nums[1:]):` |
| 分支 | 14 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 14 行 `return l`；第 21 行 `if gap==1 and not self._single(prev,num,m,x,y): return False` |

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
    A["读题：最小化相邻元素的最大差值"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。


## 十二、深读：从会写到写对

这道题适合作为 **二分查找** 的迁移训练。深读要把“找值”提升为“找边界”。定义谓词 $P$，把答案写成第一个满足 $P$ 的位置；循环不变量写成 $L<x^{*}<R$ 或 $L\le x^{*}\le R$。区间开闭、mid 取整和返回位置必须由同一个不变量推出，而不是背模板。

把当前解法拆成三层：

1. **表示层**：输入被压缩成什么状态？状态必须足够小，且能区分不同答案。
2. **转移层**：每一步只改变常数个状态；若一次改变太多，说明状态定义还不够抽象。
3. **证明层**：用「初始成立 → 转移保持 → 终止给出答案」三段式检查，而不是只靠样例。

进一步追问：如果数据规模扩大十倍，当前最昂贵的操作是什么？能否用预处理、单调性、空间换时间或在线维护把它压掉？把答案写进代码注释，下一篇同类题就能直接复用这套骨架。
