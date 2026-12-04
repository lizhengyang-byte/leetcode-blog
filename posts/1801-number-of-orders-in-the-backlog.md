---
title: "1801. 积压订单中的订单总数"
problem_id: "1801"
slug: "number-of-orders-in-the-backlog"
difficulty: "中等"
category: "堆与有序集合"
tags: ["数组", "模拟", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/number-of-orders-in-the-backlog/"
generated: "2026-12-04"
---

# 1801. 积压订单中的订单总数

> **难度**：中等　**主题**：数组 · 模拟 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/number-of-orders-in-the-backlog/)

## 一、题意与约束

给你一个二维整数数组 `orders` ，其中每个 `orders[i] = [price<sub>i</sub>, amount<sub>i</sub>, orderType<sub>i</sub>]` 表示有 `amount<sub>i</sub>`<sub></sub>笔类型为 `orderType<sub>i</sub>` 、价格为 `price<sub>i</sub>` 的订单。

订单类型 `orderType<sub>i</sub>` 可以分为两种：

- `0` 表示这是一批采购订单 `buy`

- `1` 表示这是一批销售订单 `sell`

注意，`orders[i]` 表示一批共计 `amount<sub>i</sub>` 笔的独立订单，这些订单的价格和类型相同。对于所有有效的 `i` ，由 `orders[i]` 表示的所有订单提交时间均早于 `orders[i+1]` 表示的所有订单。

存在由未执行订单组成的 <strong>积压订单</strong> 。积压订单最初是空的。提交订单时，会发生以下情况：

- 如果该订单是一笔采购订单 `buy` ，则可以查看积压订单中价格 <strong>最低</strong> 的销售订单 `sell` 。如果该销售订单 `sell` 的价格 <strong>低于或等于</strong> 当前采购订单 `buy` 的价格，则匹配并执行这两笔订单，并将销售订单 `sell` 从积压订单中删除。否则，采购订单 `buy` 将会添加到积压订单中。

- 反之亦然，如果该订单是一笔销售订单 `sell` ，则可以查看积压订单中价格 <strong>最高</strong> 的采购订单 `buy` 。如果该采购订单 `buy` 的价格 <strong>高于或等于</strong> 当前销售订单 `sell` 的价格，则匹配并执行这两笔订单，并将采购订单 `buy` 从积压订单中删除。否则，销售订单 `sell` 将会添加到积压订单中。

输入所有订单后，返回积压订单中的 <strong>订单总数</strong> 。由于数字可能很大，所以需要返回对 `10⁹+ 7` 取余的结果。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2021/03/21/ex1.png)

```
输入：orders = [[10,5,0],[15,2,1],[25,1,1],[30,4,0]]
输出：6
解释：输入订单后会发生下述情况：
- 提交 5 笔采购订单，价格为 10 。没有销售订单，所以这 5 笔订单添加到积压订单中。
- 提交 2 笔销售订单，价格为 15 。没有采购订单的价格大于或等于 15 ，所以这 2 笔订单添加到积压订单中。
- 提交 1 笔销售订单，价格为 25 。没有采购订单的价格大于或等于 25 ，所以这 1 笔订单添加到积压订单中。
- 提交 4 笔采购订单，价格为 30 。前 2 笔采购订单与价格最低（价格为 15）的 2 笔销售订单匹配，从积压订单中删除这 2 笔销售订单。第 3 笔采购订单与价格最低的 1 笔销售订单匹配，销售订单价格为 25 ，从积压订单中删除这 1 笔销售订单。积压订单中不存在更多销售订单，所以第 4 笔采购订单需要添加到积压订单中。
最终，积压订单中有 5 笔价格为 10 的采购订单，和 1 笔价格为 30 的采购订单。所以积压订单中的订单总数为 6 。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2021/03/21/ex2.png)

```
输入：orders = [[7,1000000000,1],[15,3,0],[5,999999995,0],[5,1,1]]
输出：999999984
解释：输入订单后会发生下述情况：
- 提交 109 笔销售订单，价格为 7 。没有采购订单，所以这 109 笔订单添加到积压订单中。
- 提交 3 笔采购订单，价格为 15 。这些采购订单与价格最低（价格为 7 ）的 3 笔销售订单匹配，从积压订单中删除这 3 笔销售订单。
- 提交 999999995 笔采购订单，价格为 5 。销售订单的最低价为 7 ，所以这 999999995 笔订单添加到积压订单中。
- 提交 1 笔销售订单，价格为 5 。这笔销售订单与价格最高（价格为 5 ）的 1 笔采购订单匹配，从积压订单中删除这 1 笔采购订单。
最终，积压订单中有 (1000000000-3) 笔价格为 7 的销售订单，和 (999999995-1) 笔价格为 5 的采购订单。所以积压订单中的订单总数为 1999999991 ，等于 999999984 % (109 + 7) 。
```

<strong>提示：</strong>

- `1 <= orders.length <= 10⁵`

- `orders[i].length == 3`

- `1 <= price<sub>i</sub>, amount<sub>i</sub><= 10⁹`

- `orderType<sub>i</sub>` 为 `0` 或 `1`

## 二、思考过程

先抓住题目的对象与目标：**积压订单中的订单总数**。它被标记为「数组、模拟、堆」，难度为「中等」。

第一层思考：每次只需要当前最小/最大候选，而不需要完整排序。堆用局部有序性换取更低的维护成本；有序集合则支持排名与前后驱查询。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **堆与有序集合**。形式化建模如下：

堆维护偏序：父节点不大于（或不小于）子节点。插入与删除堆顶的代价为 $O(\log n)$，取极值为 $O(1)$。若只需前 $k$ 个候选，保留大小为 $k$ 的堆即可把空间压到 $O(k)$。

![堆与有序集合结构示意图](../assets/diagrams/heap.svg)

*图：局部堆序：堆顶始终是当前最优候选。*

## 四、算法设计

1. 选择极值方向
2. 维护容量或堆序
3. 弹出无效候选
4. 取堆顶作为答案

## 五、代码实现

```python3
class Solution:
    def getNumberOfBacklogOrders(self, orders):
        import heapq
        MOD = 10**9 + 7
        buy = []  # max heap of (-price, amount)
        sell = []  # min heap (price, amount)
        for price, amount, typ in orders:
            if typ == 0:
                while amount > 0 and sell and sell[0][0] <= price:
                    sp, sa = heapq.heappop(sell)
                    take = min(amount, sa)
                    amount -= take
                    sa -= take
                    if sa > 0:
                        heapq.heappush(sell, (sp, sa))
                        break
                if amount > 0:
                    heapq.heappush(buy, (-price, amount))
            else:
                while amount > 0 and buy and -buy[0][0] >= price:
                    bp, ba = heapq.heappop(buy)
                    take = min(amount, ba)
                    amount -= take
                    ba -= take
                    if ba > 0:
                        heapq.heappush(buy, (bp, ba))
                        break
                if amount > 0:
                    heapq.heappush(sell, (price, amount))
        total = 0
        for _, a in buy:
            total += a
        for _, a in sell:
            total += a
        return total % MOD

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 7 行：`for price, amount, typ in orders:` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 堆维护候选顺序 |
| 返回 | 第 35 行 `return total % MOD` |

代码的骨架是“维护 堆与有序集合 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

堆序保证堆顶是当前极值；每次弹出后下沉恢复堆序，因此连续取出的序列单调。

## 八、复杂度分析

- **时间**：O(n log n)（堆操作）或 O(n log k)
- **空间**：O(n) 或 O(k)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 堆顶为空
- 相同优先级元素的稳定性
- 容量 k 大于元素数

## 十、算法地图

```mermaid
flowchart LR
    A["读题：积压订单中的订单总数"] --> B["抽象：堆与有序集合"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **堆与有序集合** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

