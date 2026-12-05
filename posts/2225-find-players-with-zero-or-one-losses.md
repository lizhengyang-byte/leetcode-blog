---
title: "2225. 找出输掉零场或一场比赛的玩家"
problem_id: "2225"
slug: "find-players-with-zero-or-one-losses"
difficulty: "中等"
category: "哈希表"
tags: ["数组", "哈希表", "计数", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-players-with-zero-or-one-losses/"
generated: "2026-12-05"
---

# 2225. 找出输掉零场或一场比赛的玩家

> **难度**：中等　**主题**：数组 · 哈希表 · 计数 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-players-with-zero-or-one-losses/)

## 一、题意与约束

给你一个整数数组 `matches` 其中 `matches[i] = [winner<sub>i</sub>, loser<sub>i</sub>]` 表示在一场比赛中 `winner<sub>i</sub>` 击败了 `loser<sub>i</sub>` 。

返回一个长度为 2 的列表<em></em>`answer` ：

- `answer[0]` 是所有 <strong>没有</strong> 输掉任何比赛的玩家列表。

- `answer[1]` 是所有恰好输掉 <strong>一场</strong> 比赛的玩家列表。

两个列表中的值都应该按 <strong>递增</strong> 顺序返回。

<strong>注意：</strong>

- 只考虑那些参与 <strong>至少一场</strong> 比赛的玩家。

- 生成的测试用例保证 <strong>不存在</strong> 两场比赛结果 <strong>相同</strong> 。

<strong>示例 1：</strong>

```
输入：matches = [[1,3],[2,3],[3,6],[5,6],[5,7],[4,5],[4,8],[4,9],[10,4],[10,9]]
输出：[[1,2,10],[4,5,7,8]]
解释：
玩家 1、2 和 10 都没有输掉任何比赛。
玩家 4、5、7 和 8 每个都输掉一场比赛。
玩家 3、6 和 9 每个都输掉两场比赛。
因此，answer[0] = [1,2,10] 和 answer[1] = [4,5,7,8] 。
```

<strong>示例 2：</strong>

```
输入：matches = [[2,3],[1,3],[5,4],[6,4]]
输出：[[1,2,5,6],[]]
解释：
玩家 1、2、5 和 6 都没有输掉任何比赛。
玩家 3 和 4 每个都输掉两场比赛。
因此，answer[0] = [1,2,5,6] 和 answer[1] = [] 。
```

<strong>提示：</strong>

- `1 <= matches.length <= 10⁵`

- `matches[i].length == 2`

- `1 <= winner<sub>i</sub>, loser<sub>i</sub><= 10⁵`

- `winner<sub>i</sub>!= loser<sub>i</sub>`

- 所有 `matches[i]` <strong>互不相同</strong>

## 二、思考过程

先抓住题目的对象与目标：**找出输掉零场或一场比赛的玩家**。它被标记为「数组、哈希表、计数、排序」，难度为「中等」。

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
class Solution:
    def findWinners(self, matches):
        from collections import Counter
        lose=Counter(m[1] for m in matches); players=set()
        for w,l in matches: players.add(w); players.add(l)
        a=sorted(p for p in players if lose[p]==0)
        b=sorted(p for p in players if lose[p]==1)
        return [a,b]
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 4 行：`lose=Counter(m[1] for m in matches); players=set()` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 8 行 `return [a,b]` |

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
    A["读题：找出输掉零场或一场比赛的玩家"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

