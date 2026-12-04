---
title: "2747. 统计没有收到请求的服务器数目"
problem_id: "2747"
slug: "count-zero-request-servers"
difficulty: "中等"
category: "滑动窗口"
tags: ["数组", "哈希表", "排序", "滑动窗口"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-zero-request-servers/"
generated: "2026-12-04"
---

# 2747. 统计没有收到请求的服务器数目

> **难度**：中等　**主题**：数组 · 哈希表 · 排序 · 滑动窗口　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-zero-request-servers/)

## 一、题意与约束

给你一个整数 `n` ，表示服务器的总数目，再给你一个下标从 <strong>0</strong> 开始的 <strong>二维</strong> 整数数组 `logs` ，其中 `logs[i] = [server_id, time]` 表示 id 为 `server_id` 的服务器在 `time` 时收到了一个请求。

同时给你一个整数 `x` 和一个下标从 <strong>0</strong> 开始的整数数组 `queries` 。

请你返回一个长度等于 `queries.length` 的数组 `arr` ，其中 `arr[i]` 表示在时间区间 `[queries[i] - x, queries[i]]` 内没有收到请求的服务器数目。

注意时间区间是个闭区间。

<strong>示例 1：</strong>

```
输入：n = 3, logs = [[1,3],[2,6],[1,5]], x = 5, queries = [10,11]
输出：[1,2]
解释：
对于 queries[0]：id 为 1 和 2 的服务器在区间 [5, 10] 内收到了请求，所以只有服务器 3 没有收到请求。
对于 queries[1]：id 为 2 的服务器在区间 [6,11] 内收到了请求，所以 id 为 1 和 3 的服务器在这个时间段内没有收到请求。
```

<strong>示例 2：</strong>

```
输入：n = 3, logs = [[2,4],[2,1],[1,2],[3,1]], x = 2, queries = [3,4]
输出：[0,1]
解释：
对于 queries[0]：区间 [1, 3] 内所有服务器都收到了请求。
对于 queries[1]：只有 id 为 3 的服务器在区间 [2,4] 内没有收到请求。
```

<strong>提示：</strong>

- `1 <= n <= 10⁵`

- `1 <= logs.length <= 10⁵`

- `1 <= queries.length <= 10⁵`

- `logs[i].length == 2`

- `1 <= logs[i][0] <= n`

- `1 <= logs[i][1] <= 10⁶`

- `1 <= x <= 10⁵`

- `x < queries[i] <= 10⁶`

## 二、思考过程

先抓住题目的对象与目标：**统计没有收到请求的服务器数目**。它被标记为「数组、哈希表、排序、滑动窗口」，难度为「中等」。

第一层思考：区间答案只依赖窗口内部状态。左右端点都单调向右，扩张时加入一个元素，收缩时移除一个元素，避免每次重算整个区间。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **滑动窗口**。形式化建模如下：

窗口记为半开区间 $[l,r)$，维护不变量 $I(l,r)$。扩张时 $r\leftarrow r+1$，收缩时 $l\leftarrow l+1$。由于两个指针单调不减，总移动次数满足
$$\sum \Delta l+\sum \Delta r\le 2n,$$
因此整体是线性的。

![滑动窗口结构示意图](../assets/diagrams/window.svg)

*图：双指针窗口：左右端点单调右移。*

## 四、算法设计

1. 初始化左右指针与窗口状态
2. 右端扩张
3. 不合法时左端收缩
4. 每个合法窗口更新答案

## 五、代码实现

```python3
from collections import Counter

class Solution:
    def countServers(self, n: int, logs: List[List[int]], x: int, queries: List[int]) -> List[int]:
        logs.sort(key=lambda t: t[1])
        order = sorted(range(len(queries)), key=lambda i: queries[i])
        freq = Counter()
        active = 0
        left = right = 0
        ans = [0] * len(queries)
        for qi in order:
            q = queries[qi]
            while right < len(logs) and logs[right][1] <= q:
                sid = logs[right][0]
                if freq[sid] == 0:
                    active += 1
                freq[sid] += 1
                right += 1
            while left < right and logs[left][1] < q - x:
                sid = logs[left][0]
                freq[sid] -= 1
                if freq[sid] == 0:
                    active -= 1
                left += 1
            ans[qi] = n - active
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 11 行：`for qi in order:` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 26 行 `return ans` |

代码的骨架是“维护 滑动窗口 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

扩张保持“候选窗口”性质，收缩移除不再可行的左端；两指针单调，故不遗漏任何合法区间。

## 八、复杂度分析

- **时间**：O(n)（左右指针各单调移动一次）
- **空间**：O(1) 或 O(k)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 窗口收缩的停止条件
- 空窗口是否合法
- 重复元素对窗口状态的影响

## 十、算法地图

```mermaid
flowchart LR
    A["读题：统计没有收到请求的服务器数目"] --> B["抽象：滑动窗口"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **滑动窗口** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

