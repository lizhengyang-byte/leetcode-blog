---
title: "3484. 设计电子表格"
problem_id: "3484"
slug: "design-spreadsheet"
difficulty: "中等"
category: "哈希表"
tags: ["设计", "数组", "哈希表", "字符串", "矩阵"]
language: "Python 3"
source: "https://leetcode.cn/problems/design-spreadsheet/"
generated: "2026-12-05"
---

# 3484. 设计电子表格

> **难度**：中等　**主题**：设计 · 数组 · 哈希表 · 字符串 · 矩阵　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/design-spreadsheet/)

## 一、题意与约束

电子表格是一个网格，它有 26 列（从 `'A'` 到 `'Z'`）和指定数量的 `rows`。每个单元格可以存储一个 0 到 10⁵ 之间的整数值。

请你实现一个 `Spreadsheet` 类：

- `Spreadsheet(int rows)` 初始化一个具有 26 列（从 `'A'` 到 `'Z'`）和指定行数的电子表格。所有单元格最初的值都为 0 。

- `void setCell(String cell, int value)` 设置指定单元格的值。单元格引用以 `"AX"` 的格式提供（例如，`"A1"`，`"B10"`），其中字母表示列（从 `'A'` 到 `'Z'`），数字表示从<strong></strong><strong>1</strong> 开始的行号。

- `void resetCell(String cell)` 重置指定单元格的值为 0 。

- `int getValue(String formula)` 计算一个公式的值，格式为 `"=X+Y"`，其中 `X` 和 `Y` <strong>要么</strong> 是单元格引用，要么非负整数，返回计算的和。

<strong>注意：</strong> 如果 `getValue` 引用一个未通过 `setCell` 明确设置的单元格，则该单元格的值默认为 0 。

<strong>示例 1：</strong>

<strong>输入：</strong>

["Spreadsheet", "getValue", "setCell", "getValue", "setCell", "getValue", "resetCell", "getValue"]

[[3], ["=5+7"], ["A1", 10], ["=A1+6"], ["B2", 15], ["=A1+B2"], ["A1"], ["=A1+B2"]]

<strong>输出：</strong>

[null, 12, null, 16, null, 25, null, 15] 

<strong>解释</strong>

Spreadsheet spreadsheet = new Spreadsheet(3); // 初始化一个具有 3 行和 26 列的电子表格

spreadsheet.getValue("=5+7"); // 返回 12 (5+7)

spreadsheet.setCell("A1", 10); // 设置 A1 为 10

spreadsheet.getValue("=A1+6"); // 返回 16 (10+6)

spreadsheet.setCell("B2", 15); // 设置 B2 为 15

spreadsheet.getValue("=A1+B2"); // 返回 25 (10+15)

spreadsheet.resetCell("A1"); // 重置 A1 为 0

spreadsheet.getValue("=A1+B2"); // 返回 15 (0+15)

<strong>提示：</strong>

- `1 <= rows <= 10³`

- `0 <= value <= 10⁵`

- 公式保证采用 `"=X+Y"` 格式，其中 `X` 和 `Y` 要么是有效的单元格引用，要么是小于等于 `10⁵` 的 <strong>非负</strong> 整数。

- 每个单元格引用由一个大写字母 `'A'` 到 `'Z'` 和一个介于 `1` 和 `rows` 之间的行号组成。

- <strong>总共</strong> 最多会对 `setCell`、`resetCell` 和 `getValue` 调用 `10⁴` 次。

## 二、思考过程

先抓住题目的对象与目标：**设计电子表格**。它被标记为「设计、数组、哈希表、字符串」，难度为「中等」。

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
class Spreadsheet:
    def __init__(self, rows: int):
        self.cells = {}

    def setCell(self, cell: str, value: int) -> None:
        self.cells[cell] = value

    def resetCell(self, cell: str) -> None:
        self.cells.pop(cell, None)

    def getValue(self, formula: str) -> int:
        expr = formula[1:]
        total = 0
        for tok in expr.split('+'):
            if not tok:
                continue
            if tok[0].isalpha():
                total += self.cells.get(tok, 0)
            else:
                total += int(tok)
        return total

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 14 行：`for tok in expr.split('+'):` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 21 行 `return total` |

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
    A["读题：设计电子表格"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

