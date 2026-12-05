---
title: "3408. 设计任务管理器"
problem_id: "3408"
slug: "design-task-manager"
difficulty: "中等"
category: "哈希表"
tags: ["设计", "哈希表", "有序集合", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/design-task-manager/"
generated: "2026-12-05"
---

# 3408. 设计任务管理器

> **难度**：中等　**主题**：设计 · 哈希表 · 有序集合 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/design-task-manager/)

## 一、题意与约束

一个任务管理器系统可以让用户管理他们的任务，每个任务有一个优先级。这个系统需要高效地处理添加、修改、执行和删除任务的操作。

请你设计一个 `TaskManager` 类：

- 

`TaskManager(vector<vector<int>>& tasks)` 初始化任务管理器，初始化的数组格式为 `[userId, taskId, priority]` ，表示给 `userId` 添加一个优先级为 `priority` 的任务 `taskId` 。

- 

`void add(int userId, int taskId, int priority)` 表示给用户 `userId` 添加一个优先级为 `priority` 的任务 `taskId` ，输入 <strong>保证</strong>`taskId` 不在系统中。

- 

`void edit(int taskId, int newPriority)` 更新已经存在的任务 `taskId` 的优先级为 `newPriority` 。输入 <strong>保证</strong> `taskId` 存在于系统中。

- 

`void rmv(int taskId)` 从系统中删除任务 `taskId` 。输入 <strong>保证</strong> `taskId` 存在于系统中。

- 

`int execTop()` 执行所有用户的任务中优先级 <strong>最高</strong> 的任务，如果有多个任务优先级相同且都为 <strong>最高</strong> ，执行 `taskId` 最大的一个任务。执行完任务后，`taskId`<strong></strong>从系统中 <strong>删除</strong> 。同时请你返回这个任务所属的用户 `userId` 。如果不存在任何任务，返回 -1 。

<strong>注意</strong> ，一个用户可能被安排多个任务。

<strong>示例 1：</strong>

<strong>输入：</strong>

["TaskManager", "add", "edit", "execTop", "rmv", "add", "execTop"]

[[[[1, 101, 10], [2, 102, 20], [3, 103, 15]]], [4, 104, 5], [102, 8], [], [101], [5, 105, 15], []]

<strong>输出：</strong>

[null, null, null, 3, null, null, 5] 

<strong>解释：</strong>

TaskManager taskManager = new TaskManager([[1, 101, 10], [2, 102, 20], [3, 103, 15]]); // 分别给用户 1 ，2 和 3 初始化一个任务。

taskManager.add(4, 104, 5); // 给用户 4 添加优先级为 5 的任务 104 。

taskManager.edit(102, 8); // 更新任务 102 的优先级为 8 。

taskManager.execTop(); // 返回 3 。执行用户 3 的任务 103 。

taskManager.rmv(101); // 将系统中的任务 101 删除。

taskManager.add(5, 105, 15); // 给用户 5 添加优先级为 15 的任务 105 。

taskManager.execTop(); // 返回 5 。执行用户 5 的任务 105 。

<strong>提示：</strong>

- `1 <= tasks.length <= 10⁵`

- `0 <= userId <= 10⁵`

- `0 <= taskId <= 10⁵`

- `0 <= priority <= 10⁹`

- `0 <= newPriority <= 10⁹`

- `add` ，`edit` ，`rmv` 和 `execTop` 的总操作次数 <strong>加起来</strong> 不超过 `2 * 10⁵` 次。

- 输入保证 `taskId` 是合法的。

## 二、思考过程

先抓住题目的对象与目标：**设计任务管理器**。它被标记为「设计、哈希表、有序集合、堆」，难度为「中等」。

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
class TaskManager:
    def __init__(self, tasks: List[List[int]]):
        self.tasks = {}
        self.h = []
        for u, t, p in tasks:
            self.tasks[t] = (p, u)
            heapq.heappush(self.h, (-p, -t))

    def add(self, userId: int, taskId: int, priority: int) -> None:
        self.tasks[taskId] = (priority, userId)
        heapq.heappush(self.h, (-priority, -taskId))

    def edit(self, taskId: int, newPriority: int) -> None:
        u = self.tasks[taskId][1]
        self.tasks[taskId] = (newPriority, u)
        heapq.heappush(self.h, (-newPriority, -taskId))

    def rmv(self, taskId: int) -> None:
        self.tasks.pop(taskId, None)

    def execTop(self) -> int:
        while self.h:
            np, nt = self.h[0]
            p = -np
            t = -nt
            if t in self.tasks and self.tasks[t][0] == p:
                heapq.heappop(self.h)
                u = self.tasks.pop(t)[1]
                return u
            heapq.heappop(self.h)
        return -1

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 6 行：`for u, t, p in tasks:` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引；堆维护候选顺序 |
| 返回 | 第 30 行 `return u`；第 32 行 `return -1` |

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
    A["读题：设计任务管理器"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

