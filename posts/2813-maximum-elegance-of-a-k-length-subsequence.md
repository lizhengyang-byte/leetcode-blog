---
title: "2813. 子序列最大优雅度"
problem_id: "2813"
slug: "maximum-elegance-of-a-k-length-subsequence"
difficulty: "困难"
category: "哈希表"
tags: ["栈", "贪心", "数组", "哈希表", "排序", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-elegance-of-a-k-length-subsequence/"
generated: "2026-12-05"
---

# 2813. 子序列最大优雅度

> **难度**：困难　**主题**：栈 · 贪心 · 数组 · 哈希表 · 排序 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-elegance-of-a-k-length-subsequence/)

## 一、题意与约束

给你一个长度为 `n` 的二维整数数组 `items` 和一个整数 `k` 。

`items[i] = [profit<sub>i</sub>, category<sub>i</sub>]`，其中 `profit<sub>i</sub>` 和 `category<sub>i</sub>` 分别表示第 `i` 个项目的利润和类别。

现定义 `items` 的 <strong>子序列</strong> 的 <strong>优雅度</strong> 可以用 `total_profit + distinct_categories²` 计算，其中 `total_profit` 是子序列中所有项目的利润总和，`distinct_categories` 是所选子序列所含的所有类别中不同类别的数量。

你的任务是从 `items` 所有长度为 `k` 的子序列中，找出 <strong>最大优雅度</strong> 。

用整数形式表示并返回 `items` 中所有长度恰好为 `k` 的子序列的最大优雅度。

<strong>注意：</strong>数组的子序列是经由原数组删除一些元素（可能不删除）而产生的新数组，且删除不改变其余元素相对顺序。

<strong>示例 1：</strong>

```
输入：items = [[3,2],[5,1],[10,1]], k = 2
输出：17
解释：
在这个例子中，我们需要选出长度为 2 的子序列。
其中一种方案是 items[0] = [3,2] 和 items[2] = [10,1] 。
子序列的总利润为 3 + 10 = 13 ，子序列包含 2 种不同类别 [2,1] 。
因此，优雅度为 13 + 22 = 17 ，可以证明 17 是可以获得的最大优雅度。 
```

<strong>示例 2：</strong>

```
输入：items = [[3,1],[3,1],[2,2],[5,3]], k = 3
输出：19
解释：
在这个例子中，我们需要选出长度为 3 的子序列。 
其中一种方案是 items[0] = [3,1] ，items[2] = [2,2] 和 items[3] = [5,3] 。
子序列的总利润为 3 + 2 + 5 = 10 ，子序列包含 3 种不同类别 [1, 2, 3] 。 
因此，优雅度为 10 + 32 = 19 ，可以证明 19 是可以获得的最大优雅度。
```

<strong>示例 3：</strong>

```
输入：items = [[1,1],[2,1],[3,1]], k = 3
输出：7
解释：
在这个例子中，我们需要选出长度为 3 的子序列。
我们需要选中所有项目。
子序列的总利润为 1 + 2 + 3 = 6，子序列包含 1 种不同类别 [1] 。
因此，最大优雅度为 6 + 12 = 7 。
```

<strong>提示：</strong>

- `1 <= items.length == n <= 10⁵`

- `items[i].length == 2`

- `items[i][0] == profit<sub>i</sub>`

- `items[i][1] == category<sub>i</sub>`

- `1 <= profit<sub>i</sub><= 10⁹`

- `1 <= category<sub>i</sub><= n`

- `1 <= k <= n`

## 二、思考过程

先抓住题目的对象与目标：**子序列最大优雅度**。它被标记为「栈、贪心、数组、哈希表」，难度为「困难」。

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
    def findMaximumElegance(self, items: List[List[int]], k: int) -> int:
        items = sorted(items, key=lambda x: -x[0])
        chosen = items[:k]
        rest = items[k:]
        seen = {}
        dup = []
        total = 0
        for p, c in chosen:
            total += p
            seen[c] = seen.get(c, 0) + 1
            if seen[c] >= 2:
                heapq.heappush(dup, p)
        ans = total + len(seen) ** 2
        d = len(seen)
        for p, c in rest:
            if c in seen:
                continue
            if not dup:
                break
            total += p - heapq.heappop(dup)
            seen[c] = 1
            d += 1
            cand = total + d * d
            if cand > ans:
                ans = cand
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 10 行：`for p, c in chosen:` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引；堆维护候选顺序 |
| 返回 | 第 28 行 `return ans` |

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
    A["读题：子序列最大优雅度"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

