---
title: "3664. 两个字母卡牌游戏"
problem_id: "3664"
slug: "two-letter-card-game"
difficulty: "中等"
category: "哈希表"
tags: ["数组", "哈希表", "字符串", "计数", "枚举"]
language: "Python 3"
source: "https://leetcode.cn/problems/two-letter-card-game/"
generated: "2026-12-05"
---

# 3664. 两个字母卡牌游戏

> **难度**：中等　**主题**：数组 · 哈希表 · 字符串 · 计数 · 枚举　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/two-letter-card-game/)

## 一、题意与约束

给你一副由字符串数组 `cards` 表示的牌，每张牌上都显示两个小写字母。

同时给你一个字母 `x`。你按照以下规则进行游戏：

- 从 0 分开始。

- 在每一轮中，你必须从牌堆中找到两张 <strong>兼容的</strong>牌，这两张牌对应的字符串都包含字母 `x`。

- 移除这对牌并获得 <strong>1 分</strong>。

- 当你再也找不到兼容的牌对时，游戏结束。

返回在最优策略下你能获得的 <strong>最大</strong>分数。

如果两张牌的字符串在 <strong>恰好</strong> 1 个位置上不同，则它们是<strong>兼容的</strong>。

<strong>示例 1:</strong>

<strong>输入：</strong> cards = ["aa","ab","ba","ac"], x = "a"

<strong>输出：</strong> 2

<strong>解释：</strong>

- 第一轮，选择并移除 `"ab"` 和 `"ac"`，它们是兼容的，因为仅在下标 1 处不同。

- 第二轮，选择并移除 `"aa"` 和 `"ba"`，它们是兼容的，因为仅在下标 0 处不同。

因为没有更多兼容的牌对，总分为 2。

<strong>示例 2:</strong>

<strong>输入：</strong> cards = ["aa","ab","ba"], x = "a"

<strong>输出：</strong> 1

<strong>解释：</strong>

- 第一轮，选择并移除 `"aa"` 和 `"ba"`。

因为没有更多兼容的牌对，总分为 1。

<strong>示例 3:</strong>

<strong>输入：</strong> cards = ["aa","ab","ba","ac"], x = "b"

<strong>输出：</strong> 0

<strong>解释：</strong>

唯一包含字符 `'b'` 的牌是 `"ab"` 和 `"ba"`。然而，它们在两个下标上都不同，所以它们不兼容。因此，输出为 0。

<strong>提示:</strong>

- `2 <= cards.length <= 10⁵`

- `cards[i].length == 2`

- 每个 `cards[i]` 仅由 `'a'` 到 `'j'` 之间的小写英文字母组成。

- `x` 是一个 `'a'` 到 `'j'` 之间的小写英文字母。

## 二、思考过程

先抓住题目的对象与目标：**两个字母卡牌游戏**。它被标记为「数组、哈希表、字符串、计数」，难度为「中等」。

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
from typing import List

class Solution:
    def score(self, cards: List[str], x: str) -> int:
        A = Counter()
        B = Counter()
        both = 0
        for card in cards:
            a, b = card[0], card[1]
            if a != x and b != x:
                continue
            if a == x and b == x:
                both += 1
            elif a == x:
                A[b] += 1
            else:
                B[a] += 1

        def one_side(cnt, wild):
            total = sum(cnt.values()) + wild
            mx = max(max(cnt.values()) if cnt else 0, wild)
            if total < 2:
                return 0
            return min(total // 2, total - mx)

        best = 0
        for i in range(both + 1):
            best = max(best, one_side(A, i) + one_side(B, both - i))
        return best

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 5 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 10 行：`for card in cards:` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 25 行 `return 0`；第 26 行 `return min(total // 2, total - mx)` |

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
    A["读题：两个字母卡牌游戏"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

