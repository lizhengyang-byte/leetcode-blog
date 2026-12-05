---
title: "1674. 使数组互补的最少操作次数"
problem_id: "1674"
slug: "minimum-moves-to-make-array-complementary"
difficulty: "中等"
category: "哈希表"
tags: ["数组", "哈希表", "前缀和"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-moves-to-make-array-complementary/"
generated: "2026-12-05"
---

# 1674. 使数组互补的最少操作次数

> **难度**：中等　**主题**：数组 · 哈希表 · 前缀和　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-moves-to-make-array-complementary/)

## 一、题意与约束

给你一个长度为<strong>偶数</strong> `n` 的整数数组 `nums` 和一个整数 `limit` 。每一次操作，你可以将 `nums` 中的任何整数替换为 `1` 到 `limit` 之间的另一个整数。

如果对于所有下标 `i`（<strong>下标从</strong>`0`<strong>开始</strong>），`nums[i] + nums[n - 1 - i]` 都等于同一个数，则数组 `nums` 是 <strong>互补的</strong> 。例如，数组 `[1,2,3,4]` 是互补的，因为对于所有下标 `i` ，`nums[i] + nums[n - 1 - i] = 5` 。

返回使数组 <strong>互补</strong> 的 <strong>最少</strong> 操作次数。

<strong>示例 1：</strong>

```
输入：nums = [1,2,4,3], limit = 4
输出：1
解释：经过 1 次操作，你可以将数组 nums 变成 [1,2,2,3]（加粗元素是变更的数字）：
nums[0] + nums[3] = 1 + 3 = 4.
nums[1] + nums[2] = 2 + 2 = 4.
nums[2] + nums[1] = 2 + 2 = 4.
nums[3] + nums[0] = 3 + 1 = 4.
对于每个 i ，nums[i] + nums[n-1-i] = 4 ，所以 nums 是互补的。
```

<strong>示例 2：</strong>

```
输入：nums = [1,2,2,1], limit = 2
输出：2
解释：经过 2 次操作，你可以将数组 nums 变成 [2,2,2,2] 。你不能将任何数字变更为 3 ，因为 3 > limit 。
```

<strong>示例 3：</strong>

```
输入：nums = [1,2,1,2], limit = 2
输出：0
解释：nums 已经是互补的。
```

<strong>提示：</strong>

- `n == nums.length`

- `2 <= n <= 10⁵`

- `1 <= nums[i] <= limit <= 10⁵`

- `n` 是偶数。

## 二、思考过程

先抓住题目的对象与目标：**使数组互补的最少操作次数**。它被标记为「数组、哈希表、前缀和」，难度为「中等」。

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
    def minMoves(self, nums, limit):
        n = len(nums)
        pairs = n // 2
        diff = [0] * (2 * limit + 3)
        for i in range(pairs):
            a = nums[i]
            b = nums[n - 1 - i]
            if a > b:
                a, b = b, a
            lo = a + 1
            hi = b + limit
            diff[lo] += 1
            diff[hi + 1] -= 1
            diff[a + b] += 1
            diff[a + b + 1] -= 1
        ans = 2 * pairs
        cur = 0
        for s in range(2, 2 * limit + 1):
            cur += diff[s]
            ans = min(ans, 2 * pairs - cur)
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 6 行：`for i in range(pairs):` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 22 行 `return ans` |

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
    A["读题：使数组互补的最少操作次数"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

