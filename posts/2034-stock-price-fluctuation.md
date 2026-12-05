---
title: "2034. 股票价格波动"
problem_id: "2034"
slug: "stock-price-fluctuation"
difficulty: "中等"
category: "哈希表"
tags: ["设计", "哈希表", "数据流", "有序集合", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/stock-price-fluctuation/"
generated: "2026-12-05"
---

# 2034. 股票价格波动

> **难度**：中等　**主题**：设计 · 哈希表 · 数据流 · 有序集合 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/stock-price-fluctuation/)

## 一、题意与约束

给你一支股票价格的数据流。数据流中每一条记录包含一个 <strong>时间戳</strong> 和该时间点股票对应的 <strong>价格</strong> 。

不巧的是，由于股票市场内在的波动性，股票价格记录可能不是按时间顺序到来的。某些情况下，有的记录可能是错的。如果两个有相同时间戳的记录出现在数据流中，前一条记录视为错误记录，后出现的记录 <strong>更正</strong> 前一条错误的记录。

请你设计一个算法，实现：

- <strong>更新</strong>股票在某一时间戳的股票价格，如果有之前同一时间戳的价格，这一操作将 <strong>更正</strong> 之前的错误价格。

- 找到当前记录里 <strong>最新股票价格</strong> 。<strong>最新股票价格</strong> 定义为时间戳最晚的股票价格。

- 找到当前记录里股票的 <strong>最高价格</strong> 。

- 找到当前记录里股票的 <strong>最低价格</strong> 。

请你实现 `StockPrice` 类：

- `StockPrice()` 初始化对象，当前无股票价格记录。

- `void update(int timestamp, int price)` 在时间点 `timestamp` 更新股票价格为 `price` 。

- `int current()` 返回股票 <strong>最新价格</strong> 。

- `int maximum()` 返回股票 <strong>最高价格</strong> 。

- `int minimum()` 返回股票 <strong>最低价格</strong> 。

<strong>示例 1：</strong>

```
输入：
["StockPrice", "update", "update", "current", "maximum", "update", "maximum", "update", "minimum"]
[[], [1, 10], [2, 5], [], [], [1, 3], [], [4, 2], []]
输出：
[null, null, null, 5, 10, null, 5, null, 2]

解释：
StockPrice stockPrice = new StockPrice();
stockPrice.update(1, 10); // 时间戳为 [1] ，对应的股票价格为 [10] 。
stockPrice.update(2, 5); // 时间戳为 [1,2] ，对应的股票价格为 [10,5] 。
stockPrice.current(); // 返回 5 ，最新时间戳为 2 ，对应价格为 5 。
stockPrice.maximum(); // 返回 10 ，最高价格的时间戳为 1 ，价格为 10 。
stockPrice.update(1, 3); // 之前时间戳为 1 的价格错误，价格更新为 3 。
 // 时间戳为 [1,2] ，对应股票价格为 [3,5] 。
stockPrice.maximum(); // 返回 5 ，更正后最高价格为 5 。
stockPrice.update(4, 2); // 时间戳为 [1,2,4] ，对应价格为 [3,5,2] 。
stockPrice.minimum(); // 返回 2 ，最低价格时间戳为 4 ，价格为 2 。
```

<strong>提示：</strong>

- `1 <= timestamp, price <= 10⁹`

- `update`，`current`，`maximum` 和 `minimum` <strong>总</strong> 调用次数不超过 `10⁵` 。

- `current`，`maximum` 和 `minimum` 被调用时，`update` 操作 <strong>至少</strong> 已经被调用过 <strong>一次</strong> 。

## 二、思考过程

先抓住题目的对象与目标：**股票价格波动**。它被标记为「设计、哈希表、数据流、有序集合」，难度为「中等」。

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
class StockPrice:
    def __init__(self):
        self.t=0; self.cur={}; self.mx=[]; self.mn=[]
    def update(self, timestamp, price):
        self.cur[timestamp]=price
        if timestamp>self.t: self.t=timestamp
        heapq.heappush(self.mx,(-price,timestamp)); heapq.heappush(self.mn,(price,timestamp))
    def current(self):
        return self.cur[self.t]
    def maximum(self):
        while -self.mx[0][0]!=self.cur[self.mx[0][1]]: heapq.heappop(self.mx)
        return -self.mx[0][0]
    def minimum(self):
        while self.mn[0][0]!=self.cur[self.mn[0][1]]: heapq.heappop(self.mn)
        return self.mn[0][0]
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 12 行：`while -self.mx[0][0]!=self.cur[self.mx[0][1]]: heapq.heappop(self.mx)` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引；堆维护候选顺序 |
| 返回 | 第 10 行 `return self.cur[self.t]`；第 13 行 `return -self.mx[0][0]` |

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
    A["读题：股票价格波动"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

