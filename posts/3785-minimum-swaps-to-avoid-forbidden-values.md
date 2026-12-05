---
title: "3785. 避免禁用值的最小交换次数"
problem_id: "3785"
slug: "minimum-swaps-to-avoid-forbidden-values"
difficulty: "困难"
category: "哈希表"
tags: ["贪心", "数组", "哈希表", "计数"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-swaps-to-avoid-forbidden-values/"
generated: "2026-12-05"
---

# 3785. 避免禁用值的最小交换次数

> **难度**：困难　**主题**：贪心 · 数组 · 哈希表 · 计数　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-swaps-to-avoid-forbidden-values/)

## 一、题意与约束

给你两个长度为 `n` 的整数数组 `nums` 和 `forbidden`。

你可以执行以下操作任意次（包括零次）：

- 选择两个 <strong>不同</strong> 下标 `i` 和 `j`，然后交换 `nums[i]` 和 `nums[j]`。

返回使得对于每个下标 `i`，`nums[i]` <strong>不等于</strong> `forbidden[i]` 所需的 <strong>最小</strong>交换次数。如果无论如何都无法满足条件，返回 -1。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [1,2,3], forbidden = [3,2,1]

<strong>输出：</strong> 1

<strong>解释：</strong>

一种最优的交换方案：

- 选择 `nums` 中下标 `i = 0` 和 `j = 1`，交换它们，得到 `nums = [2, 1, 3]`。

- 交换完成后，对于每个下标 `i`，`nums[i]` 都不等于 `forbidden[i]`。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [4,6,6,5], forbidden = [4,6,5,5]

<strong>输出：</strong> 2

<strong>解释：</strong>

一种最优的交换方案：

- 选择 `nums` 中下标 `i = 0` 和 `j = 2`，交换它们，得到 `nums = [6, 6, 4, 5]`。

- 选择 `nums` 中下标 `i = 1` 和 `j = 3`，交换它们，得到 `nums = [6, 5, 4, 6]`。

- 交换完成后，对于每个下标 `i`，`nums[i]` 都不等于 `forbidden[i]`。

<strong>示例 3：</strong>

<strong>输入：</strong> nums = [7,7], forbidden = [8,7]

<strong>输出：</strong> -1

<strong>解释：</strong>

无法通过任何交换使得 `nums[i]` 对于所有下标 `i` 都不等于 `forbidden[i]`。

<strong>示例 4：</strong>

<strong>输入：</strong> nums = [1,2], forbidden = [2,1]

<strong>输出：</strong> 0

<strong>解释：</strong>

无需交换，因为对于每个下标 `i`，`nums[i]` 已经不等于 `forbidden[i]`，因此答案是 0。

<strong>提示：</strong>

- `1 <= n == nums.length == forbidden.length <= 10⁵`

- `1 <= nums[i], forbidden[i] <= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**避免禁用值的最小交换次数**。它被标记为「贪心、数组、哈希表、计数」，难度为「困难」。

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
from collections import Counter
class Solution:
    def minSwaps(self, nums: list[int], forbidden: list[int]) -> int:
        n=len(nums)
        bad=Counter(nums[i] for i in range(n) if nums[i]==forbidden[i])
        tot=sum(bad.values())
        if not tot: return 0
        best=max(bad.values())
        if best*2<=tot: return (tot+1)//2
        who=max(bad,key=lambda x:bad[x])
        res=tot-best; remain=2*best-tot
        for i in range(n):
            if nums[i]!=forbidden[i] and forbidden[i]!=who and nums[i]!=who:
                remain-=1;res+=1
                if remain==0:break
        return -1 if remain>0 else res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 5 行：`bad=Counter(nums[i] for i in range(n) if nums[i]==forbidden[i])` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 7 行 `if not tot: return 0`；第 9 行 `if best*2<=tot: return (tot+1)//2` |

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
    A["读题：避免禁用值的最小交换次数"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

