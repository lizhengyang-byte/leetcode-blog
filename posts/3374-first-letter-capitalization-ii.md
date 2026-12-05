---
title: "3374. 首字母大写 II"
problem_id: "3374"
slug: "first-letter-capitalization-ii"
difficulty: "困难"
category: "数据库"
tags: ["数据库"]
language: "Python 3"
source: "https://leetcode.cn/problems/first-letter-capitalization-ii/"
generated: "2026-12-05"
---

# 3374. 首字母大写 II

> **难度**：困难　**主题**：数据库　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/first-letter-capitalization-ii/)

## 一、题意与约束

表：`user_content`

```
+--------------+---------+
| Column Name | Type |
+--------------+---------+
| content_id | int |
| content_text | varchar |
+--------------+---------+
content_id 是该表的唯一键。
每一行包含一个唯一的 ID 以及对应的文本内容。
```

<strong>单词</strong>是指不包含空格的极大非空字符序列。

编写一个解决方案，按照以下规则对 `content_text` 列中的文本进行转换，并对每个单词应用这些规则：

- 如果单词以一个<strong>不是</strong>英文字母的字符开头，则保持整个单词<strong>不变</strong>。

- 否则，如果单词由两个或更多非空的英文字母部分通过连字符 `-` 连接而成，则将<strong>每个部分的首字母</strong>转换为大写，并将<strong>每个部分的其余字母</strong>转换为小写。例如，`top-rated` 转换为 `Top-Rated`，`FR-ONT-end` 转换为 `Fr-Ont-End`。

- 否则，将单词的<strong>首字母</strong>转换为大写，并将其余所有<strong>英文字母</strong>转换为小写。所有特殊字符保持不变。

所有其他<strong>格式</strong>和<strong>空格</strong>必须保持<strong>不变</strong>。

返回<em>结果表，其中同时包含原始的`content_text`以及按照上述规则转换后的文本</em>。

结果格式如下例所示。

<strong>示例：</strong>

<strong>输入：</strong>

user_content 表：

```
+------------+---------------------------------+
| content_id | content_text |
+------------+---------------------------------+
| 1 | hello world of SQL |
| 2 | the QUICK-brown fox |
| 3 | modern-day DATA science |
| 4 | web-based FRONT-end development |
+------------+---------------------------------+
```

<strong>输出：</strong>

```
+------------+---------------------------------+---------------------------------+
| content_id | original_text | converted_text |
+------------+---------------------------------+---------------------------------+
| 1 | hello world of SQL | Hello World Of Sql |
| 2 | the QUICK-brown fox | The Quick-Brown Fox |
| 3 | modern-day DATA science | Modern-Day Data Science |
| 4 | web-based FRONT-end development | Web-Based Front-End Development |
+------------+---------------------------------+---------------------------------+
```

<strong>解释：</strong>

- 对于 content_id = 1：

- 将每个单词的首字母大写，得到 "Hello World Of Sql"。

- 对于 content_id = 2：

- 带连字符的单词 "QUICK-brown" 转换为 "Quick-Brown"。

- 其他单词按照普通的大小写转换规则处理。

- 对于 content_id = 3：

- 带连字符的单词 "modern-day" 转换为 "Modern-Day"。

- "DATA" 转换为 "Data"。

- 对于 content_id = 4：

- "web-based" 转换为 "Web-Based"。

- "FRONT-end" 转换为 "Front-End"。

<strong>提示：</strong>

- `content_text` 仅包含英文字母、空格以及字符 `\`、`@`、`-`、`/`、`^` 和 `,`。

## 二、思考过程

先抓住题目的对象与目标：**首字母大写 II**。它被标记为「数据库」，难度为「困难」。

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
import pandas as pd, re

def capitalize_content(user_content: pd.DataFrame) -> pd.DataFrame:
    def tr(w):
        if not w or not ('A'<=w[0]<='Z' or 'a'<=w[0]<='z'): return w
        parts=w.split('-')
        if len(parts)>1 and all(p and all(('A'<=c<='Z' or 'a'<=c<='z') for c in p) for p in parts):
            return '-'.join(p[0].upper()+p[1:].lower() for p in parts)
        return w[0].upper() + ''.join(c.lower() if 'A'<=c<='Z' else c for c in w[1:])
    r=user_content.copy()
    r['converted_text']=r['content_text'].apply(lambda s:' '.join(tr(w) for w in s.split(' ')))
    r=r.rename(columns={'content_text':'original_text'})
    return r[['content_id','original_text','converted_text']]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 7 行：`if len(parts)>1 and all(p and all(('A'<=c<='Z' or 'a'<=c<='z') for c in p) for p in parts)` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 5 行 `if not w or not ('A'<=w[0]<='Z' or 'a'<=w[0]<='z'): return w`；第 8 行 `return '-'.join(p[0].upper()+p[1:].lower() for p in parts)` |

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
    A["读题：首字母大写 II"] --> B["抽象：数据库"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数据库** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。


## 十二、深读：从会写到写对

这道题适合作为 **数据库** 的迁移训练。深读要把 SQL 写成关系代数并检查执行顺序：FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY。窗口函数不折叠行，适合组内排名；GROUP BY 会折叠行，适合聚合。索引只改变访问路径，不改变语义。

把当前解法拆成三层：

1. **表示层**：输入被压缩成什么状态？状态必须足够小，且能区分不同答案。
2. **转移层**：每一步只改变常数个状态；若一次改变太多，说明状态定义还不够抽象。
3. **证明层**：用「初始成立 → 转移保持 → 终止给出答案」三段式检查，而不是只靠样例。

进一步追问：如果数据规模扩大十倍，当前最昂贵的操作是什么？能否用预处理、单调性、空间换时间或在线维护把它压掉？把答案写进代码注释，下一篇同类题就能直接复用这套骨架。
