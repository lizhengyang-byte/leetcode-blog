---
title: "3962. 至多 K 次交换后最大子数组和"
problem_id: "3962"
slug: "maximum-subarray-sum-after-at-most-k-swaps"
difficulty: "困难"
category: "哈希表"
tags: ["贪心", "树状数组", "数组", "哈希表", "有序集合", "排序", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-subarray-sum-after-at-most-k-swaps/"
generated: "2026-12-05"
---

# 3962. 至多 K 次交换后最大子数组和

> **难度**：困难　**主题**：贪心 · 树状数组 · 数组 · 哈希表 · 有序集合 · 排序 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-subarray-sum-after-at-most-k-swaps/)

## 一、题意与约束

给你一个整数数组 `nums` 和一个整数 `k`。

你可以对数组执行 <strong>至多</strong> `k` 次交换操作。

在一次交换操作中，你可以选择任意两个下标 `i` 和 `j` 并交换 `nums[i]` 和 `nums[j]`。

返回一个整数，表示在执行交换后 <strong>可能的最大子数组和</strong>。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [1,-1,0,2], k = 1

<strong>输出：</strong> 3

<strong>解释：</strong>

- 我们可以交换下标 1 和 3，得到数组 `[1, 2, 0, -1]`。

- 子数组 `[1, 2]` 的和为 3，这是在至多 `k = 1` 次交换后可能的最大子数组和。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [4,3,2,4], k = 2

<strong>输出：</strong> 13

<strong>解释：</strong>

在至多 `k = 2` 次交换后，可能的最大子数组和是整个数组的和，即 13。

<strong>示例 3：</strong>

<strong>输入：</strong> nums = [-1,-2], k = 0

<strong>输出：</strong> -1

<strong>解释：</strong>

- 允许进行 `k = 0` 次交换。

- 可能的子数组为 `[-1]`、`[-2]` 和 `[-1, -2]`，其和分别为 -1、-2 和 -3。

- 在这些和中，最大值为 -1。

<strong>提示：</strong>

- `1 <= nums.length <= 1500`

- `-10⁵<= nums[i] <= 10⁵`

- `0 <= k <= nums.length`

## 二、思考过程

先抓住题目的对象与目标：**至多 K 次交换后最大子数组和**。它被标记为「贪心、树状数组、数组、哈希表」，难度为「困难」。

第一层思考：需要频繁回答“这个值出现过吗/出现几次/上次在哪里”。哈希表把查询从线性比较降为期望常数时间，用空间换时间。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **哈希表**。形式化建模如下：

把值域 $U$ 映射到桶数组 $B[0..m-1]$：
$$h:U\to\lbrace 0,\ldots,m-1\rbrace.$$
理想均匀假设下，单次查找的期望代价为 $O(1+\alpha)$，其中 $\alpha=n/m$ 为装载因子。若用链地址法，桶内比较次数服从参数很小的分布。

![哈希表结构示意图](../assets/diagrams/hash.svg)

*图：桶与链地址法：键经哈希进入桶，冲突串成链。*

## 四、算法设计

1. 选择键与值
2. 边扫描边插入/查询
3. 命中时更新答案
4. 处理重复键

## 五、代码实现

```python3
import heapq
class Solution:
    def maxSum(self, nums: list[int], k: int) -> int:
        n=len(nums); A=nums
        # loc: 0 outLo, 1 outHi, 2 inLo, 3 inHi
        loc=[0]*n
        outLo=[(-x,i) for i,x in enumerate(A)]; heapq.heapify(outLo)
        outHi=[]; inLo=[]; inHi=[]
        inSum=inLoSum=outHiSum=0; best=0
        def clean(h,t):
            while h and loc[h[0][1]]!=t: heapq.heappop(h)
        def top_outLo():
            clean(outLo,0); return -outLo[0][0] if outLo else None
        def top_outHi():
            clean(outHi,1); return outHi[0][0] if outHi else None
        def top_inLo():
            clean(inLo,2); return -inLo[0][0] if inLo else None
        def top_inHi():
            clean(inHi,3); return inHi[0][0] if inHi else None
        def move_inLo_to_hi():
            nonlocal inLoSum
            clean(inLo,2); v,idx=heapq.heappop(inLo); v=-v
            loc[idx]=3; heapq.heappush(inHi,(v,idx)); inLoSum-=v
        def move_inHi_to_lo():
            nonlocal inLoSum
            clean(inHi,3); v,idx=heapq.heappop(inHi)
            loc[idx]=2; heapq.heappush(inLo,(-v,idx)); inLoSum+=v
        def move_outLo_to_hi():
            nonlocal outHiSum
            clean(outLo,0); v,idx=heapq.heappop(outLo); v=-v
            loc[idx]=1; heapq.heappush(outHi,(v,idx)); outHiSum+=v
        def move_outHi_to_lo():
            nonlocal outHiSum
            clean(outHi,1); v,idx=heapq.heappop(outHi)
            loc[idx]=0; heapq.heappush(outLo,(-v,idx)); outHiSum-=v
        def normalize():
            nonlocal best
            while best:
                a=top_outHi(); b=top_inLo()
                if a is None or b is None or a>b: break
                move_inLo_to_hi(); move_outHi_to_lo(); best-=1
            while best<k:
                a=top_inHi(); b=top_outLo()
                if a is None or b is None or b<=a: break
                move_inHi_to_lo(); move_outLo_to_hi(); best+=1
        def add_in(idx):
            nonlocal inSum,inLoSum
            x=A[idx]; inSum+=x
            b=top_inLo() if best else None
            if best and b is not None and x<b:
                loc[idx]=2; heapq.heappush(inLo,(-x,idx)); inLoSum+=x; move_inLo_to_hi()
            else:
                loc[idx]=3; heapq.heappush(inHi,(x,idx))
        def add_out(idx):
            nonlocal outHiSum
            x=A[idx]
            a=top_outHi() if best else None
            if best and a is not None and x>a:
                loc[idx]=1; heapq.heappush(outHi,(x,idx)); outHiSum+=x; move_outHi_to_lo()
            else:
                loc[idx]=0; heapq.heappush(outLo,(-x,idx))
        def out_to_in(idx):
            nonlocal best,outHiSum
            x=A[idx]
            if loc[idx]==1:
                loc[idx]=-1; outHiSum-=x
                if top_outLo() is not None:
                    move_outLo_to_hi()
                else:
                    best-=1; move_inLo_to_hi()
            else:
                loc[idx]=-1
            add_in(idx); normalize()
        def in_to_out(idx):
            nonlocal best,inLoSum,inSum
            x=A[idx]
            if loc[idx]==2:
                loc[idx]=-1; inLoSum-=x; inSum-=x
                if top_inHi() is not None:
                    move_inHi_to_lo()
                else:
                    best-=1; move_outHi_to_lo()
            else:
                loc[idx]=-1; inSum-=x
            add_out(idx); normalize()
        def val(): return inSum-inLoSum+outHiSum
        ans=-10**30
        for l in range(n):
            if l%2==0:
                if l: in_to_out(l-1)
                for r in range(l,n):
                    out_to_in(r); v=val()
                    if v>ans: ans=v
            else:
                in_to_out(l-1)
                for r in range(n-1,l-1,-1):
                    v=val()
                    if v>ans: ans=v
                    if r>l: in_to_out(r)
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 7 处循环；首个循环在第 7 行：`outLo=[(-x,i) for i,x in enumerate(A)]; heapq.heapify(outLo)` |
| 分支 | 26 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 堆维护候选顺序 |
| 返回 | 第 13 行 `clean(outLo,0); return -outLo[0][0] if outLo else None`；第 15 行 `clean(outHi,1); return outHi[0][0] if outHi else None` |

代码的骨架是“维护 哈希表 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

每个键经同一哈希函数落入唯一桶；插入与查询访问同一桶，故能找回全部同键记录。

## 八、复杂度分析

- **时间**：期望 O(n)，最坏 O(n²)（哈希退化时）
- **空间**：O(n)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 键是否存在与键值为 0 的区分
- 重复元素计数
- 哈希冲突与最坏复杂度

## 十、算法地图

```mermaid
flowchart LR
    A["读题：至多 K 次交换后最大子数组和"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

