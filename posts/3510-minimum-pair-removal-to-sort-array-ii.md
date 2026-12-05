---
title: "3510. 移除最小数对使数组有序 II"
problem_id: "3510"
slug: "minimum-pair-removal-to-sort-array-ii"
difficulty: "困难"
category: "哈希表"
tags: ["数组", "哈希表", "链表", "双向链表", "有序集合", "模拟", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-pair-removal-to-sort-array-ii/"
generated: "2026-12-05"
---

# 3510. 移除最小数对使数组有序 II

> **难度**：困难　**主题**：数组 · 哈希表 · 链表 · 双向链表 · 有序集合 · 模拟 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-pair-removal-to-sort-array-ii/)

## 一、题意与约束

给你一个数组 `nums`，你可以执行以下操作任意次数：

- 选择 <strong>相邻</strong>元素对中 <strong>和最小</strong> 的一对。如果存在多个这样的对，选择最左边的一个。

- 用它们的和替换这对元素。

返回将数组变为 <strong>非递减</strong>所需的 <strong>最小操作次数</strong>。

如果一个数组中每个元素都大于或等于它前一个元素（如果存在的话），则称该数组为<strong>非递减</strong>。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [5,2,3,1]

<strong>输出：</strong> 2

<strong>解释：</strong>

- 元素对 `(3,1)` 的和最小，为 4。替换后 `nums = [5,2,4]`。

- 元素对 `(2,4)` 的和为 6。替换后 `nums = [5,6]`。

数组 `nums` 在两次操作后变为非递减。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [1,2,2]

<strong>输出：</strong> 0

<strong>解释：</strong>

数组 `nums` 已经是非递减的。

<strong>提示：</strong>

- `1 <= nums.length <= 10⁵`

- `-10⁹<= nums[i] <= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**移除最小数对使数组有序 II**。它被标记为「数组、哈希表、链表、双向链表」，难度为「困难」。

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
from sortedcontainers import SortedList
import itertools
class Solution:
    def minimumPairRemoval(self, nums: list[int]) -> int:
        n=len(nums);ans=0
        inv=sum(nums[i+1]<nums[i] for i in range(n-1))
        nxt=[i+1 for i in range(n)];prv=[i-1 for i in range(n)]
        ps=SortedList((a+b,i) for i,(a,b) in enumerate(itertools.pairwise(nums)))
        while inv>0:
            ans+=1
            s,cur=ps.pop(0)
            ni=nxt[cur];pi=prv[cur]
            if pi>=0:
                old=nums[pi]+nums[cur];new=nums[pi]+s
                ps.remove((old,pi));ps.add((new,pi))
                if nums[pi]>nums[cur]:inv-=1
                if nums[pi]>s:inv+=1
            if nums[ni]<nums[cur]:inv-=1
            nni=nxt[ni] if ni<n else n
            if nni<n:
                old=nums[ni]+nums[nni];new=s+nums[nni]
                ps.remove((old,ni));ps.add((new,cur))
                if nums[nni]<nums[ni]:inv-=1
                if nums[nni]<s:inv+=1
                prv[nni]=cur
            nxt[cur]=nni;nums[cur]=s
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 6 行：`inv=sum(nums[i+1]<nums[i] for i in range(n-1))` |
| 分支 | 8 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 27 行 `return ans` |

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
    A["读题：移除最小数对使数组有序 II"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

