---
title: "3430. 最多 K 个元素的子数组的最值之和"
problem_id: "3430"
slug: "maximum-and-minimum-sums-of-at-most-size-k-subarrays"
difficulty: "困难"
category: "堆与有序集合"
tags: ["栈", "数组", "数学", "单调栈"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-and-minimum-sums-of-at-most-size-k-subarrays/"
generated: "2026-12-04"
---

# 3430. 最多 K 个元素的子数组的最值之和

> **难度**：困难　**主题**：栈 · 数组 · 数学 · 单调栈　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-and-minimum-sums-of-at-most-size-k-subarrays/)

## 一、题意与约束

给你一个整数数组 `nums` 和一个 <strong>正</strong> 整数 `k` 。 返回 <strong>最多</strong> 有 `k` 个元素的所有子数组的 <strong>最大</strong> 和 <strong>最小</strong> 元素之和。

<strong>子数组</strong> 是数组中的一个连续、<strong>非空</strong> 的元素序列。

<strong>示例 1：</strong>

<strong>输入：</strong>nums = [1,2,3], k = 2

<strong>输出：</strong>20

<strong>解释：</strong>

最多 2 个元素的 `nums` 的子数组：

| 子数组 | 最小 | 最大 | 和 |
| --- | --- | --- | --- |
| [1] | 1 | 1 | 2 |
| [2] | 2 | 2 | 4 |
| [3] | 3 | 3 | 6 |
| [1, 2] | 1 | 2 | 3 |
| [2, 3] | 2 | 3 | 5 |
| 总和 | | | 20 |

输出为 20 。

<strong>示例 2：</strong>

<strong>输入：</strong>nums = [1,-3,1], k = 2

<strong>输出：</strong>-6

<strong>解释：</strong>

最多 2 个元素的 `nums` 的子数组：

| 子数组 | 最小 | 最大 | 和 |
| --- | --- | --- | --- |
| [1] | 1 | 1 | 2 |
| [-3] | -3 | -3 | -6 |
| [1] | 1 | 1 | 2 |
| [1, -3] | -3 | 1 | -2 |
| [-3, 1] | -3 | 1 | -2 |
| 总和 | | | -6 |

输出为 -6 。

<strong>提示：</strong>

- `1 <= nums.length <= 80000`

- `1 <= k <= nums.length`

- `-10⁶<= nums[i] <= 10⁶`

## 二、思考过程

先抓住题目的对象与目标：**最多 K 个元素的子数组的最值之和**。它被标记为「栈、数组、数学、单调栈」，难度为「困难」。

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
    def minMaxSubarraySum(self, nums: list[int], k: int) -> int:
        n=len(nums)
        def solve(less):
            # contribution of each as min (less=True) or max (less=False)
            L=[0]*n;R=[n-1]*n
            st=[]
            for i in range(n):
                while st and (nums[st[-1]]>=nums[i] if less else nums[st[-1]]<=nums[i]):
                    st.pop()
                L[i]=st[-1]+1 if st else 0
                st.append(i)
            st=[]
            for i in range(n-1,-1,-1):
                while st and (nums[st[-1]]>nums[i] if less else nums[st[-1]]<nums[i]):
                    st.pop()
                R[i]=st[-1]-1 if st else n-1
                st.append(i)
            def cnt(a,b):
                # x in 1..a, y in 1..b, x+y-1<=k
                full=max(0,min(a,k+1-b))
                res=full*b
                t1=max(1,k+2-b);t2=min(a,k)
                if t2>=t1:
                    m=t2-t1+1
                    res+=m*(k+1)-(t1+t2)*m//2
                return res
            return sum(nums[i]*cnt(i-L[i]+1,R[i]-i+1) for i in range(n))
        return solve(True)+solve(False)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 8 行：`for i in range(n):` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 27 行 `return res`；第 28 行 `return sum(nums[i]*cnt(i-L[i]+1,R[i]-i+1) for i in range(n))` |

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
    A["读题：最多 K 个元素的子数组的最值之和"] --> B["抽象：堆与有序集合"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **堆与有序集合** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

