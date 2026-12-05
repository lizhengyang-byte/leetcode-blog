---
title: "2025. 分割数组的最多方案数"
problem_id: "2025"
slug: "maximum-number-of-ways-to-partition-an-array"
difficulty: "困难"
category: "哈希表"
tags: ["数组", "哈希表", "计数", "枚举", "前缀和"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-number-of-ways-to-partition-an-array/"
generated: "2026-12-05"
---

# 2025. 分割数组的最多方案数

> **难度**：困难　**主题**：数组 · 哈希表 · 计数 · 枚举 · 前缀和　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-number-of-ways-to-partition-an-array/)

## 一、题意与约束

给你一个下标从 <strong>0</strong> 开始且长度为 `n` 的整数数组 `nums` 。<strong>分割</strong> 数组 `nums` 的方案数定义为符合以下两个条件的 `pivot` 数目：

- `1 <= pivot < n`

- `nums[0] + nums[1] + ... + nums[pivot - 1] == nums[pivot] + nums[pivot + 1] + ... + nums[n - 1]`

同时给你一个整数 `k` 。你可以将 `nums` 中 <strong>一个</strong> 元素变为 `k` 或 <strong>不改变</strong> 数组。

请你返回在 <strong>至多</strong> 改变一个元素的前提下，<strong>最多</strong> 有多少种方法 <strong>分割</strong> `nums` 使得上述两个条件都满足。

<strong>示例 1：</strong>

```
输入：nums = [2,-1,2], k = 3
输出：1
解释：一个最优的方案是将 nums[0] 改为 k 。数组变为 [3,-1,2] 。
有一种方法分割数组：
- pivot = 2 ，我们有分割 [3,-1 | 2]：3 + -1 == 2 。
```

<strong>示例 2：</strong>

```
输入：nums = [0,0,0], k = 1
输出：2
解释：一个最优的方案是不改动数组。
有两种方法分割数组：
- pivot = 1 ，我们有分割 [0 | 0,0]：0 == 0 + 0 。
- pivot = 2 ，我们有分割 [0,0 | 0]: 0 + 0 == 0 。
```

<strong>示例 3：</strong>

```
输入：nums = [22,4,-25,-20,-15,15,-16,7,19,-10,0,-13,-14], k = -33
输出：4
解释：一个最优的方案是将 nums[2] 改为 k 。数组变为 [22,4,-33,-20,-15,15,-16,7,19,-10,0,-13,-14] 。
有四种方法分割数组。
```

<strong>提示：</strong>

- `n == nums.length`

- `2 <= n <= 10⁵`

- `-10⁵<= k, nums[i] <= 10⁵`

## 二、思考过程

先抓住题目的对象与目标：**分割数组的最多方案数**。它被标记为「数组、哈希表、计数、枚举」，难度为「困难」。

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
class Solution:
    def waysToPartition(self, nums, k):
        from collections import Counter
        n=len(nums); T=sum(nums)
        p=[0]*n
        for i in range(n-1): p[i+1]=p[i]+nums[i]
        cnt=Counter()
        for j in range(1,n): cnt[2*p[j]]+=1
        best=cnt.get(T,0)
        left=Counter()
        for idx in range(n):
            d=k-nums[idx]
            best=max(best,left.get(T+d,0)+cnt.get(T-d,0))
            if idx+1<n:
                v=2*p[idx+1]
                left[v]+=1; cnt[v]-=1
        return best
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 6 行：`for i in range(n-1): p[i+1]=p[i]+nums[i]` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 17 行 `return best` |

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
    A["读题：分割数组的最多方案数"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

