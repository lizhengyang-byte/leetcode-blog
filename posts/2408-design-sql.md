---
title: "2408. 设计 SQL"
problem_id: "2408"
slug: "design-sql"
difficulty: "中等"
category: "哈希表"
tags: ["设计", "数组", "哈希表", "字符串"]
language: "Python 3"
source: "https://leetcode.cn/problems/design-sql/"
generated: "2026-12-05"
---

# 2408. 设计 SQL

> **难度**：中等　**主题**：设计 · 数组 · 哈希表 · 字符串　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/design-sql/)

## 一、题意与约束

给定两个字符串数组 `names` 和 `columns`，大小都为 `n`。其中 `names[i]` 是第 `i` 个表的名称，`columns[i]` 是第 `i` 个表的列数。

您需要实现一个支持以下 <strong>操作</strong>的类：

- 在特定的表中 <strong>插入</strong>一行。插入的每一行都有一个 id。id 是使用自动递增方法分配的，其中第一个插入行的 id 为 1，同一个表中的后续其他行的 id 为上一个插入行的 id (即使它已被删除) 加 1。

- 从指定表中 <strong>删除</strong>一行。<strong>注意</strong>，删除一行 <strong>不会</strong> 影响下一个插入行的 id。

- 从任何表中 <strong>查询</strong>一个特定的单元格并返回其值。

- 从任何表以 csv 格式 <strong>导出</strong> 所有行。

实现 `SQL` 类:

- `SQL(String[] names, int[] columns)`

- 创建 `n` 个表。

- `bool ins(String name, String[] row)`

- 将 `row` 插入表 `name` 中并返回 `true`。

- 如果 `row.length` <strong>不</strong> 匹配列的预期数量，或者 `name` <strong>不是</strong> 一个合法的表，不进行任何插入并返回 `false`。

- `void rmv(String name, int rowId, int columnId)`

- 从表 `name` 中移除行 `rowId`。

- 如果 `name` <strong>不是</strong> 一个合法的表或者没有 id 为 `rowId` 的行，不进行删除。

- `String sel(String name, int rowId, int columnId)`

- 返回表 `name` 中位于特定的 `rowId` 和 `columnId` 的单元格的值。

- 如果 name <strong>不是</strong>一个合法的表，或者单元格 `(rowId, columnId)` <strong>不合法</strong>，返回 `"<null>"`。

- `String[] exp(String name)`

- 返回表 `name` 中出现的行。

- 如果 `name` <strong>不是</strong> 一个合法的表，返回一个空数组。每一行以字符串表示，每个单元格的值（<strong>包括</strong> 行的 id）以 `","` 分隔。

<strong>示例 1：</strong>

<strong>输入：</strong>

```
["SQL","ins","sel","ins","exp","rmv","sel","exp"]
[[["one","two","three"],[2,3,1]],["two",["first","second","third"]],["two",1,3],["two",["fourth","fifth","sixth"]],["two"],["two",1],["two",2,2],["two"]]
```

<strong>输出：</strong>

```
[null,true,"third",true,["1,first,second,third","2,fourth,fifth,sixth"],null,"fifth",["2,fourth,fifth,sixth"]]
```

<strong>解释：</strong>

```
// 创建 3 张表。
SQL sql = new SQL(["one", "two", "three"], [2, 3, 1]);

// 将 id 为 1 的行添加到表 "two"。返回 True。
sql.ins("two", ["first", "second", "third"]);

// 从表 "two" 中 id 为 1 的行 
// 其中第 3 列返回值 "third"。
sql.sel("two", 1, 3);

// 将另外一个 id 为 2 的行添加到表 "two"。返回 True。
sql.ins("two", ["fourth", "fifth", "sixth"]);

// 导出表 "two" 的行。
// 目前表中有两行 id 为 1 和 2 。
sql.exp("two");

// 删除表 "two" 当中的第一行。注意第二行的 id
// 依然为 2。
sql.rmv("two", 1);

// 从表 "two" 中 id 为 2 的行
// 其中第 2 列返回值 "fifth"。
sql.sel("two", 2, 2);

// 导出表 "two" 的行。
// 目前表中有一行 id 为 2。
sql.exp("two");
```

<strong>示例 2：</strong>

<strong>输入：</strong>

```
["SQL","ins","sel","ins","exp","rmv","sel","exp"]
[[["one","two","three"],[2,3,1]],["two",["first","second","third"]],["two",1,3],["two",["fourth","fifth","sixth"]],["two"],["two",1],["two",2,2],["two"]]
```

<strong>输出：</strong>

```
[null,true,"third",true,["1,first,second,third","2,fourth,fifth,sixth"],null,"fifth",["2,fourth,fifth,sixth"]]
```

<strong>解释：</strong>

```
// 创建 3 张表
SQL sQL = new SQL(["one", "two", "three"], [2, 3, 1]); 

// 将 id 为 1 的行添加到表 "two"。返回 True。
sQL.ins("two", ["first", "second", "third"]); 

// 从表 "two" 中 id 为 1 的行
// 其中第 3 列返回值 "third"。
sQL.sel("two", 1, 3); 

// 删除表 "two" 的第一行。
sQL.rmv("two", 1); 

// 返回 "<null>" 因为 id 为 1 的单元格
// 已经从表 "two" 中删除。
sQL.sel("two", 1, 2); 

// 返回 False 因为列的数量不正确。
sQL.ins("two", ["fourth", "fifth"]); 

// 将 id 为 2 的行添加到表 "two"。返回 True。
sQL.ins("two", ["fourth", "fifth", "sixth"]); 
```

<strong>提示:</strong>

- `n == names.length == columns.length`

- `1 <= n <= 10⁴`

- `1 <= names[i].length, row[i].length, name.length <= 10`

- `names[i]`, `row[i]`, `name` 由小写英文字母组成。

- `1 <= columns[i] <= 10`

- `1 <= row.length <= 10`

- 所有的 `names[i]` 都是 <strong>不同</strong>的。

- 最多调用 `ins` 和 `rmv` `2000` 次。

- 最多调用 `sel` `10⁴` 次。

- 最多调用 `exp` `500` 次。

<strong>进阶：</strong>如果表因多次删除而变得稀疏，您会选择哪种方法？为什么？考虑对内存使用和性能的影响。

## 二、思考过程

先抓住题目的对象与目标：**设计 SQL**。它被标记为「设计、数组、哈希表、字符串」，难度为「中等」。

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
class SQL:
    def __init__(self, names, columns):
        self.cols = {}
        self.rows = {}
        self.next = {}
        for n, c in zip(names, columns):
            self.cols[n] = c
            self.rows[n] = {}
            self.next[n] = 1

    def ins(self, name, row):
        if name not in self.cols or len(row) != self.cols[name]:
            return False
        self.rows[name][self.next[name]] = row
        self.next[name] += 1
        return True

    def rmv(self, name, rowId):
        if name in self.rows and rowId in self.rows[name]:
            del self.rows[name][rowId]

    def sel(self, name, rowId, columnId):
        if name not in self.cols:
            return "<null>"
        if rowId not in self.rows[name]:
            return "<null>"
        if not (1 <= columnId <= self.cols[name]):
            return "<null>"
        return self.rows[name][rowId][columnId - 1]

    def exp(self, name):
        if name not in self.rows:
            return []
        return [f"{rid},{','.join(self.rows[name][rid])}" for rid in sorted(self.rows[name])]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 6 行：`for n, c in zip(names, columns):` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 13 行 `return False`；第 16 行 `return True` |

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
    A["读题：设计 SQL"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

