---
title: "2122. 还原原数组"
problem_id: "2122"
slug: "recover-the-original-array"
difficulty: "困难"
category: "哈希表"
tags: ["数组", "哈希表", "双指针", "枚举", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/recover-the-original-array/"
generated: "2026-12-05"
---

# 2122. 还原原数组

> **难度**：困难　**主题**：数组 · 哈希表 · 双指针 · 枚举 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/recover-the-original-array/)

## 一、题意与约束

Alice 有一个下标从 <strong>0</strong> 开始的数组 `arr` ，由 `n` 个正整数组成。她会选择一个任意的 <strong>正整数</strong>`k` 并按下述方式创建两个下标从 <strong>0</strong> 开始的新整数数组 `lower` 和 `higher` ：

- 对每个满足 `0 <= i < n` 的下标 `i` ，`lower[i] = arr[i] - k`

- 对每个满足 `0 <= i < n` 的下标 `i` ，`higher[i] = arr[i] + k`

不幸地是，Alice 丢失了全部三个数组。但是，她记住了在数组 `lower` 和 `higher` 中出现的整数，但不知道每个整数属于哪个数组。请你帮助 Alice 还原原数组。

给你一个由 2n 个整数组成的整数数组 `nums` ，其中 <strong>恰好</strong> `n` 个整数出现在 `lower` ，剩下的出现在 `higher` ，还原并返回 <strong>原数组</strong> `arr` 。如果出现答案不唯一的情况，返回 <strong>任一</strong> 有效数组。

<strong>注意：</strong>生成的测试用例保证存在 <strong>至少一个</strong> 有效数组 `arr` 。

<strong>示例 1：</strong>

```
输入：nums = [2,10,6,4,8,12]
输出：[3,7,11]
解释：
如果 arr = [3,7,11] 且 k = 1 ，那么 lower = [2,6,10] 且 higher = [4,8,12] 。
组合 lower 和 higher 得到 [2,6,10,4,8,12] ，这是 nums 的一个排列。
另一个有效的数组是 arr = [5,7,9] 且 k = 3 。在这种情况下，lower = [2,4,6] 且 higher = [8,10,12] 。
```

<strong>示例 2：</strong>

```
输入：nums = [1,1,3,3]
输出：[2,2]
解释：
如果 arr = [2,2] 且 k = 1 ，那么 lower = [1,1] 且 higher = [3,3] 。
组合 lower 和 higher 得到 [1,1,3,3] ，这是 nums 的一个排列。
注意，数组不能是 [1,3] ，因为在这种情况下，获得 [1,1,3,3] 唯一可行的方案是 k = 0 。
这种方案是无效的，k 必须是一个正整数。
```

<strong>示例 3：</strong>

```
输入：nums = [5,435]
输出：[220]
解释：
唯一可行的组合是 arr = [220] 且 k = 215 。在这种情况下，lower = [5] 且 higher = [435] 。
```

<strong>提示：</strong>

- `2 * n == nums.length`

- `1 <= n <= 1000`

- `1 <= nums[i] <= 10⁹`

- 生成的测试用例保证存在 <strong>至少一个</strong> 有效数组 `arr`

## 二、思考过程

先抓住题目的对象与目标：**还原原数组**。它被标记为「数组、哈希表、双指针、枚举」，难度为「困难」。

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
from collections import Counter

class Solution:
    def recoverArray(self, nums: List[int]) -> List[int]:
        nums.sort()
        n = len(nums)
        for j in range(1, n):
            diff = nums[j] - nums[0]
            if diff == 0 or diff % 2 == 1:
                continue
            k = diff // 2
            cnt = Counter(nums)
            res = []
            ok = True
            for x in sorted(cnt):
                if cnt[x] > 0:
                    y = x + 2 * k
                    if cnt[y] >= cnt[x]:
                        for _ in range(cnt[x]):
                            res.append(x + k)
                        cnt[y] -= cnt[x]
                        cnt[x] = 0
                    else:
                        ok = False
                        break
            if ok:
                return res
        return []

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 5 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 9 行：`for j in range(1, n):` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 29 行 `return res`；第 30 行 `return []` |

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
    A["读题：还原原数组"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

