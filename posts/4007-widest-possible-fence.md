---
title: "4007. 栅栏的最宽宽度"
problem_id: "4007"
slug: "widest-possible-fence"
difficulty: "困难"
category: "哈希表"
tags: ["数组", "哈希表", "计数", "枚举"]
language: "Python 3"
source: "https://leetcode.cn/problems/widest-possible-fence/"
generated: "2026-12-05"
---

# 4007. 栅栏的最宽宽度

> **难度**：困难　**主题**：数组 · 哈希表 · 计数 · 枚举　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/widest-possible-fence/)

## 一、题意与约束

给你一个整数数组 `planks`，其中 `planks[i]` 表示第 `i` 块木板的高度。每块木板的宽度为 1 个单位。

你想要用木板建造一个栅栏，栅栏中的所有木板必须具有 <strong>相同</strong> 的高度。

你可以直接使用原本的木板，或者将两块不同的原始木板组合成一块新木板，其高度 <strong>等于</strong> 这两块木板的高度之和。每块原始木板 <strong>最多</strong> 只能使用一次，并且不需要使用所有的原始木板。

返回可以建造的栅栏的 <strong>最大可能宽度</strong>。

<strong>示例 1：</strong>

<strong>输入：</strong> planks = [1,3,2,5,7,5,4,2,1]

<strong>输出：</strong> 4

<strong>解释：</strong>

我们可以得到四块高度为 5 的木板。

- `planks[3] = 5`

- `planks[5] = 5`

- `planks[0] + planks[6] = 1 + 4 = 5`

- `planks[1] + planks[2] = 3 + 2 = 5`

因此，最大宽度为 4。

<strong>示例 2：</strong>

<strong>输入：</strong> planks = [2,3,7]

<strong>输出：</strong> 1

<strong>解释：</strong>

- 即使组合两块不同的原始木板，也不可能形成两块高度相同的木板。

- 由于不需要使用所有的原始木板，我们可以选择任意一块木板作为栅栏。

- 因此，最大可能宽度为 1。

<strong>提示：</strong>

- `1 <= planks.length <= 1000`

- `1 <= planks[i] <= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**栅栏的最宽宽度**。它被标记为「数组、哈希表、计数、枚举」，难度为「困难」。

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
    def maximumWidth(self, planks: list[int]) -> int:
        from collections import Counter
        cnt = Counter(planks)
        vals = sorted(cnt)
        pairs = {}
        best = max(cnt.values())
        for i in range(len(vals)):
            vi = vals[i]
            fi = cnt[vi]
            if fi >= 2:
                h2 = vi + vi
                pairs[h2] = pairs.get(h2, 0) + fi // 2
            for j in range(i + 1, len(vals)):
                vj = vals[j]
                h = vi + vj
                pairs[h] = pairs.get(h, 0) + (fi if fi < cnt[vj] else cnt[vj])
        for h, p in pairs.items():
            total = p + cnt.get(h, 0)
            if total > best:
                best = total
        return best

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 9 行：`for i in range(len(vals)):` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 23 行 `return best` |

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
    A["读题：栅栏的最宽宽度"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

