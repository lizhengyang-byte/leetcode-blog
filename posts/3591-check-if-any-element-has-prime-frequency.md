---
title: "3591. 检查元素频次是否为质数"
problem_id: "3591"
slug: "check-if-any-element-has-prime-frequency"
difficulty: "简单"
category: "哈希表"
tags: ["数组", "哈希表", "数学", "计数", "数论"]
language: "Python 3"
source: "https://leetcode.cn/problems/check-if-any-element-has-prime-frequency/"
generated: "2026-12-05"
---

# 3591. 检查元素频次是否为质数

> **难度**：简单　**主题**：数组 · 哈希表 · 数学 · 计数 · 数论　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/check-if-any-element-has-prime-frequency/)

## 一、题意与约束

给你一个整数数组 `nums`。

如果数组中任一元素的 <strong>频次</strong>是 <strong>质数</strong>，返回 `true`；否则，返回 `false`。

元素 `x` 的 <strong>频次</strong>是它在数组中出现的次数。

质数是一个大于 1 的自然数，并且只有两个因数：1 和它本身。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [1,2,3,4,5,4]

<strong>输出：</strong> true

<strong>解释：</strong>

数字 4 的频次是 2，而 2 是质数。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [1,2,3,4,5]

<strong>输出：</strong> false

<strong>解释：</strong>

所有元素的频次都是 1。

<strong>示例 3：</strong>

<strong>输入：</strong> nums = [2,2,2,4,4]

<strong>输出：</strong> true

<strong>解释：</strong>

数字 2 和 4 的频次都是质数。

<strong>提示：</strong>

- `1 <= nums.length <= 100`

- `0 <= nums[i] <= 100`

## 二、思考过程

先抓住题目的对象与目标：**检查元素频次是否为质数**。它被标记为「数组、哈希表、数学、计数」，难度为「简单」。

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
    def checkPrimeFrequency(self, nums: List[int]) -> bool:
        from collections import Counter
        c = Counter(nums)
        def isp(v):
            if v < 2:
                return False
            d = 2
            while d * d <= v:
                if v % d == 0:
                    return False
                d += 1
            return True
        return any(isp(v) for v in c.values())

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 9 行：`while d * d <= v:` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 7 行 `return False`；第 11 行 `return False` |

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
    A["读题：检查元素频次是否为质数"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

