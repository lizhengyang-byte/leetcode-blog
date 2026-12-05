---
title: "3829. 设计共享出行系统"
problem_id: "3829"
slug: "design-ride-sharing-system"
difficulty: "中等"
category: "哈希表"
tags: ["设计", "队列", "哈希表", "数据流"]
language: "Python 3"
source: "https://leetcode.cn/problems/design-ride-sharing-system/"
generated: "2026-12-05"
---

# 3829. 设计共享出行系统

> **难度**：中等　**主题**：设计 · 队列 · 哈希表 · 数据流　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/design-ride-sharing-system/)

## 一、题意与约束

现在需要设计一个共享出行系统管理乘客的叫车请求和司机的空闲状态。乘客发出叫车请求，司机在系统中陆续变为可用状态。系统需要按照乘客和司机到达的顺序进行匹配。

实现 `RideSharingSystem` 类：

- `RideSharingSystem()` 初始化系统。

- `void addRider(int riderId)` 添加一个新的乘客，其 ID 为 `riderId`。

- `void addDriver(int driverId)` 添加一个新的司机，其 ID 为 `driverId`。

- `int[] matchDriverWithRider()` 匹配<strong>最早到达的</strong>空闲司机和<strong>最早等待的</strong>乘客，并将这两者从系统中移除。返回一个大小为 2 的整数数组，`result = [driverId, riderId]`，表示匹配成功。如果没有可用的匹配，返回 `[-1, -1]`。

- `void cancelRider(int riderId)` 取消指定 `riderId` 的乘客的叫车请求，<strong>前提是该乘客存在</strong>并且<strong>尚未被匹配</strong>。

<strong>示例 1：</strong>

<strong>输入：</strong>

["RideSharingSystem", "addRider", "addDriver", "addRider", "matchDriverWithRider", "addDriver", "cancelRider", "matchDriverWithRider", "matchDriverWithRider"]

[[], [3], [2], [1], [], [5], [3], [], []]

<strong>输出：</strong>

[null, null, null, null, [2, 3], null, null, [5, 1], [-1, -1]] 

<strong>解释：</strong>

RideSharingSystem rideSharingSystem = new RideSharingSystem(); // 初始化系统

rideSharingSystem.addRider(3); // 乘客 3 加入队列

rideSharingSystem.addDriver(2); // 司机 2 加入队列

rideSharingSystem.addRider(1); // 乘客 1 加入队列

rideSharingSystem.matchDriverWithRider(); // 返回 [2, 3]

rideSharingSystem.addDriver(5); // 司机 5 变为可用

rideSharingSystem.cancelRider(3); // 乘客 3 已被匹配，取消操作无效

rideSharingSystem.matchDriverWithRider(); // 返回 [5, 1]

rideSharingSystem.matchDriverWithRider(); // 返回 [-1, -1]

<strong>示例 2：</strong>

<strong>输入：</strong>

["RideSharingSystem", "addRider", "addDriver", "addDriver", "matchDriverWithRider", "addRider", "cancelRider", "matchDriverWithRider"]

[[], [8], [8], [6], [], [2], [2], []]

<strong>输出：</strong>

[null, null, null, null, [8, 8], null, null, [-1, -1]] 

<strong>解释：</strong>

RideSharingSystem rideSharingSystem = new RideSharingSystem(); // 初始化系统

rideSharingSystem.addRider(8); // 乘客 8 加入队列

rideSharingSystem.addDriver(8); // 司机 8 加入队列

rideSharingSystem.addDriver(6); // 司机 6 加入队列

rideSharingSystem.matchDriverWithRider(); // 返回 [8, 8]

rideSharingSystem.addRider(2); // 乘客 2 加入队列

rideSharingSystem.cancelRider(2); // 乘客 2 取消

rideSharingSystem.matchDriverWithRider(); // 返回 [-1, -1]

<strong>提示：</strong>

- `1 <= riderId, driverId <= 1000`

- 每个 `riderId` 在乘客中是<strong>唯一</strong>的，且最多被添加<strong>一次</strong>。

- 每个 `driverId` 在司机中是<strong>唯一</strong>的，且最多被添加<strong>一次</strong>。

- 最多会调用 1000 次 `addRider`、`addDriver`、`matchDriverWithRider` 和 `cancelRider`。

## 二、思考过程

先抓住题目的对象与目标：**设计共享出行系统**。它被标记为「设计、队列、哈希表、数据流」，难度为「中等」。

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

from collections import deque
from typing import List

class RideSharingSystem:

    def __init__(self):
        self.drivers = deque()
        self.riders = deque()
        self.rset = set()

    def addRider(self, riderId: int) -> None:
        self.riders.append(riderId)
        self.rset.add(riderId)

    def addDriver(self, driverId: int) -> None:
        self.drivers.append(driverId)

    def matchDriverWithRider(self) -> List[int]:
        if self.drivers and self.riders:
            d = self.drivers.popleft()
            r = self.riders.popleft()
            self.rset.discard(r)
            return [d, r]
        return [-1, -1]

    def cancelRider(self, riderId: int) -> None:
        if riderId in self.rset:
            self.riders.remove(riderId)
            self.rset.discard(riderId)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 5 行定义主入口/主体结构 |
| 迭代 | 没有显式循环，逻辑由常数次分支或库函数完成 |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引；队列控制搜索顺序 |
| 返回 | 第 24 行 `return [d, r]`；第 25 行 `return [-1, -1]` |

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
    A["读题：设计共享出行系统"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

