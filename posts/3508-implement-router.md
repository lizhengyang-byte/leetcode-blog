---
title: "3508. 设计路由器"
problem_id: "3508"
slug: "implement-router"
difficulty: "中等"
category: "二分查找"
tags: ["设计", "队列", "数组", "哈希表", "二分查找", "有序集合"]
language: "Python 3"
source: "https://leetcode.cn/problems/implement-router/"
generated: "2026-12-05"
---

# 3508. 设计路由器

> **难度**：中等　**主题**：设计 · 队列 · 数组 · 哈希表 · 二分查找 · 有序集合　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/implement-router/)

## 一、题意与约束

请你设计一个数据结构来高效管理网络路由器中的数据包。每个数据包包含以下属性：

- `source`：生成该数据包的机器的唯一标识符。

- `destination`：目标机器的唯一标识符。

- `timestamp`：该数据包到达路由器的时间戳。

实现 `Router` 类：

`Router(int memoryLimit)`：初始化路由器对象，并设置固定的内存限制。

- `memoryLimit` 是路由器在任意时间点可以存储的 <strong>最大</strong> 数据包数量。

- 如果添加一个新数据包会超过这个限制，则必须移除 <strong>最旧的</strong> 数据包以腾出空间。

`bool addPacket(int source, int destination, int timestamp)`：将具有给定属性的数据包添加到路由器。

- 如果路由器中已经存在一个具有相同 `source`、`destination` 和 `timestamp` 的数据包，则视为重复数据包。

- 如果数据包成功添加（即不是重复数据包），返回 `true`；否则返回 `false`。

`int[] forwardPacket()`：以 FIFO（先进先出）顺序转发下一个数据包。

- 从存储中移除该数据包。

- 以数组 `[source, destination, timestamp]` 的形式返回该数据包。

- 如果没有数据包可以转发，则返回空数组。

`int getCount(int destination, int startTime, int endTime)`：

- 返回当前存储在路由器中（即尚未转发）的，且目标地址为指定 `destination` 且时间戳在范围 `[startTime, endTime]`（包括两端）内的数据包数量。

<strong>注意</strong>：对于 `addPacket` 的查询会按照 `timestamp` 的非递减顺序进行。

<strong>示例 1：</strong>

<strong>输入：</strong>

["Router", "addPacket", "addPacket", "addPacket", "addPacket", "addPacket", "forwardPacket", "addPacket", "getCount"]

[[3], [1, 4, 90], [2, 5, 90], [1, 4, 90], [3, 5, 95], [4, 5, 105], [], [5, 2, 110], [5, 100, 110]]

<strong>输出：</strong>

[null, true, true, false, true, true, [2, 5, 90], true, 1] 

<strong>解释：</strong>

`Router router = new Router(3);` // 初始化路由器，内存限制为 3。

`router.addPacket(1, 4, 90);` // 数据包被添加，返回 True。

`router.addPacket(2, 5, 90);` // 数据包被添加，返回 True。

`router.addPacket(1, 4, 90);` // 这是一个重复数据包，返回 False。

`router.addPacket(3, 5, 95);` // 数据包被添加，返回 True。

`router.addPacket(4, 5, 105);` // 数据包被添加，`[1, 4, 90]` 被移除，因为数据包数量超过限制，返回 True。

`router.forwardPacket();` // 转发数据包 `[2, 5, 90]` 并将其从路由器中移除。

`router.addPacket(5, 2, 110);` // 数据包被添加，返回 True。

`router.getCount(5, 100, 110);` // 唯一目标地址为 5 且时间在 `[100, 110]` 范围内的数据包是 `[4, 5, 105]`，返回 1。

<strong>示例 2：</strong>

<strong>输入：</strong>

["Router", "addPacket", "forwardPacket", "forwardPacket"]

[[2], [7, 4, 90], [], []]

<strong>输出：</strong>

[null, true, [7, 4, 90], []] 

<strong>解释：</strong>

`Router router = new Router(2);` // 初始化路由器，内存限制为 2。

`router.addPacket(7, 4, 90);` // 返回 True。

`router.forwardPacket();` // 返回 `[7, 4, 90]`。

`router.forwardPacket();` // 没有数据包可以转发，返回 `[]`。

<strong>提示：</strong>

- `2 <= memoryLimit <= 10⁵`

- `1 <= source, destination <= 2 * 10⁵`

- `1 <= timestamp <= 10⁹`

- `1 <= startTime <= endTime <= 10⁹`

- `addPacket`、`forwardPacket` 和 `getCount` 方法的总调用次数最多为 `10⁵`。

- 对于 `addPacket` 的查询，`timestamp` 按非递减顺序给出。

## 二、思考过程

先抓住题目的对象与目标：**设计路由器**。它被标记为「设计、队列、数组、哈希表」，难度为「中等」。

第一层思考：答案空间具有单调性：若某个候选可行，则比它更保守的候选也可行（或反之）。于是不必逐项枚举，只需维护一个始终包含答案的区间。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **二分查找**。形式化建模如下：

设候选域为有序集合 $A$，谓词 $P:A\to\lbrace 0,1\rbrace$ 单调：$P(x)=1\Rightarrow P(y)=1\ (y\ge x)$。二分维护区间 $[L,R]$，并保持“答案始终在区间内”的不变量：
$$L\le x^{*}<R,\qquad mid=\left\lfloor\frac{L+R}{2}\right\rfloor.$$
每轮排除一半，区间长度满足 $R-L\le 2^{-t}(R_0-L_0)$，故至多 $O(\log n)$ 轮。

![二分查找结构示意图](../assets/diagrams/binary.svg)

*图：区间折半：每轮排除一半候选。*

## 四、算法设计

1. 确定单调谓词
2. 设定闭/半开区间
3. 循环折半并保持不变量
4. 返回边界答案

## 五、代码实现

```python3
import bisect
from collections import deque
class Router:
    def __init__(self, memoryLimit: int):
        self.limit = memoryLimit
        self.q = deque()
        self.seen = set()
        self.dest = {}
        self.off = {}

    def addPacket(self, source: int, destination: int, timestamp: int) -> bool:
        key = (source, destination, timestamp)
        if key in self.seen:
            return False
        if len(self.q) >= self.limit:
            self._evict()
        self.q.append(key)
        self.seen.add(key)
        lst = self.dest.setdefault(destination, [])
        lst.append(timestamp)
        self.off.setdefault(destination, 0)
        return True

    def _evict(self):
        key = self.q.popleft()
        self.seen.discard(key)
        d = key[1]
        self.off[d] += 1

    def forwardPacket(self):
        if not self.q:
            return []
        key = self.q.popleft()
        self.seen.discard(key)
        d = key[1]
        self.off[d] += 1
        return list(key)

    def getCount(self, destination: int, startTime: int, endTime: int) -> int:
        lst = self.dest.get(destination)
        if not lst:
            return 0
        lo = self.off.get(destination, 0)
        if lo >= len(lst):
            return 0
        i = bisect.bisect_left(lst, startTime, lo)
        j = bisect.bisect_right(lst, endTime, lo)
        return max(0, j - i)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 没有显式循环，逻辑由常数次分支或库函数完成 |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引；队列控制搜索顺序 |
| 返回 | 第 14 行 `return False`；第 22 行 `return True` |

代码的骨架是“维护 二分查找 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

不变量：答案始终位于当前区间。折半时被排除的一半不可能含答案，归纳得区间收敛到唯一答案。

## 八、复杂度分析

- **时间**：O(log n) 量级（每次把候选区间折半）
- **空间**：O(1) 或 O(log n)（取决于是否保留辅助数组）

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 区间取闭还是半开
- `mid` 是否可能死循环
- 谓词等号边界

## 十、算法地图

```mermaid
flowchart LR
    A["读题：设计路由器"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

