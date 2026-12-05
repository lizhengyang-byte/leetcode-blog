---
title: "1912. 设计电影租借系统"
problem_id: "1912"
slug: "design-movie-rental-system"
difficulty: "困难"
category: "哈希表"
tags: ["设计", "数组", "哈希表", "有序集合", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/design-movie-rental-system/"
generated: "2026-12-05"
---

# 1912. 设计电影租借系统

> **难度**：困难　**主题**：设计 · 数组 · 哈希表 · 有序集合 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/design-movie-rental-system/)

## 一、题意与约束

你有一个电影租借公司和 `n` 个电影商店。你想要实现一个电影租借系统，它支持查询、预订和返还电影的操作。同时系统还能生成一份当前被借出电影的报告。

所有电影用二维整数数组 `entries` 表示，其中 `entries[i] = [shop<sub>i</sub>, movie<sub>i</sub>, price<sub>i</sub>]` 表示商店 `shop<sub>i</sub>` 有一份电影 `movie<sub>i</sub>` 的拷贝，租借价格为 `price<sub>i</sub>` 。每个商店有 <strong>至多一份</strong> 编号为 `movie<sub>i</sub>` 的电影拷贝。

系统需要支持以下操作：

- <strong>Search：</strong>找到拥有指定电影且 <strong>未借出</strong> 的商店中 <strong>最便宜的 5 个</strong> 。商店需要按照 <strong>价格</strong> 升序排序，如果价格相同，则 `shop<sub>i</sub>` <strong>较小</strong> 的商店排在前面。如果查询结果少于 5 个商店，则将它们全部返回。如果查询结果没有任何商店，则返回空列表。

- <strong>Rent：</strong>从指定商店借出指定电影，题目保证指定电影在指定商店 <strong>未借出</strong> 。

- <strong>Drop：</strong>在指定商店返还 <strong>之前已借出</strong> 的指定电影。

- <strong>Report：</strong>返回 <strong>最便宜的 5 部已借出电影</strong> （可能有重复的电影 ID），将结果用二维列表 `res` 返回，其中 `res[j] = [shop<sub>j</sub>, movie<sub>j</sub>]` 表示第 `j` 便宜的已借出电影是从商店 `shop<sub>j</sub>` 借出的电影 `movie<sub>j</sub>` 。`res` 中的电影需要按 <strong>价格</strong> 升序排序；如果价格相同，则<strong></strong>`shop<sub>j</sub>` <strong>较小</strong> 的排在前面；如果仍然相同，则 `movie<sub>j</sub>` <strong>较小</strong>的排在前面。如果当前借出的电影小于 5 部，则将它们全部返回。如果当前没有借出电影，则返回一个空的列表。

请你实现 `MovieRentingSystem` 类：

- `MovieRentingSystem(int n, int[][] entries)` 将 `MovieRentingSystem` 对象用 `n` 个商店和 `entries` 表示的电影列表初始化。

- `List<Integer> search(int movie)` 如上所述，返回 <strong>未借出</strong> 指定 `movie` 的商店列表。

- `void rent(int shop, int movie)` 从指定商店 `shop` 借出指定电影 `movie` 。

- `void drop(int shop, int movie)` 在指定商店 `shop` 返还之前借出的电影 `movie` 。

- `List<List<Integer>> report()` 如上所述，返回最便宜的 <strong>已借出</strong> 电影列表。

<strong>注意：</strong>测试数据保证 `rent` 操作中指定商店拥有 <strong>未借出</strong>的指定电影，且 `drop` 操作指定的商店 <strong>之前已借出</strong> 指定电影。

<strong>示例 1：</strong>

```
输入：
["MovieRentingSystem", "search", "rent", "rent", "report", "drop", "search"]
[[3, [[0, 1, 5], [0, 2, 6], [0, 3, 7], [1, 1, 4], [1, 2, 7], [2, 1, 5]]], [1], [0, 1], [1, 2], [], [1, 2], [2]]
输出：
[null, [1, 0, 2], null, null, [[0, 1], [1, 2]], null, [0, 1]]

解释：
MovieRentingSystem movieRentingSystem = new MovieRentingSystem(3, [[0, 1, 5], [0, 2, 6], [0, 3, 7], [1, 1, 4], [1, 2, 7], [2, 1, 5]]);
movieRentingSystem.search(1); // 返回 [1, 0, 2] ，商店 1，0 和 2 有未借出的 ID 为 1 的电影。商店 1 最便宜，商店 0 和 2 价格相同，所以按商店编号排序。
movieRentingSystem.rent(0, 1); // 从商店 0 借出电影 1 。现在商店 0 未借出电影编号为 [2,3] 。
movieRentingSystem.rent(1, 2); // 从商店 1 借出电影 2 。现在商店 1 未借出的电影编号为 [1] 。
movieRentingSystem.report(); // 返回 [[0, 1], [1, 2]] 。商店 0 借出的电影 1 最便宜，然后是商店 1 借出的电影 2 。
movieRentingSystem.drop(1, 2); // 在商店 1 返还电影 2 。现在商店 1 未借出的电影编号为 [1,2] 。
movieRentingSystem.search(2); // 返回 [0, 1] 。商店 0 和 1 有未借出的 ID 为 2 的电影。商店 0 最便宜，然后是商店 1 。
```

<strong>提示：</strong>

- `1 <= n <= 3 * 10⁵`

- `1 <= entries.length <= 10⁵`

- `0 <= shop<sub>i</sub>< n`

- `1 <= movie<sub>i</sub>, price<sub>i</sub><= 10⁴`

- 每个商店 <strong>至多</strong> 有一份电影 `movie<sub>i</sub>` 的拷贝。

- `search`，`rent`，`drop` 和 `report` 的调用 <strong>总共</strong> 不超过 `10⁵` 次。

## 二、思考过程

先抓住题目的对象与目标：**设计电影租借系统**。它被标记为「设计、数组、哈希表、有序集合」，难度为「困难」。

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
class MovieRentingSystem:
    def __init__(self, n, entries):
        self.base={}; self.price={}; self.un={}; self.rt=[]
        for s,m,p in entries:
            self.base[(s,m)]=p; self.price[(s,m)]=p
            self.un.setdefault(m,[]).append((p,s))
        for m in self.un: heapq.heapify(self.un[m])
    def search(self, movie):
        h=self.un.get(movie,[]); tmp=[]; out=[]; seen=set()
        while h and len(out)<5:
            p,s=heapq.heappop(h); tmp.append((p,s))
            if self.price.get((s,movie))==p and s not in seen:
                seen.add(s); out.append(s)
        for x in tmp: heapq.heappush(h,x)
        return out
    def rent(self, shop, movie):
        self.price[(shop,movie)]=-1
        heapq.heappush(self.rt,(self.base[(shop,movie)],shop,movie))
    def drop(self, shop, movie):
        self.price[(shop,movie)]=self.base[(shop,movie)]
        heapq.heappush(self.un[movie],(self.base[(shop,movie)],shop))
    def report(self):
        out=[]; tmp=[]; seen=set()
        while self.rt and len(out)<5:
            p,s,m=heapq.heappop(self.rt); tmp.append((p,s,m))
            if self.price.get((s,m))==-1 and (s,m) not in seen:
                seen.add((s,m)); out.append([s,m])
        for x in tmp: heapq.heappush(self.rt,x)
        return out
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 5 行：`for s,m,p in entries:` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引；堆维护候选顺序 |
| 返回 | 第 16 行 `return out`；第 30 行 `return out` |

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
    A["读题：设计电影租借系统"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

