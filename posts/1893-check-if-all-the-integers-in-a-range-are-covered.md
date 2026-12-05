---
title: "1893. 检查是否区域内所有整数都被覆盖"
problem_id: "1893"
slug: "check-if-all-the-integers-in-a-range-are-covered"
difficulty: "简单"
category: "哈希表"
tags: ["数组", "哈希表", "前缀和"]
language: "Python 3"
source: "https://leetcode.cn/problems/check-if-all-the-integers-in-a-range-are-covered/"
generated: "2026-12-05"
---

# 1893. 检查是否区域内所有整数都被覆盖

> **难度**：简单　**主题**：数组 · 哈希表 · 前缀和　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/check-if-all-the-integers-in-a-range-are-covered/)

## 一、题意与约束

给你一个二维整数数组 `ranges` 和两个整数 `left` 和 `right` 。每个 `ranges[i] = [start<sub>i</sub>, end<sub>i</sub>]` 表示一个从 `start<sub>i</sub>` 到 `end<sub>i</sub>` 的 <strong>闭区间</strong> 。

如果闭区间 `[left, right]` 内每个整数都被 `ranges` 中 <strong>至少一个</strong> 区间覆盖，那么请你返回 `true` ，否则返回 `false` 。

已知区间 `ranges[i] = [start<sub>i</sub>, end<sub>i</sub>]` ，如果整数 `x` 满足 `start<sub>i</sub><= x <= end<sub>i</sub>` ，那么我们称整数`x` 被覆盖了。

<strong>示例 1：</strong>

```
输入：ranges = [[1,2],[3,4],[5,6]], left = 2, right = 5
输出：true
解释：2 到 5 的每个整数都被覆盖了：
- 2 被第一个区间覆盖。
- 3 和 4 被第二个区间覆盖。
- 5 被第三个区间覆盖。
```

<strong>示例 2：</strong>

```
输入：ranges = [[1,10],[10,20]], left = 21, right = 21
输出：false
解释：21 没有被任何一个区间覆盖。
```

<strong>提示：</strong>

- `1 <= ranges.length <= 50`

- `1 <= start<sub>i</sub><= end<sub>i</sub><= 50`

- `1 <= left <= right <= 50`

## 二、思考过程

先抓住题目的对象与目标：**检查是否区域内所有整数都被覆盖**。它被标记为「数组、哈希表、前缀和」，难度为「简单」。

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
    def isCovered(self, ranges, left, right):
        cnt = [0] * 53
        for a, b in ranges:
            cnt[a] += 1; cnt[b+1] -= 1
        cur = 0
        for i in range(1, 51):
            cur += cnt[i]
            if left <= i <= right and cur <= 0: return False
        return True
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 4 行：`for a, b in ranges:` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 9 行 `if left <= i <= right and cur <= 0: return False`；第 10 行 `return True` |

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
    A["读题：检查是否区域内所有整数都被覆盖"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

