---
title: "3475. DNA 模式识别"
problem_id: "3475"
slug: "dna-pattern-recognition"
difficulty: "中等"
category: "数据库"
tags: ["数据库"]
language: "Python 3"
source: "https://leetcode.cn/problems/dna-pattern-recognition/"
generated: "2026-12-05"
---

# 3475. DNA 模式识别

> **难度**：中等　**主题**：数据库　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/dna-pattern-recognition/)

## 一、题意与约束

表：`Samples`

```
+----------------+---------+
| Column Name | Type | 
+----------------+---------+
| sample_id | int |
| dna_sequence | varchar |
| species | varchar |
+----------------+---------+
sample_id 是这张表的唯一主键。
每一行包含一个 DNA 序列以一个字符（A，T，G，C）组成的字符串表示以及它所采集自的物种。
```

生物学家正在研究 DNA 序列中的基本模式。编写一个解决方案以识别具有以下模式的 `sample_id`：

- 以 <strong>ATG</strong> <strong>开头</strong> 的序列（一个常见的 <strong>起始密码子</strong>）

- 以 <strong>TAA</strong>，<strong>TAG</strong> 或 <strong>TGA</strong> <strong>结尾</strong> 的序列（终止密码子）

- 包含基序 <strong>ATAT</strong> 的序列（一个简单重复模式）

- 有 <strong>至少</strong> `3` <strong>个连续</strong> <strong>G</strong> 的序列（如 <strong>GGG</strong> 或 <strong>GGGG</strong>）

返回结果表以 sample_id <strong>升序</strong> 排序<em>。</em>

结果格式如下所示。

<strong>示例：</strong>

<strong>输入：</strong>

Samples 表：

```
+-----------+------------------+-----------+
| sample_id | dna_sequence | species |
+-----------+------------------+-----------+
| 1 | ATGCTAGCTAGCTAA | Human |
| 2 | GGGTCAATCATC | Human |
| 3 | ATATATCGTAGCTA | Human |
| 4 | ATGGGGTCATCATAA | Mouse |
| 5 | TCAGTCAGTCAG | Mouse |
| 6 | ATATCGCGCTAG | Zebrafish |
| 7 | CGTATGCGTCGTA | Zebrafish |
+-----------+------------------+-----------+
```

<strong>输出：</strong>

```
+-----------+------------------+-------------+-------------+------------+------------+------------+
| sample_id | dna_sequence | species | has_start | has_stop | has_atat | has_ggg |
+-----------+------------------+-------------+-------------+------------+------------+------------+
| 1 | ATGCTAGCTAGCTAA | Human | 1 | 1 | 0 | 0 |
| 2 | GGGTCAATCATC | Human | 0 | 0 | 0 | 1 |
| 3 | ATATATCGTAGCTA | Human | 0 | 0 | 1 | 0 |
| 4 | ATGGGGTCATCATAA | Mouse | 1 | 1 | 0 | 1 |
| 5 | TCAGTCAGTCAG | Mouse | 0 | 0 | 0 | 0 |
| 6 | ATATCGCGCTAG | Zebrafish | 0 | 1 | 1 | 0 |
| 7 | CGTATGCGTCGTA | Zebrafish | 0 | 0 | 0 | 0 |
+-----------+------------------+-------------+-------------+------------+------------+------------+
```

<strong>解释：</strong>

- 样本 1（ATGCTAGCTAGCTAA）：

- 以 ATG 开头（has_start = 1）

- 以 TAA 结尾（has_stop = 1）

- 不包含 ATAT（has_atat = 0）

- 不包含至少 3 个连续 ‘G’（has_ggg = 0）

- 样本 2（GGGTCAATCATC）：

- 不以 ATG 开头（has_start = 0）

- 不以 TAA，TAG 或 TGA 结尾（has_stop = 0）

- 不包含 ATAT（has_atat = 0）

- 包含 GGG（has_ggg = 1）

- 样本 3（ATATATCGTAGCTA）：

- 不以 ATG 开头（has_start = 0）

- 不以 TAA，TAG 或 TGA 结尾（has_stop = 0）

- 包含 ATAT（has_atat = 1）

- 不包含至少 3 个连续 ‘G’（has_ggg = 0）

- 样本 4（ATGGGGTCATCATAA）：

- 以 ATG 开头（has_start = 1）

- 以 TAA 结尾（has_stop = 1）

- 不包含 ATAT（has_atat = 0）

- 包含 GGGG（has_ggg = 1）

- 样本 5（TCAGTCAGTCAG）：

- 不匹配任何模式（所有字段 = 0）

- 样本 6（ATATCGCGCTAG）：

- 不以 ATG 开头（has_start = 0）

- 以 TAG 结尾（has_stop = 1）

- 包含 ATAT（has_atat = 1）

- 不包含至少 3 个连续 ‘G’（has_ggg = 0）

- 样本 7（CGTATGCGTCGTA）：

- 不以 ATG 开头（has_start = 0）

- 不以 TAA，TAG 或 TGA 结尾（has_stop = 0）

- 不包含 ATAT（has_atat = 0）

- 不包含至少 3 个连续 ‘G’（has_ggg = 0）

<strong>注意：</strong>

- 结果以 sample_id 升序排序

- 对于每个模式，1 表示该模式存在，0 表示不存在

## 二、思考过程

先抓住题目的对象与目标：**DNA 模式识别**。它被标记为「数据库」，难度为「中等」。

第一层思考：先把业务条件翻译成关系代数：选择（WHERE）、连接（JOIN）、分组（GROUP BY）、聚合（SUM/COUNT）。再用窗口函数处理组内顺序。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **数据库**。形式化建模如下：

把查询写成关系代数：选择 $\sigma$、投影 $\pi$、连接 $\bowtie$、分组聚合 $\gamma$。窗口函数在分区 $P$ 内按序 $O$ 编号：
$$rank_i=1+\#\lbrace j\in P: o_j\prec o_i\rbrace.$$
它避免自连接，把组内排名降到一次排序。

![数据库结构示意图](../assets/diagrams/database.svg)

*图：分组与窗口：同键行归约，窗口函数保留行。*

## 四、算法设计

1. 筛选行
2. 连接/分组
3. 窗口排名或聚合
4. 排序输出

## 五、代码实现

```python3

import pandas as pd

def analyze_dna_patterns(samples: pd.DataFrame) -> pd.DataFrame:
    df = samples.copy()
    s = df['dna_sequence'].fillna('')
    df['has_start'] = s.str.startswith('ATG').astype(int)
    df['has_stop'] = s.str.endswith(('TAA', 'TAG', 'TGA')).astype(int)
    df['has_atat'] = s.str.contains('ATAT', regex=False).astype(int)
    df['has_ggg'] = s.str.contains('GGG', regex=False).astype(int)
    out = df.sort_values('sample_id')
    return out[['sample_id', 'dna_sequence', 'species', 'has_start', 'has_stop', 'has_atat', 'has_ggg']].reset_index(drop=True)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 没有显式循环，逻辑由常数次分支或库函数完成 |
| 分支 | 0 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 12 行 `return out[['sample_id', 'dna_sequence', 'species', 'has_start',` |

代码的骨架是“维护 数据库 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

GROUP BY 将同键行放入同一组，聚合函数对组内全部行归约；窗口函数不折叠行，只追加组内排名。

## 八、复杂度分析

- **时间**：取决于表规模、索引与连接方式；目标为一次扫描/一次分组
- **空间**：结果集大小

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- NULL 与空串
- 分组键的重复
- 并列名次的处理

## 十、算法地图

```mermaid
flowchart LR
    A["读题：DNA 模式识别"] --> B["抽象：数据库"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数据库** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

