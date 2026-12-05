---
title: "2353. 设计食物评分系统"
problem_id: "2353"
slug: "design-a-food-rating-system"
difficulty: "中等"
category: "哈希表"
tags: ["设计", "数组", "哈希表", "字符串", "有序集合", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/design-a-food-rating-system/"
generated: "2026-12-05"
---

# 2353. 设计食物评分系统

> **难度**：中等　**主题**：设计 · 数组 · 哈希表 · 字符串 · 有序集合 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/design-a-food-rating-system/)

## 一、题意与约束

设计一个支持下述操作的食物评分系统：

- <strong>修改</strong> 系统中列出的某种食物的评分。

- 返回系统中某一类烹饪方式下评分最高的食物。

实现 `FoodRatings` 类：

- `FoodRatings(String[] foods, String[] cuisines, int[] ratings)` 初始化系统。食物由 `foods`、`cuisines` 和 `ratings` 描述，长度均为 `n` 。

- `foods[i]` 是第 `i` 种食物的名字。

- `cuisines[i]` 是第 `i` 种食物的烹饪方式。

- `ratings[i]` 是第 `i` 种食物的最初评分。

- `void changeRating(String food, int newRating)` 修改名字为 `food` 的食物的评分。

- `String highestRated(String cuisine)` 返回指定烹饪方式 `cuisine` 下评分最高的食物的名字。如果存在并列，返回 <strong>字典序较小</strong> 的名字。

注意，字符串 `x` 的字典序比字符串 `y` 更小的前提是：`x` 在字典中出现的位置在 `y` 之前，也就是说，要么 `x` 是 `y` 的前缀，或者在满足 `x[i] != y[i]` 的第一个位置 `i` 处，`x[i]` 在字母表中出现的位置在 `y[i]` 之前。

<strong>示例：</strong>

```
输入
["FoodRatings", "highestRated", "highestRated", "changeRating", "highestRated", "changeRating", "highestRated"]
[[["kimchi", "miso", "sushi", "moussaka", "ramen", "bulgogi"], ["korean", "japanese", "japanese", "greek", "japanese", "korean"], [9, 12, 8, 15, 14, 7]], ["korean"], ["japanese"], ["sushi", 16], ["japanese"], ["ramen", 16], ["japanese"]]
输出
[null, "kimchi", "ramen", null, "sushi", null, "ramen"]

解释
FoodRatings foodRatings = new FoodRatings(["kimchi", "miso", "sushi", "moussaka", "ramen", "bulgogi"], ["korean", "japanese", "japanese", "greek", "japanese", "korean"], [9, 12, 8, 15, 14, 7]);
foodRatings.highestRated("korean"); // 返回 "kimchi"
 // "kimchi" 是分数最高的韩式料理，评分为 9 。
foodRatings.highestRated("japanese"); // 返回 "ramen"
 // "ramen" 是分数最高的日式料理，评分为 14 。
foodRatings.changeRating("sushi", 16); // "sushi" 现在评分变更为 16 。
foodRatings.highestRated("japanese"); // 返回 "sushi"
 // "sushi" 是分数最高的日式料理，评分为 16 。
foodRatings.changeRating("ramen", 16); // "ramen" 现在评分变更为 16 。
foodRatings.highestRated("japanese"); // 返回 "ramen"
 // "sushi" 和 "ramen" 的评分都是 16 。
 // 但是，"ramen" 的字典序比 "sushi" 更小。
```

<strong>提示：</strong>

- `1 <= n <= 2 * 10⁴`

- `n == foods.length == cuisines.length == ratings.length`

- `1 <= foods[i].length, cuisines[i].length <= 10`

- `foods[i]`、`cuisines[i]` 由小写英文字母组成

- `1 <= ratings[i] <= 10⁸`

- `foods` 中的所有字符串 <strong>互不相同</strong>

- 在对 `changeRating` 的所有调用中，`food` 是系统中食物的名字。

- 在对 `highestRated` 的所有调用中，`cuisine` 是系统中 <strong>至少一种</strong> 食物的烹饪方式。

- 最多调用 `changeRating` 和 `highestRated` <strong>总计</strong> `2 * 10⁴` 次

## 二、思考过程

先抓住题目的对象与目标：**设计食物评分系统**。它被标记为「设计、数组、哈希表、字符串」，难度为「中等」。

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
import heapq
from collections import defaultdict

class FoodRatings:
    def __init__(self, foods, cuisines, ratings):
        self.food_c = {}
        self.food_r = {}
        self.heap = defaultdict(list)
        for f, c, r in zip(foods, cuisines, ratings):
            self.food_c[f] = c
            self.food_r[f] = r
            heapq.heappush(self.heap[c], (-r, f))

    def changeRating(self, food, newRating):
        self.food_r[food] = newRating
        heapq.heappush(self.heap[self.food_c[food]], (-newRating, food))

    def highestRated(self, cuisine):
        h = self.heap[cuisine]
        while h and -h[0][0] != self.food_r[h[0][1]]:
            heapq.heappop(h)
        return h[0][1]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 9 行：`for f, c, r in zip(foods, cuisines, ratings):` |
| 分支 | 0 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引；堆维护候选顺序 |
| 返回 | 第 22 行 `return h[0][1]` |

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
    A["读题：设计食物评分系统"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

