---
title: "3948. 字典序最大的 MEX 数组"
problem_id: "3948"
slug: "lexicographically-maximum-mex-array"
difficulty: "困难"
category: "哈希表"
tags: ["贪心", "队列", "数组", "哈希表"]
language: "Python 3"
source: "https://leetcode.cn/problems/lexicographically-maximum-mex-array/"
generated: "2026-12-05"
---

# 3948. 字典序最大的 MEX 数组

> **难度**：困难　**主题**：贪心 · 队列 · 数组 · 哈希表　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/lexicographically-maximum-mex-array/)

## 一、题意与约束

给你一个整数数组 `nums`。

你需要构造一个数组 `result`，具体做法是重复执行以下操作，直到 `nums` 变为空：

- 选择一个整数 `k`，满足 `1 <= k <= len(nums)`。

- 计算 `nums` 的前 `k` 个元素的 <strong>MEX</strong>。

- 将这个 <strong>MEX</strong> 附加到 `result`。

- 从 `nums` 中移除前 `k` 个元素。

返回执行这些操作后能得到的 <strong>字典序最大</strong>的数组 `result`。

数组的 <strong>MEX</strong> 是指数组中不包含的 <strong>最小非负</strong>整数。

如果两个数组 `a` 和 `b` 在第一个不同的下标处，数组 `a` 的元素大于数组 `b` 的对应元素，则数组 `a` <strong>字典序大于</strong>数组 `b`。如果前 `min(a.length, b.length)` 个元素都相同，那么较长的数组是 <strong>字典序更大</strong>的数组。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [0,1,0]

<strong>输出：</strong> [2,1]

<strong>解释：</strong>

- 取前 `k = 2` 个元素 `[0, 1]`，其 MEX = 2。当前 `result = [2]`。

- 剩余数组 `[0]` 的 MEX = 1。因此，最终的 `result = [2, 1]`。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [1,0,2]

<strong>输出：</strong> [3]

<strong>解释：</strong>

- 取前 `k = 3` 个元素 `[1, 0, 2]`，其 MEX = 3。

- `nums` 现在为空。因此，最终的 `result = [3]`。

<strong>示例 3：</strong>

<strong>输入：</strong> nums = [3,1]

<strong>输出：</strong> [0,0]

<strong>解释：</strong>

- 取 `k = 1`，第一个元素 `[3]` 的 MEX = 0。当前 `result = [0]`。

- 剩余数组 `[1]` 的 MEX = 0。因此，最终的 `result = [0, 0]`。

<strong>提示：</strong>

- `1 <= nums.length <= 10⁵`

- `0 <= nums[i] <= 10⁵`

## 二、思考过程

先抓住题目的对象与目标：**字典序最大的 MEX 数组**。它被标记为「贪心、队列、数组、哈希表」，难度为「困难」。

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
    def maximumMEX(self, nums: list[int]) -> list[int]:
        n = len(nums)
        msuf = [0] * n
        freq = [0] * (n + 2)
        mex = 0
        for s in range(n - 1, -1, -1):
            v = nums[s]
            if v <= n:
                freq[v] += 1
            while freq[mex] > 0:
                mex += 1
            msuf[s] = mex
        res = []
        s = 0
        while s < n:
            M = msuf[s]
            if M == 0:
                res.append(0)
                s += 1
                continue
            seen = [0] * M
            missing = M
            e = s
            while missing > 0:
                v = nums[e]
                if v < M and seen[v] == 0:
                    seen[v] = 1
                    missing -= 1
                e += 1
            res.append(M)
            s = e
        return res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 8 行：`for s in range(n - 1, -1, -1):` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 34 行 `return res` |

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
    A["读题：字典序最大的 MEX 数组"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

