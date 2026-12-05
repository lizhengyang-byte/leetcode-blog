---
title: "3465. 查找具有有效序列号的产品"
problem_id: "3465"
slug: "find-products-with-valid-serial-numbers"
difficulty: "简单"
category: "数据库"
tags: ["数据库"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-products-with-valid-serial-numbers/"
generated: "2026-12-05"
---

# 3465. 查找具有有效序列号的产品

> **难度**：简单　**主题**：数据库　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-products-with-valid-serial-numbers/)

## 一、题意与约束

表：`products`

```
+--------------+------------+
| Column Name | Type |
+--------------+------------+
| product_id | int |
| product_name | varchar |
| description | varchar |
+--------------+------------+
(product_id) 是这张表的唯一主键。
这张表的每一行表示一个产品的唯一 ID，名字和描述。
```

编写一个解决方案来找到所有描述中 <strong>包含一个有效序列号</strong> 模式的产品。一个有效序列号符合下述规则：

- 以 <strong>SN</strong>字母开头（区分大小写）。

- 后面有恰好 `4` 位数字。

- 接着是一个短横（-）， 短横后面还有另一组 `4` <strong>位数字</strong>

- 序列号必须在描述内（可能不在描述的开头）

返回结果表以 `product_id` <strong>升序</strong> 排序。

结果格式如下所示。

<strong>示例：</strong>

<strong>输入：</strong>

products 表：

```
+------------+--------------+------------------------------------------------------+
| product_id | product_name | description |
+------------+--------------+------------------------------------------------------+
| 1 | Widget A | This is a sample product with SN1234-5678 |
| 2 | Widget B | A product with serial SN9876-1234 in the description |
| 3 | Widget C | Product SN1234-56789 is available now |
| 4 | Widget D | No serial number here |
| 5 | Widget E | Check out SN4321-8765 in this description |
+------------+--------------+------------------------------------------------------+

```

<strong>输出：</strong>

```
+------------+--------------+------------------------------------------------------+
| product_id | product_name | description |
+------------+--------------+------------------------------------------------------+
| 1 | Widget A | This is a sample product with SN1234-5678 |
| 2 | Widget B | A product with serial SN9876-1234 in the description |
| 5 | Widget E | Check out SN4321-8765 in this description |
+------------+--------------+------------------------------------------------------+

```

<strong>解释：</strong>

- <strong>产品 1：</strong>有效的序列号 SN1234-5678

- <strong>产品 2：</strong>有效的序列号 SN9876-1234

- <strong>产品 3：</strong>无效的序列号 SN1234-56789（短横后包含 5 位数字）

- <strong>产品 4：</strong>描述中没有序列号

- <strong>产品 5：</strong>有效的序列号 SN4321-8765

结果表以 product_id 升序排序。

## 二、思考过程

先抓住题目的对象与目标：**查找具有有效序列号的产品**。它被标记为「数据库」，难度为「简单」。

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

def find_valid_serial_products(products: pd.DataFrame) -> pd.DataFrame:
    m = products['description'].astype(str).str.contains(r'(?<![A-Za-z0-9])SN\d{4}-\d{4}(?![A-Za-z0-9])', regex=True)
    return products[m].sort_values('product_id').reset_index(drop=True)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 没有显式循环，逻辑由常数次分支或库函数完成 |
| 分支 | 0 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 5 行 `return products[m].sort_values('product_id').reset_index(drop=Tr` |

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
    A["读题：查找具有有效序列号的产品"] --> B["抽象：数据库"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数据库** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

