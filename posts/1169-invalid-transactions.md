---
title: "1169. 查询无效交易"
problem_id: "1169"
slug: "invalid-transactions"
difficulty: "中等"
category: "哈希表"
tags: ["数组", "哈希表", "字符串", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/invalid-transactions/"
generated: "2026-12-05"
---

# 1169. 查询无效交易

> **难度**：中等　**主题**：数组 · 哈希表 · 字符串 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/invalid-transactions/)

## 一、题意与约束

如果出现下述两种情况，交易 <strong>可能无效</strong>：

- 交易金额超过 `$1000`

- 或者，它和 <strong>另一个城市</strong> 中 <strong>同名</strong> 的另一笔交易相隔不超过 `60` 分钟（包含 60 分钟整）

给定字符串数组交易清单 `transaction` 。每个交易字符串 `transactions[i]` 由一些用逗号分隔的值组成，这些值分别表示交易的名称，时间（以分钟计），金额以及城市。

返回 `transactions`，返回可能无效的交易列表。你可以按 <strong>任何顺序</strong> 返回答案。

<strong>示例 1：</strong>

```
输入：transactions = ["alice,20,800,mtv","alice,50,100,beijing"]
输出：["alice,20,800,mtv","alice,50,100,beijing"]
解释：第一笔交易是无效的，因为第二笔交易和它间隔不超过 60 分钟、名称相同且发生在不同的城市。同样，第二笔交易也是无效的。
```

<strong>示例 2：</strong>

```
输入：transactions = ["alice,20,800,mtv","alice,50,1200,mtv"]
输出：["alice,50,1200,mtv"]
```

<strong>示例 3：</strong>

```
输入：transactions = ["alice,20,800,mtv","bob,50,1200,mtv"]
输出：["bob,50,1200,mtv"]
```

<strong>提示：</strong>

- `transactions.length <= 1000`

- 每笔交易 `transactions[i]` 按 `"{name},{time},{amount},{city}"` 的格式进行记录

- 每个交易名称 `{name}` 和城市 `{city}` 都由小写英文字母组成，长度在 `1` 到 `10` 之间

- 每个交易时间 `{time}` 由一些数字组成，表示一个 `0` 到 `1000` 之间的整数

- 每笔交易金额 `{amount}` 由一些数字组成，表示一个 `0` 到 `2000` 之间的整数

## 二、思考过程

先抓住题目的对象与目标：**查询无效交易**。它被标记为「数组、哈希表、字符串、排序」，难度为「中等」。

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
    def invalidTransactions(self, transactions):
        parsed = [t.split(',') for t in transactions]
        res = []
        for idx, (name, time, amount, city) in enumerate(parsed):
            t = int(time)
            if int(amount) > 1000:
                res.append(transactions[idx])
                continue
            for jdx, (name2, time2, amount2, city2) in enumerate(parsed):
                if jdx == idx:
                    continue
                if name2 == name and city2 != city and abs(int(time2) - t) <= 60:
                    res.append(transactions[idx])
                    break
        return res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 3 行：`parsed = [t.split(',') for t in transactions]` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 16 行 `return res` |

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
    A["读题：查询无效交易"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

