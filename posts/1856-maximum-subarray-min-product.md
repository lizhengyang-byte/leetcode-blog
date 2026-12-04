---
title: "1856. 子数组最小乘积的最大值"
problem_id: "1856"
slug: "maximum-subarray-min-product"
difficulty: "中等"
category: "堆与有序集合"
tags: ["栈", "数组", "Cartesian Tree", "前缀和", "单调栈"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-subarray-min-product/"
generated: "2026-12-04"
---

# 1856. 子数组最小乘积的最大值

> **难度**：中等　**主题**：栈 · 数组 · Cartesian Tree · 前缀和 · 单调栈　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-subarray-min-product/)

## 一、题意与约束

一个数组的 <strong>最小乘积</strong> 定义为这个数组中 <strong>最小值</strong> <strong>乘以</strong>数组的 <strong>和</strong> 。

- 比方说，数组 `[3,2,5]` （最小值是 `2`）的最小乘积为 `2 * (3+2+5) = 2 * 10 = 20` 。

给你一个正整数数组 `nums` ，请你返回 `nums` 任意 <strong>非空子数组</strong> 的<strong>最小乘积</strong> 的 <strong>最大值</strong> 。由于答案可能很大，请你返回答案对 `10⁹+ 7` <strong>取余</strong>的结果。

请注意，最小乘积的最大值考虑的是取余操作 <strong>之前</strong> 的结果。题目保证最小乘积的最大值在 <strong>不取余</strong> 的情况下可以用 <strong>64 位有符号整数</strong> 保存。

<strong>子数组</strong> 定义为一个数组的 <strong>连续</strong> 部分。

<strong>示例 1：</strong>

```
输入：nums = [1,2,3,2]
输出：14
解释：最小乘积的最大值由子数组 [2,3,2] （最小值是 2）得到。
2 * (2+3+2) = 2 * 7 = 14 。
```

<strong>示例 2：</strong>

```
输入：nums = [2,3,3,1,2]
输出：18
解释：最小乘积的最大值由子数组 [3,3] （最小值是 3）得到。
3 * (3+3) = 3 * 6 = 18 。
```

<strong>示例 3：</strong>

```
输入：nums = [3,1,5,6,4,2]
输出：60
解释：最小乘积的最大值由子数组 [5,6,4] （最小值是 4）得到。
4 * (5+6+4) = 4 * 15 = 60 。
```

<strong>提示：</strong>

- `1 <= nums.length <= 10⁵`

- `1 <= nums[i] <= 10⁷`

## 二、思考过程

先抓住题目的对象与目标：**子数组最小乘积的最大值**。它被标记为「栈、数组、Cartesian Tree、前缀和」，难度为「中等」。

第一层思考：每次只需要当前最小/最大候选，而不需要完整排序。堆用局部有序性换取更低的维护成本；有序集合则支持排名与前后驱查询。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **堆与有序集合**。形式化建模如下：

堆维护偏序：父节点不大于（或不小于）子节点。插入与删除堆顶的代价为 $O(\log n)$，取极值为 $O(1)$。若只需前 $k$ 个候选，保留大小为 $k$ 的堆即可把空间压到 $O(k)$。

![堆与有序集合结构示意图](../assets/diagrams/heap.svg)

*图：局部堆序：堆顶始终是当前最优候选。*

## 四、算法设计

1. 选择极值方向
2. 维护容量或堆序
3. 弹出无效候选
4. 取堆顶作为答案

## 五、代码实现

```python3
class Solution:
    def maxSumMinProduct(self, nums):
        n=len(nums); pre=[0]*(n+1)
        for i,v in enumerate(nums): pre[i+1]=pre[i]+v
        left=[-1]*n; st=[]
        for i,v in enumerate(nums):
            while st and nums[st[-1]]>=v: st.pop()
            left[i]=st[-1] if st else -1
            st.append(i)
        right=[n]*n; st=[]
        for i in range(n-1,-1,-1):
            v=nums[i]
            while st and nums[st[-1]]>=v: st.pop()
            right[i]=st[-1] if st else n
            st.append(i)
        ans=0
        for i in range(n):
            ans=max(ans,nums[i]*(pre[right[i]]-pre[left[i]+1]))
        return ans%(10**9+7)
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 4 行：`for i,v in enumerate(nums): pre[i+1]=pre[i]+v` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 19 行 `return ans%(10**9+7)` |

代码的骨架是“维护 堆与有序集合 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

堆序保证堆顶是当前极值；每次弹出后下沉恢复堆序，因此连续取出的序列单调。

## 八、复杂度分析

- **时间**：O(n log n)（堆操作）或 O(n log k)
- **空间**：O(n) 或 O(k)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 堆顶为空
- 相同优先级元素的稳定性
- 容量 k 大于元素数

## 十、算法地图

```mermaid
flowchart LR
    A["读题：子数组最小乘积的最大值"] --> B["抽象：堆与有序集合"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **堆与有序集合** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

