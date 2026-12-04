---
title: "3793. 查找高 tokens 使用量的用户"
problem_id: "3793"
slug: "find-users-with-high-token-usage"
difficulty: "简单"
category: "综合算法"
tags: []
language: "Python 3"
source: "https://leetcode.cn/problems/find-users-with-high-token-usage/"
generated: "2026-12-04"
---

# 3793. 查找高 tokens 使用量的用户

> **难度**：简单　**主题**：算法　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-users-with-high-token-usage/)

## 一、题意与约束

表：`prompts`

```
+-------------+---------+
| Column Name | Type |
+-------------+---------+
| user_id | int |
| prompt | varchar |
| tokens | int |
+-------------+---------+
(user_id, prompt) 是这张表的主键（值互不相同）。
每一行表示一个用户提交给 AI 系统的提示词以及所消耗的 token 数量。
```

根据下列要求编写一个解决方案来分析 <strong>AI 提示词的使用模式</strong>：

- 对每一个用户，计算他们提交的 <strong>提示词的总数</strong>。

- 对每个用户，计算 <strong>每个提示词所使用的平均 token 数</strong>（舍入到 `2` 位小数）。

- 仅包含 <strong>至少提交了`3`个提示词</strong> 的用户。

- 仅包含那些 <strong>至少提交过一个提示词</strong> 且该提示词的 `tokens` 数量 <strong>超过</strong> 自己平均 token 使用量的用户。

返回结果表按 <strong>平均 token 数 降序</strong> 排序，然后按<em></em>`user_id` <strong>升序</strong> 排序。

结果格式如下所示。

<strong>示例：</strong>

<strong>输入：</strong>

prompts 表：

```
+---------+--------------------------+--------+
| user_id | prompt | tokens |
+---------+--------------------------+--------+
| 1 | Write a blog outline | 120 |
| 1 | Generate SQL query | 80 |
| 1 | Summarize an article | 200 |
| 2 | Create resume bullet | 60 |
| 2 | Improve LinkedIn bio | 70 |
| 3 | Explain neural networks | 300 |
| 3 | Generate interview Q&A | 250 |
| 3 | Write cover letter | 180 |
| 3 | Optimize Python code | 220 |
+---------+--------------------------+--------+
```

<strong>输出：</strong>

```
+---------+---------------+------------+
| user_id | prompt_count | avg_tokens |
+---------+---------------+------------+
| 3 | 4 | 237.5 |
| 1 | 3 | 133.33 |
+---------+---------------+------------+
```

<strong>解释：</strong>

- <strong>用户 1：</strong>

- 总提示词数 = 3

- 平均 token 数 = (120 + 80 + 200) / 3 = 133.33

- 有一个提示词为 200 个 token，这超过了平均值

- 包含在结果中

- <strong>用户 2</strong>:

- 总提示词数 = 2（少于所需的最小值）

- 从结果中排除

- <strong>用户 3</strong>:

- 总提示词数 = 4

- 平均 token 数 = (300 + 250 + 180 + 220) / 4 = 237.5

- 有包含 300 和 250 个 token 的提示词，都大于平均数

- 包含在结果中

结果表按 avg_tokens 降序排序，然后按 user_id 升序排序。

## 二、思考过程

先抓住题目的对象与目标：**查找高 tokens 使用量的用户**。它被标记为「基础算法」，难度为「简单」。

第一层思考：先把输入、输出与约束形式化，再寻找可复用的子结构；用不变量约束每一步，最后检查边界与复杂度。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **综合算法**。形式化建模如下：

将问题抽象为状态空间 $(X,\to)$，解是一条从初始状态到目标状态的路径。若状态数为 $N$、平均分支为 $b$，朴素搜索代价约为 $O(b^d)$；利用记忆化或单调性可把已计算状态折叠为 $O(N)$。

![综合算法结构示意图](../assets/diagrams/general.svg)

*图：四步框架：形式化、建模、求解、验证。*

## 四、算法设计

1. 形式化输入输出
2. 选择状态表示
3. 迭代或递归求解
4. 验证边界

## 五、代码实现

```python3

import pandas as pd

def find_users_with_high_tokens(prompts: pd.DataFrame) -> pd.DataFrame:
    g = prompts.groupby('user_id')['tokens']
    df = g.agg(prompt_count='count', avg_tokens='mean').reset_index()
    mx = g.max().reset_index(name='mx')
    df = df.merge(mx, on='user_id')
    df = df[(df['prompt_count'] >= 3) & (df['mx'] > df['avg_tokens'])].copy()
    df['avg_tokens'] = df['avg_tokens'].round(2)
    df = df.sort_values(['avg_tokens', 'user_id'], ascending=[False, True])
    return df[['user_id', 'prompt_count', 'avg_tokens']].reset_index(drop=True)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 没有显式循环，逻辑由常数次分支或库函数完成 |
| 分支 | 0 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 12 行 `return df[['user_id', 'prompt_count', 'avg_tokens']].reset_index` |

代码的骨架是“维护 综合算法 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

对状态数或递归深度归纳：初始状态正确；每次转移只依赖已证明正确的状态，终止时得到目标解。

## 八、复杂度分析

- **时间**：O(1) / O(n)，依输入规模而定
- **空间**：O(1) 或 O(n)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 输入为空
- 答案不存在
- 极端数据规模

## 十、算法地图

```mermaid
flowchart LR
    A["读题：查找高 tokens 使用量的用户"] --> B["抽象：综合算法"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **综合算法** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

