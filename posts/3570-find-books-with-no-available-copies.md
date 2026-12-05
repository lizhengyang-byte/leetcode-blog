---
title: "3570. 查找无可用副本的书籍"
problem_id: "3570"
slug: "find-books-with-no-available-copies"
difficulty: "简单"
category: "数据库"
tags: ["数据库"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-books-with-no-available-copies/"
generated: "2026-12-05"
---

# 3570. 查找无可用副本的书籍

> **难度**：简单　**主题**：数据库　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-books-with-no-available-copies/)

## 一、题意与约束

表：`library_books`

```
+------------------+---------+
| Column Name | Type |
+------------------+---------+
| book_id | int |
| title | varchar |
| author | varchar |
| genre | varchar |
| publication_year | int |
| total_copies | int |
+------------------+---------+
book_id 是这张表的唯一主键。
每一行包含图书馆中一本书的信息，包括图书馆拥有的副本总数。
```

表：`borrowing_records`

```
+---------------+---------+
| Column Name | Type |
+---------------+---------+
| record_id | int |
| book_id | int |
| borrower_name | varchar |
| borrow_date | date |
| return_date | date |
+---------------+---------+
record_id 是这张表的唯一主键。
每一行代表一笔借阅交易并且如果这本书目前被借出并且还没有被归还，return_date 为 NULL。
```

编写一个解决方案以找到 <strong>所有</strong> <strong>当前被借出（未归还）</strong>且图书馆中 <strong>无可用副本</strong> 的书籍。

- 如果存在一条借阅记录，其 `return_date` 为 <strong>NULL</strong>，那么这本书被认为 <strong>当前是借出的</strong>。

返回结果表按当前借阅者数量 <strong>降序</strong> 排列，然后按书名 <strong>升序</strong> 排列。

结果格式如下所示。

<strong>示例：</strong>

<strong>输入：</strong>

library_books 表：

```
+---------+------------------------+------------------+----------+------------------+--------------+
| book_id | title | author | genre | publication_year | total_copies |
+---------+------------------------+------------------+----------+------------------+--------------+
| 1 | The Great Gatsby | F. Scott | Fiction | 1925 | 3 |
| 2 | To Kill a Mockingbird | Harper Lee | Fiction | 1960 | 3 |
| 3 | 1984 | George Orwell | Dystopian| 1949 | 1 |
| 4 | Pride and Prejudice | Jane Austen | Romance | 1813 | 2 |
| 5 | The Catcher in the Rye | J.D. Salinger | Fiction | 1951 | 1 |
| 6 | Brave New World | Aldous Huxley | Dystopian| 1932 | 4 |
+---------+------------------------+------------------+----------+------------------+--------------+
```

borrowing_records 表：

```
+-----------+---------+---------------+-------------+-------------+
| record_id | book_id | borrower_name | borrow_date | return_date |
+-----------+---------+---------------+-------------+-------------+
| 1 | 1 | Alice Smith | 2024-01-15 | NULL |
| 2 | 1 | Bob Johnson | 2024-01-20 | NULL |
| 3 | 2 | Carol White | 2024-01-10 | 2024-01-25 |
| 4 | 3 | David Brown | 2024-02-01 | NULL |
| 5 | 4 | Emma Wilson | 2024-01-05 | NULL |
| 6 | 5 | Frank Davis | 2024-01-18 | 2024-02-10 |
| 7 | 1 | Grace Miller | 2024-02-05 | NULL |
| 8 | 6 | Henry Taylor | 2024-01-12 | NULL |
| 9 | 2 | Ivan Clark | 2024-02-12 | NULL |
| 10 | 2 | Jane Adams | 2024-02-15 | NULL |
+-----------+---------+---------------+-------------+-------------+
```

<strong>输出：</strong>

```
+---------+------------------+---------------+-----------+------------------+-------------------+
| book_id | title | author | genre | publication_year | current_borrowers |
+---------+------------------+---------------+-----------+------------------+-------------------+
| 1 | The Great Gatsby | F. Scott | Fiction | 1925 | 3 | 
| 3 | 1984 | George Orwell | Dystopian | 1949 | 1 |
+---------+------------------+---------------+-----------+------------------+-------------------+
```

<strong>解释：</strong>

- <strong>The Great Gatsby (book_id = 1)：</strong>

- 总副本数：3

- 当前被 Alice Smith，Bob Johnson 和 Grace Miller 借阅（3 名借阅者）

- 可用副本数：3 - 3 = 0

- 因为 available_copies = 0，所以被包含

- <strong>1984 (book_id = 3):</strong>

- 总副本数：1

- 当前被 David Brown 借阅（1 名借阅者）

- 可用副本数：1 - 1 = 0

- 因为 available_copies = 0，所以被包含

- <strong>未被包含的书：</strong>

- To Kill a Mockingbird (book_id = 2)：总副本数 = 3，当前借阅者 = 2，可用副本 = 1

- Pride and Prejudice (book_id = 4)：总副本数 = 2，当前借阅者 = 1，可用副本 = 1

- The Catcher in the Rye (book_id = 5)：总副本数 = 1，当前借阅者 = 0，可用副本 = 1

- Brave New World (book_id = 6)：总副本数 = 4，当前借阅者 = 1，可用副本 = 3

- <strong>结果顺序：</strong>

- The Great Gatsby 有 3 名当前借阅者，排序第一

- 1984 有 1 名当前借阅者，排序第二

输出表以 current_borrowers 降序排序，然后以 book_title 升序排序。

## 二、思考过程

先抓住题目的对象与目标：**查找无可用副本的书籍**。它被标记为「数据库」，难度为「简单」。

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

def find_books_with_no_available_copies(library_books: pd.DataFrame, borrowing_records: pd.DataFrame) -> pd.DataFrame:
    cur = borrowing_records[borrowing_records['return_date'].isna()]
    cnt = cur.groupby('book_id').size().reset_index(name='current_borrowers')
    df = library_books.merge(cnt, on='book_id', how='left')
    df['current_borrowers'] = df['current_borrowers'].fillna(0).astype(int)
    df = df[(df['current_borrowers'] > 0) & (df['total_copies'] - df['current_borrowers'] == 0)]
    df = df.sort_values(['current_borrowers', 'title'], ascending=[False, True])
    return df[['book_id', 'title', 'author', 'genre', 'publication_year', 'current_borrowers']].reset_index(drop=True)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 没有显式循环，逻辑由常数次分支或库函数完成 |
| 分支 | 0 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 11 行 `return df[['book_id', 'title', 'author', 'genre', 'publication_y` |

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
    A["读题：查找无可用副本的书籍"] --> B["抽象：数据库"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数据库** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

