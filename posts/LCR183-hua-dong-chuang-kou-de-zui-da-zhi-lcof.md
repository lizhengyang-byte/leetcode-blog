---
title: "LCR 183. 望远镜中最高的海拔"
problem_id: "LCR 183"
slug: "hua-dong-chuang-kou-de-zui-da-zhi-lcof"
difficulty: "困难"
category: "滑动窗口"
tags: ["队列", "数组", "滑动窗口", "Monotonic Queue", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/hua-dong-chuang-kou-de-zui-da-zhi-lcof/"
generated: "2026-12-05"
---

# LCR 183. 望远镜中最高的海拔

> **难度**：困难　**主题**：队列 · 数组 · 滑动窗口 · Monotonic Queue · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/hua-dong-chuang-kou-de-zui-da-zhi-lcof/)

## 一、题意与约束

科技馆内有一台虚拟观景望远镜，它可以用来观测特定纬度地区的地形情况。该纬度的海拔数据记于数组 `heights` ，其中 `heights[i]` 表示对应位置的海拔高度。请找出并返回望远镜视野范围 `limit` 内，可以观测到的最高海拔值。

<strong>示例 1：</strong>

```
输入：heights = [14,2,27,-5,28,13,39], limit = 3
输出：[27,27,28,28,39]
解释：
 滑动窗口的位置 最大值
--------------- -----
[14 2 27] -5 28 13 39 27
14 [2 27 -5] 28 13 39 27
14 2 [27 -5 28] 13 39 28
14 2 27 [-5 28 13] 39 28
14 2 27 -5 [28 13 39] 39
```

<strong>提示：</strong>

你可以假设输入总是有效的，在输入数组不为空的情况下：

- `1 <= limit <= heights.length`

- `-10000 <= heights[i] <= 10000`

注意：本题与主站 239 题相同：[https://leetcode.cn/problems/sliding-window-maximum/](https://leetcode.cn/problems/sliding-window-maximum/)

## 二、思考过程

先抓住题目的对象与目标：**望远镜中最高的海拔**。它被标记为「队列、数组、滑动窗口、Monotonic Queue」，难度为「困难」。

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
from typing import List
from collections import deque
class Solution:
    def maxAltitude(self, heights: List[int], limit: int) -> List[int]:
        dq=deque();out=[]
        for i,x in enumerate(heights):
            while dq and heights[dq[-1]]<=x:dq.pop()
            dq.append(i)
            if dq[0]<=i-limit:dq.popleft()
            if i>=limit-1:out.append(heights[dq[0]])
        return out

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 6 行：`for i,x in enumerate(heights):` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 队列控制搜索顺序 |
| 返回 | 第 11 行 `return out` |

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
    A["读题：望远镜中最高的海拔"] --> B["抽象：滑动窗口"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **滑动窗口** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

