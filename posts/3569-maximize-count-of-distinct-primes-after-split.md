---
title: "3569. 分割数组后不同质数的最大数目"
problem_id: "3569"
slug: "maximize-count-of-distinct-primes-after-split"
difficulty: "困难"
category: "哈希表"
tags: ["线段树", "数组", "哈希表", "数学", "数论", "有序集合"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximize-count-of-distinct-primes-after-split/"
generated: "2026-12-05"
---

# 3569. 分割数组后不同质数的最大数目

> **难度**：困难　**主题**：线段树 · 数组 · 哈希表 · 数学 · 数论 · 有序集合　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximize-count-of-distinct-primes-after-split/)

## 一、题意与约束

给你一个长度为 `n` 的整数数组 `nums`，以及一个二维整数数组 `queries`，其中 `queries[i] = [idx, val]`。

对于每个查询：

- 更新 `nums[idx] = val`。

- 选择一个满足 `1 <= k < n` 的整数 `k` ，将数组分为非空前缀 `nums[0..k-1]` 和后缀 `nums[k..n-1]`，使得每部分中 <strong>不同</strong>质数的数量之和 <strong>最大</strong> 。

<strong>注意：</strong>每次查询对数组的更改将持续到后续的查询中。

返回一个数组，包含每个查询的结果，按给定的顺序排列。

质数是大于 1 的自然数，只有 1 和它本身两个因数。

<strong>示例 1：</strong>

<strong>输入:</strong> nums = [2,1,3,1,2], queries = [[1,2],[3,3]]

<strong>输出:</strong> [3,4]

<strong>解释:</strong>

- 初始时 `nums = [2, 1, 3, 1, 2]`。

- 在第一次查询后，`nums = [2, 2, 3, 1, 2]`。将 `nums` 分为 `[2]` 和 `[2, 3, 1, 2]`。`[2]` 包含 1 个不同的质数，`[2, 3, 1, 2]` 包含 2 个不同的质数。所以此查询的答案是 `1 + 2 = 3`。

- 在第二次查询后，`nums = [2, 2, 3, 3, 2]`。将 `nums` 分为 `[2, 2, 3]` 和 `[3, 2]`，其答案为 `2 + 2 = 4`。

- 最终输出为 `[3, 4]`。

<strong>示例 2：</strong>

<strong>输入:</strong> nums = [2,1,4], queries = [[0,1]]

<strong>输出:</strong> [0]

<strong>解释:</strong>

- 初始时 `nums = [2, 1, 4]`。

- 在第一次查询后，`nums = [1, 1, 4]`。此时数组中没有质数，因此此查询的答案为 0。

- 最终输出为 `[0]`。

<strong>提示：</strong>

- `2 <= n == nums.length <= 5 * 10⁴`

- `1 <= queries.length <= 5 * 10⁴`

- `1 <= nums[i] <= 10⁵`

- `0 <= queries[i][0] < nums.length`

- `1 <= queries[i][1] <= 10⁵`

## 二、思考过程

先抓住题目的对象与目标：**分割数组后不同质数的最大数目**。它被标记为「线段树、数组、哈希表、数学」，难度为「困难」。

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
from typing import List
import heapq
class Solution:
    def maximumCount(self, nums: List[int], queries: List[List[int]]) -> List[int]:
        M=max(max(nums),max(v for _,v in queries))
        isp=bytearray(b'\x01')*(M+1)
        if M>=0:isp[0]=0
        if M>=1:isp[1]=0
        i=2
        while i*i<=M:
            if isp[i]:isp[i*i:M+1:i]=b'\x00'*(((M-i*i)//i)+1)
            i+=1
        n=len(nums)
        pos={}
        for i,v in enumerate(nums):
            if isp[v]:pos.setdefault(v,[]).append(i)
        cnt={v:len(p) for v,p in pos.items()}
        mn={v:list(p) for v,p in pos.items()}
        mx={v:[-p for p in pos[v]] for v in pos}
        for v in mn:
            heapq.heapify(mn[v]);heapq.heapify(mx[v])
        D=len(cnt)
        cov=[0]*(n+1)
        def bounds(v):
            if not cnt.get(v,0):return None
            while mn[v] and nums[mn[v][0]]!=v:heapq.heappop(mn[v])
            while mx[v] and nums[-mx[v][0]]!=v:heapq.heappop(mx[v])
            return mn[v][0],-mx[v][0]
        for v in list(cnt):
            b=bounds(v)
            if b:
                f,l=b
                if f<l:
                    cov[f+1]+=1
                    if l+1<=n:cov[l+1]-=1
        N=n-1
        for i in range(1,N+1):cov[i]+=cov[i-1]
        seg=[0]*(4*N+5);lz=[0]*(4*N+5)
        def build(o,l,r):
            if l==r:seg[o]=cov[l];return
            m=(l+r)//2;build(o*2,l,m);build(o*2+1,m+1,r);seg[o]=max(seg[o*2],seg[o*2+1])
        build(1,1,N)
        def add(o,l,r,ql,qr,v):
            if qr<l or r<ql:return
            if ql<=l and r<=qr:seg[o]+=v;lz[o]+=v;return
            m=(l+r)//2
            if ql<=m:add(o*2,l,m,ql,qr,v)
            if qr>m:add(o*2+1,m+1,r,ql,qr,v)
            seg[o]=max(seg[o*2],seg[o*2+1])+lz[o]
        def interval(v,d):
            b=bounds(v)
            if not b:return
            f,l=b
            if f<l:add(1,1,N,max(1,f+1),min(N,l),d)
        ans=[]
        for idx,val in queries:
            old=nums[idx]
            if old==val:
                ans.append(D+seg[1]);continue
            if isp[old]:
                interval(old,-1)
                cnt[old]-=1
                if cnt[old]==0:D-=1
                nums[idx]=val
                interval(old,1)
            else:
                nums[idx]=val
            if isp[val]:
                interval(val,-1)
                if val not in cnt:
                    cnt[val]=0;mn[val]=[idx];mx[val]=[-idx]
                else:
                    heapq.heappush(mn[val],idx);heapq.heappush(mx[val],-idx)
                cnt[val]+=1
                if cnt[val]==1:D+=1
                interval(val,1)
            ans.append(D+seg[1])
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 12 处循环；首个循环在第 5 行：`M=max(max(nums),max(v for _,v in queries))` |
| 分支 | 23 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引；堆维护候选顺序 |
| 返回 | 第 25 行 `if not cnt.get(v,0):return None`；第 28 行 `return mn[v][0],-mx[v][0]` |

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
    A["读题：分割数组后不同质数的最大数目"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

