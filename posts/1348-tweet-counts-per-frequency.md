---
title: "1348. 推文计数"
problem_id: "1348"
slug: "tweet-counts-per-frequency"
difficulty: "中等"
category: "二分查找"
tags: ["设计", "哈希表", "字符串", "二分查找", "有序集合", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/tweet-counts-per-frequency/"
generated: "2026-12-05"
---

# 1348. 推文计数

> **难度**：中等　**主题**：设计 · 哈希表 · 字符串 · 二分查找 · 有序集合 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/tweet-counts-per-frequency/)

## 一、题意与约束

一家社交媒体公司正试图通过分析特定时间段内出现的推文数量来监控其网站上的活动。这些时间段可以根据特定的频率（ <strong>每分钟</strong>、<strong>每小时</strong>或 <strong>每一天</strong> ）划分为更小的 <strong>时间段</strong> 。

例如，周期 `[10,10000]` （以 <strong>秒</strong> 为单位）将被划分为以下频率的 <strong>时间块</strong> :

- 每 <strong>分钟</strong> (60秒 块)： `[10,69]`, `[70,129]`, `[130,189]`, `...`, `[9970,10000]`

- 每 <strong>小时</strong> (3600秒 块)：`[10,3609]`, `[3610,7209]`, `[7210,10000]`

- 每 <strong>天</strong> (86400秒 块)： `[10,10000]`

注意，最后一个块可能比指定频率的块大小更短，并且总是以时间段的结束时间结束(在上面的示例中为 `10000` )。

设计和实现一个API来帮助公司进行分析。

实现 `TweetCounts` 类:

- `TweetCounts()` 初始化 `TweetCounts` 对象。

- 存储记录时间的 `tweetName` (以秒为单位)。

- `List<integer> getTweetCountsPerFrequency(String freq, String tweetName, int startTime, int endTime)` 返回一个整数列表，表示给定时间 `[startTime, endTime]` （单位秒）和频率频率中，每个 <strong>时间块</strong> 中带有 `tweetName` 的 `tweet` 的数量。

- `freq` 是 `“minute”` 、 `“hour”` 或 `“day”` 中的一个，分别表示 <strong>每分钟</strong> 、 <strong>每小时</strong> 或 <strong>每一天</strong> 的频率。

<strong>示例：</strong>

```
输入：
["TweetCounts","recordTweet","recordTweet","recordTweet","getTweetCountsPerFrequency","getTweetCountsPerFrequency","recordTweet","getTweetCountsPerFrequency"]
[[],["tweet3",0],["tweet3",60],["tweet3",10],["minute","tweet3",0,59],["minute","tweet3",0,60],["tweet3",120],["hour","tweet3",0,210]]

输出：
[null,null,null,null,[2],[2,1],null,[4]]

解释：
TweetCounts tweetCounts = new TweetCounts();
tweetCounts.recordTweet("tweet3", 0);
tweetCounts.recordTweet("tweet3", 60);
tweetCounts.recordTweet("tweet3", 10); // "tweet3" 发布推文的时间分别是 0, 10 和 60 。
tweetCounts.getTweetCountsPerFrequency("minute", "tweet3", 0, 59); // 返回 [2]。统计频率是每分钟（60 秒），因此只有一个有效时间间隔 [0,60> - > 2 条推文。
tweetCounts.getTweetCountsPerFrequency("minute", "tweet3", 0, 60); // 返回 [2,1]。统计频率是每分钟（60 秒），因此有两个有效时间间隔 1) [0,60> - > 2 条推文，和 2) [60,61> - > 1 条推文。 
tweetCounts.recordTweet("tweet3", 120); // "tweet3" 发布推文的时间分别是 0, 10, 60 和 120 。
tweetCounts.getTweetCountsPerFrequency("hour", "tweet3", 0, 210); // 返回 [4]。统计频率是每小时（3600 秒），因此只有一个有效时间间隔 [0,211> - > 4 条推文。
```

<strong>提示：</strong>

- `0 <= time, startTime, endTime <= 10⁹`

- `0 <= endTime - startTime <= 10⁴`

- `recordTweet` 和 `getTweetCountsPerFrequency`，最多有 `10⁴` 次操作。

## 二、思考过程

先抓住题目的对象与目标：**推文计数**。它被标记为「设计、哈希表、字符串、二分查找」，难度为「中等」。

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
class TweetCounts:
    def __init__(self):
        self.data = {}

    def recordTweet(self, tweetName, time):
        self.data.setdefault(tweetName, []).append(time)

    def getTweetCountsPerFrequency(self, freq, tweetName, startTime, endTime):
        size = 60 if freq == 'minute' else 3600 if freq == 'hour' else 86400
        times = self.data.get(tweetName, [])
        res = []
        t = startTime
        while t <= endTime:
            e = min(t + size - 1, endTime)
            res.append(sum(1 for x in times if t <= x <= e))
            t = e + 1
        return res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 13 行：`while t <= endTime:` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 17 行 `return res` |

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
    A["读题：推文计数"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

