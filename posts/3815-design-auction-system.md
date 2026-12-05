---
title: "3815. 设计拍卖系统"
problem_id: "3815"
slug: "design-auction-system"
difficulty: "中等"
category: "综合算法"
tags: []
language: "Python 3"
source: "https://leetcode.cn/problems/design-auction-system/"
generated: "2026-12-05"
---

# 3815. 设计拍卖系统

> **难度**：中等　**主题**：算法　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/design-auction-system/)

## 一、题意与约束

请你设计一个拍卖系统，该系统可以实时管理来自多个用户的出价。

每个出价都与一个 `userId`（用户 ID）、一个 `itemId`（商品 ID）和一个 `bidAmount`（出价金额）相关联。

实现 `AuctionSystem` 类：

- `AuctionSystem()`: 初始化 `AuctionSystem` 对象。

- `void addBid(int userId, int itemId, int bidAmount)`: 为 `itemId` 添加 `userId` 的一条新的出价，金额为 `bidAmount`。如果同一个 `userId` 已经对 `itemId` 出过价，则 <strong>用新的`bidAmount`替换</strong> 原有出价。

- `void updateBid(int userId, int itemId, int newAmount)`: 将 `userId` 对 `itemId` 的已有出价更新为 `newAmount`。题目数据 <strong>保证</strong>此出价 <strong>一定存在</strong>。

- `void removeBid(int userId, int itemId)`: 移除 `userId` 对 `itemId` 的出价。题目数据 <strong>保证</strong> 此出价<strong>一定存在</strong>。

- `int getHighestBidder(int itemId)`: 返回对 `itemId` 出价最高的用户 `userId`。如果有多个用户的出价<strong>相同且最高</strong>，返回 `userId` 较大的用户。如果该商品没有任何出价，则返回 -1。

<strong>示例 1：</strong>

<strong>输入:</strong>

["AuctionSystem", "addBid", "addBid", "getHighestBidder", "updateBid", "getHighestBidder", "removeBid", "getHighestBidder", "getHighestBidder"]

[[], [1, 7, 5], [2, 7, 6], [7], [1, 7, 8], [7], [2, 7], [7], [3]]

<strong>输出:</strong>

[null, null, null, 2, null, 1, null, 1, -1]

<strong>解释:</strong>

```
AuctionSystem auctionSystem = new AuctionSystem(); // 初始化拍卖系统
auctionSystem.addBid(1, 7, 5); // 用户 1 对商品 7 出价 5
auctionSystem.addBid(2, 7, 6); // 用户 2 对商品 7 出价 6
auctionSystem.getHighestBidder(7); // 返回 2，因为用户 2 的出价最高
auctionSystem.updateBid(1, 7, 8); // 用户 1 更新对商品 7 的出价为 8
auctionSystem.getHighestBidder(7); // 返回 1，因为用户 1 的出价现在最高
auctionSystem.removeBid(2, 7); // 移除用户 2 对商品 7 的出价
auctionSystem.getHighestBidder(7); // 返回 1，因为用户 1 是当前最高出价者
auctionSystem.getHighestBidder(3); // 返回 -1，因为商品 3 没有任何出价
```

<strong>提示：</strong>

- `1 <= userId, itemId <= 5 * 10⁴`

- `1 <= bidAmount, newAmount <= 10⁹`

- 最多调用 `5 * 10⁴` 次 `addBid`、`updateBid`、`removeBid` 和 `getHighestBidder`。

- 输入保证，对于 `updateBid` 和 `removeBid` 操作，给定的 `userId` 和 `itemId` 的出价一定有效。

## 二、思考过程

先抓住题目的对象与目标：**设计拍卖系统**。它被标记为「基础算法」，难度为「中等」。

第一层思考：先把输入、输出与约束形式化，再寻找可复用的子结构；用不变量约束每一步，最后检查边界与复杂度。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **综合算法**。形式化建模如下：

将问题抽象为状态空间 $(X,\to)$，解是一条从初始状态到目标状态的路径。若状态数为 $N$、平均分支为 $b$，朴素搜索代价约为 $O(b^d)$；利用记忆化或单调性可把已计算状态折叠为 $O(N)$。

![综合算法结构示意图](../assets/diagrams/general.svg)

*图：四步框架：形式化、建模、求解、验证。*

## 四、算法设计

1. 形式化输入输出
2. 选择状态表示
3. 迭代或递归求解
4. 验证边界

## 五、代码实现

```python3
import heapq
from collections import defaultdict

class AuctionSystem:
    def __init__(self):
        self.bids = defaultdict(dict)
        self.heaps = defaultdict(list)

    def addBid(self, userId: int, itemId: int, bidAmount: int) -> None:
        self.bids[itemId][userId] = bidAmount
        heapq.heappush(self.heaps[itemId], (-bidAmount, -userId))

    def updateBid(self, userId: int, itemId: int, newAmount: int) -> None:
        self.bids[itemId][userId] = newAmount
        heapq.heappush(self.heaps[itemId], (-newAmount, -userId))

    def removeBid(self, userId: int, itemId: int) -> None:
        self.bids[itemId].pop(userId, None)

    def getHighestBidder(self, itemId: int) -> int:
        b = self.bids.get(itemId)
        if not b:
            return -1
        h = self.heaps[itemId]
        while h:
            negAmt, negUser = h[0]
            u = -negUser
            amt = -negAmt
            if b.get(u) == amt:
                return u
            heapq.heappop(h)
        return -1

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 25 行：`while h:` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引；堆维护候选顺序 |
| 返回 | 第 23 行 `return -1`；第 30 行 `return u` |

代码的骨架是“维护 综合算法 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

对状态数或递归深度归纳：初始状态正确；每次转移只依赖已证明正确的状态，终止时得到目标解。

## 八、复杂度分析

- **时间**：O(n)（线性扫描）
- **空间**：O(1) 或 O(n)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 输入为空
- 答案不存在
- 极端数据规模

## 十、算法地图

```mermaid
flowchart LR
    A["读题：设计拍卖系统"] --> B["抽象：综合算法"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **综合算法** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

