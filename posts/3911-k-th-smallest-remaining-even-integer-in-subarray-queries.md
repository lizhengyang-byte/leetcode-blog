---
title: "3911. 移除子数组元素后第 K 小偶数"
problem_id: "3911"
slug: "k-th-smallest-remaining-even-integer-in-subarray-queries"
difficulty: "困难"
category: "综合算法"
tags: []
language: "Python 3"
source: "https://leetcode.cn/problems/k-th-smallest-remaining-even-integer-in-subarray-queries/"
generated: "2026-12-04"
---

# 3911. 移除子数组元素后第 K 小偶数

> **难度**：困难　**主题**：算法　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/k-th-smallest-remaining-even-integer-in-subarray-queries/)

## 一、题意与约束

给你一个整数数组 `nums`，其中 `nums` 是 <strong>严格递增</strong> 的。

另给你一个二维整数数组 `queries`，其中 `queries[i] = [l<sub>i</sub>, r<sub>i</sub>, k<sub>i</sub>]`。

对于每个查询 `[l<sub>i</sub>, r<sub>i</sub>, k<sub>i</sub>]`：

- 考虑 <strong>子数组</strong> `nums[l<sub>i</sub>..r<sub>i</sub>]`

- 从 <strong>无限</strong> 的所有 <strong>正偶数</strong> 序列中：`2, 4, 6, 8, 10, 12, 14, ...`

- <strong>移除</strong> 所有出现在 <strong>子数组</strong> `nums[l<sub>i</sub>..r<sub>i</sub>]` 中的元素。

- 找到移除后序列中剩余的第 `k<sub>i</sub>` 个 <strong>最小整数</strong>。

返回一个整数数组 `ans`，其中 `ans[i]` 是第 `i` 个查询的结果。

<strong>子数组</strong> 是数组中连续的 <strong>非空</strong> 元素序列。

如果数组中的每个元素都 <strong>严格大于</strong> 它的 <strong>前一个</strong> 元素（如果存在），则称该数组是 <strong>严格递增</strong> 的。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [1,4,7], queries = [[0,2,1],[1,1,2],[0,0,3]]

<strong>输出：</strong> [2,6,6]

<strong>解释：</strong>

| i | queries[i] | nums[l i ..r i ] | 移除的 偶数 | 剩余的 偶数 | k i | ans[i] |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | [0, 2, 1] | [1, 4, 7] | [4] | 2, 6, 8, ... | 1 | 2 |
| 1 | [1, 1, 2] | [4] | [4] | 2, 6, 8, ... | 2 | 6 |
| 2 | [0, 0, 3] | [1] | [] | 2, 4, 6, ... | 3 | 6 |

因此，`ans = [2, 6, 6]`。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [2,5,8], queries = [[0,1,2],[1,2,1],[0,2,4]]

<strong>输出：</strong> [6,2,12]

<strong>解释：</strong>

| i | queries[i] | nums[l i ..r i ] | 移除的 偶数 | 剩余的 偶数 | k i | ans[i] |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | [0, 1, 2] | [2, 5] | [2] | 4, 6, 8, ... | 2 | 6 |
| 1 | [1, 2, 1] | [5, 8] | [8] | 2, 4, 6, ... | 1 | 2 |
| 2 | [0, 2, 4] | [2, 5, 8] | [2, 8] | 4, 6, 10, 12, ... | 4 | 12 |

因此，`ans = [6, 2, 12]`。

<strong>示例 3：</strong>

<strong>输入：</strong> nums = [3,6], queries = [[0,1,1],[1,1,3]]

<strong>输出：</strong> [2,8]

<strong>解释：</strong>

| i | queries[i] | nums[l i ..r i ] | 移除的 偶数 | 剩余的 偶数 | k i | ans[i] |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | [0, 1, 1] | [3, 6] | [6] | 2, 4, 8, ... | 1 | 2 |
| 1 | [1, 1, 3] | [6] | [6] | 2, 4, 8, ... | 3 | 8 |

因此，`ans = [2, 8]`。

<strong>提示：</strong>

- `1 <= nums.length <= 10⁵`

- `1 <= nums[i] <= 10⁹`

- `nums` 是严格递增的

- `1 <= queries.length <= 10⁵`

- `queries[i] = [l<sub>i</sub>, r<sub>i</sub>, k<sub>i</sub>]`

- `0 <= l<sub>i</sub><= r<sub>i</sub>< nums.length`

- `1 <= k<sub>i</sub><= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**移除子数组元素后第 K 小偶数**。它被标记为「基础算法」，难度为「困难」。

第一层思考：先把输入、输出与约束形式化，再寻找可复用的子结构；用不变量约束每一步，最后检查边界与复杂度。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **综合算法**。形式化建模如下：

将问题抽象为状态空间 $(X,\to)$，解是一条从初始状态到目标状态的路径。若状态数为 $N$、平均分支为 $b$，朴素搜索代价约为 $O(b^d)$；利用记忆化或单调性可把已计算状态折叠为 $O(N)$。

![综合算法结构示意图](../assets/diagrams/general.svg)

*图：四步框架：形式化、建模、求解、验证。*

## 四、算法设计

1. 形式化输入输出
2. 选择状态表示
3. 迭代或递归求解
4. 验证边界

## 五、代码实现

```python3
from bisect import bisect_right
class Solution:
    def kthRemainingInteger(self, nums: list[int], queries: list[list[int]]) -> list[int]:
        n=len(nums)
        pref=[0]*(n+1)
        for i,x in enumerate(nums):
            pref[i+1]=pref[i]+(x%2==0)
        ans=[]
        for l,r,k in queries:
            # t = rank among positive evens (value 2*t), removed evens <= 2*t in nums[l:r]
            lo=1; hi=k+(r-l+1)
            while lo<hi:
                mid=(lo+hi)//2
                p=bisect_right(nums,2*mid,l,r+1)
                removed=pref[p]-pref[l]
                if mid-removed>=k: hi=mid
                else: lo=mid+1
            ans.append(2*lo)
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 6 行：`for i,x in enumerate(nums):` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 19 行 `return ans` |

代码的骨架是“维护 综合算法 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

对状态数或递归深度归纳：初始状态正确；每次转移只依赖已证明正确的状态，终止时得到目标解。

## 八、复杂度分析

- **时间**：O(n)（线性扫描）
- **空间**：O(1) 或 O(n)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 输入为空
- 答案不存在
- 极端数据规模

## 十、算法地图

```mermaid
flowchart LR
    A["读题：移除子数组元素后第 K 小偶数"] --> B["抽象：综合算法"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **综合算法** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

