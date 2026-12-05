---
title: "432. 全 O(1) 的数据结构"
problem_id: "432"
slug: "all-oone-data-structure"
difficulty: "困难"
category: "哈希表"
tags: ["设计", "哈希表", "链表", "双向链表"]
language: "Python 3"
source: "https://leetcode.cn/problems/all-oone-data-structure/"
generated: "2026-12-05"
---

# 432. 全 O(1) 的数据结构

> **难度**：困难　**主题**：设计 · 哈希表 · 链表 · 双向链表　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/all-oone-data-structure/)

## 一、题意与约束

请你设计一个用于存储字符串计数的数据结构，并能够返回计数最小和最大的字符串。

实现 `AllOne` 类：

- `AllOne()` 初始化数据结构的对象。

- `inc(String key)` 字符串 `key` 的计数增加 `1` 。如果数据结构中尚不存在 `key` ，那么插入计数为 `1` 的 `key` 。

- `dec(String key)` 字符串 `key` 的计数减少 `1` 。如果 `key` 的计数在减少后为 `0` ，那么需要将这个 `key` 从数据结构中删除。测试用例保证：在减少计数前，`key` 存在于数据结构中。

- `getMaxKey()` 返回任意一个计数最大的字符串。如果没有元素存在，返回一个空字符串 `""` 。

- `getMinKey()` 返回任意一个计数最小的字符串。如果没有元素存在，返回一个空字符串 `""` 。

<strong>注意：</strong>每个函数都应当满足 `O(1)` 平均时间复杂度。

<strong>示例：</strong>

```
输入
["AllOne", "inc", "inc", "getMaxKey", "getMinKey", "inc", "getMaxKey", "getMinKey"]
[[], ["hello"], ["hello"], [], [], ["leet"], [], []]
输出
[null, null, null, "hello", "hello", null, "hello", "leet"]

解释
AllOne allOne = new AllOne();
allOne.inc("hello");
allOne.inc("hello");
allOne.getMaxKey(); // 返回 "hello"
allOne.getMinKey(); // 返回 "hello"
allOne.inc("leet");
allOne.getMaxKey(); // 返回 "hello"
allOne.getMinKey(); // 返回 "leet"
```

<strong>提示：</strong>

- `1 <= key.length <= 10`

- `key` 由小写英文字母组成

- 测试用例保证：在每次调用 `dec` 时，数据结构中总存在 `key`

- 最多调用 `inc`、`dec`、`getMaxKey` 和 `getMinKey` 方法 `5 * 10⁴` 次

## 二、思考过程

先抓住题目的对象与目标：**全 O(1) 的数据结构**。它被标记为「设计、哈希表、链表、双向链表」，难度为「困难」。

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
class AllOne:
    def __init__(self):
        self.cnt = {}
        self.buckets = {}

    def inc(self, key: str) -> None:
        c = self.cnt.get(key, 0)
        if c:
            self.buckets[c].discard(key)
        self.cnt[key] = c + 1
        self.buckets.setdefault(c + 1, set()).add(key)

    def dec(self, key: str) -> None:
        c = self.cnt[key]
        self.buckets[c].discard(key)
        if c == 1:
            del self.cnt[key]
        else:
            self.cnt[key] = c - 1
            self.buckets.setdefault(c - 1, set()).add(key)

    def getMaxKey(self) -> str:
        if not self.cnt:
            return ""
        for c in range(max(self.cnt.values()), 0, -1):
            b = self.buckets.get(c)
            if b:
                return next(iter(b))
        return ""

    def getMinKey(self) -> str:
        if not self.cnt:
            return ""
        for c in range(1, max(self.cnt.values()) + 1):
            b = self.buckets.get(c)
            if b:
                return next(iter(b))
        return ""

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 25 行：`for c in range(max(self.cnt.values()), 0, -1):` |
| 分支 | 7 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 24 行 `return ""`；第 28 行 `return next(iter(b))` |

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
    A["读题：全 O(1) 的数据结构"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

