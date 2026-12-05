---
title: "381. O(1) 时间插入、删除和获取随机元素 - 允许重复"
problem_id: "381"
slug: "insert-delete-getrandom-o1-duplicates-allowed"
difficulty: "困难"
category: "哈希表"
tags: ["设计", "数组", "哈希表", "数学", "随机化"]
language: "Python 3"
source: "https://leetcode.cn/problems/insert-delete-getrandom-o1-duplicates-allowed/"
generated: "2026-12-05"
---

# 381. O(1) 时间插入、删除和获取随机元素 - 允许重复

> **难度**：困难　**主题**：设计 · 数组 · 哈希表 · 数学 · 随机化　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/insert-delete-getrandom-o1-duplicates-allowed/)

## 一、题意与约束

`RandomizedCollection` 是一种包含数字集合(可能是重复的)的数据结构。它应该支持插入和删除特定元素，以及删除随机元素。

实现 `RandomizedCollection` 类:

- `RandomizedCollection()`初始化空的 `RandomizedCollection` 对象。

- `bool insert(int val)` 将一个 `val` 项插入到集合中，即使该项已经存在。如果该项不存在，则返回 `true` ，否则返回 `false` 。

- `bool remove(int val)` 如果存在，从集合中移除一个 `val` 项。如果该项存在，则返回 `true` ，否则返回 `false` 。注意，如果 `val` 在集合中出现多次，我们只删除其中一个。

- `int getRandom()` 从当前的多个元素集合中返回一个随机元素。每个元素被返回的概率与集合中包含的相同值的数量 <strong>线性相关</strong> 。

您必须实现类的函数，使每个函数的 <strong>平均</strong> 时间复杂度为 `O(1)` 。

<strong>注意：</strong>生成测试用例时，只有在 `RandomizedCollection` 中 <strong>至少有一项</strong> 时，才会调用 `getRandom` 。

<strong>示例 1:</strong>

```
输入
["RandomizedCollection", "insert", "insert", "insert", "getRandom", "remove", "getRandom"]
[[], [1], [1], [2], [], [1], []]
输出
[null, true, false, true, 2, true, 1]

解释
RandomizedCollection collection = new RandomizedCollection();// 初始化一个空的集合。
collection.insert(1); // 返回 true，因为集合不包含 1。
 // 将 1 插入到集合中。
collection.insert(1); // 返回 false，因为集合包含 1。
 // 将另一个 1 插入到集合中。集合现在包含 [1,1]。
collection.insert(2); // 返回 true，因为集合不包含 2。
 // 将 2 插入到集合中。集合现在包含 [1,1,2]。
collection.getRandom(); // getRandom 应当:
 // 有 2/3 的概率返回 1,
 // 1/3 的概率返回 2。
collection.remove(1); // 返回 true，因为集合包含 1。
 // 从集合中移除 1。集合现在包含 [1,2]。
collection.getRandom(); // getRandom 应该返回 1 或 2，两者的可能性相同。
```

<strong>提示:</strong>

- `-2³¹<= val <= 2³¹- 1`

- `insert`, `remove` 和 `getRandom` 最多 <strong>总共</strong> 被调用 `2 * 10⁵` 次

- 当调用 `getRandom` 时，数据结构中 <strong>至少有一个</strong> 元素

## 二、思考过程

先抓住题目的对象与目标：**O(1) 时间插入、删除和获取随机元素 - 允许重复**。它被标记为「设计、数组、哈希表、数学」，难度为「困难」。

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
import random

class RandomizedCollection:

    def __init__(self):
        self.nums = []
        self.pos = {}

    def insert(self, val: int) -> bool:
        self.pos.setdefault(val, set()).add(len(self.nums))
        self.nums.append(val)
        return len(self.pos[val]) == 1

    def remove(self, val: int) -> bool:
        if val not in self.pos:
            return False
        i = self.pos[val].pop()
        last = self.nums.pop()
        if i < len(self.nums):
            self.nums[i] = last
            self.pos[last].discard(len(self.nums))
            self.pos[last].add(i)
        if not self.pos[val]:
            del self.pos[val]
        return True

    def getRandom(self) -> int:
        return random.choice(self.nums)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 没有显式循环，逻辑由常数次分支或库函数完成 |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 12 行 `return len(self.pos[val]) == 1`；第 16 行 `return False` |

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
    A["读题：O(1) 时间插入、删除和获取随机元素 - 允许重复"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

