---
title: "3808. 寻找情绪一致的用户"
problem_id: "3808"
slug: "find-emotionally-consistent-users"
difficulty: "中等"
category: "综合算法"
tags: []
language: "Python 3"
source: "https://leetcode.cn/problems/find-emotionally-consistent-users/"
generated: "2026-12-05"
---

# 3808. 寻找情绪一致的用户

> **难度**：中等　**主题**：算法　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-emotionally-consistent-users/)

## 一、题意与约束

表：`reactions`

```
+--------------+---------+
| Column Name | Type |
+--------------+---------+
| user_id | int |
| content_id | int |
| reaction | varchar |
+--------------+---------+
(user_id, content_id) 是这张表的主键（值互不相同）。
每一行代表用户对某条内容的反应。
```

根据以下要求编写一个解决方案，以识别 <strong>情绪一致的用户</strong>：

- 为每个用户统计他们发送的总反应次数。

- 仅包含 <strong>至少对</strong>`5`<strong>个不同内容项</strong> 作出反应的用户。

- 如果用户 <strong>至少</strong> `60%` 的反应属于 <strong>同一种类型</strong>，则认为其 <strong>情绪一致</strong>。

返回结果表按 `reaction_ratio` <strong>降序</strong> 排序，然后按 `user_id` <strong>升序</strong> 排序。

<strong>注意：</strong>

- `reaction_ratio` 应该舍入到 `2` 位小数

结果格式如下所示。

<strong>示例：</strong>

<strong>输入：</strong>

reactions 表：

```
+---------+------------+----------+
| user_id | content_id | reaction |
+---------+------------+----------+
| 1 | 101 | like |
| 1 | 102 | like |
| 1 | 103 | like |
| 1 | 104 | wow |
| 1 | 105 | like |
| 2 | 201 | like |
| 2 | 202 | wow |
| 2 | 203 | sad |
| 2 | 204 | like |
| 2 | 205 | wow |
| 3 | 301 | love |
| 3 | 302 | love |
| 3 | 303 | love |
| 3 | 304 | love |
| 3 | 305 | love |
+---------+------------+----------+
```

<strong>输出：</strong>

```
+---------+-------------------+----------------+
| user_id | dominant_reaction | reaction_ratio |
+---------+-------------------+----------------+
| 3 | love | 1.00 |
| 1 | like | 0.80 |
+---------+-------------------+----------------+
```

<strong>解释：</strong>

- <strong>用户 1：</strong>

- 总反应数 = 5

- 'like' 出现了 4 次

- reaction_ratio = 4 / 5 = 0.80

- 满足 60% 一致的要求

- <strong>用户 2：</strong>

- 总反应数 = 5

- 出现最多的反应只出现了 2 次

- reaction_ratio = 2 / 5 = 0.40

- 不满足一致的要求

- <strong>用户 3：</strong>

- 总反应数 = 5

- 'love' 出现了 5 次

- reaction_ratio = 5 / 5 = 1.00

- 满足一致的要求

结果表按 reaction_ratio 降序排序，然后按 user_id 升序排序。

## 二、思考过程

先抓住题目的对象与目标：**寻找情绪一致的用户**。它被标记为「基础算法」，难度为「中等」。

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
from decimal import Decimal, ROUND_HALF_UP

def r2(x):
    return float(Decimal(str(x)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP))

def find_emotionally_consistent_users(reactions: pd.DataFrame) -> pd.DataFrame:
    rows=[]
    for uid, grp in reactions.groupby('user_id'):
        if grp['content_id'].nunique()<5: continue
        n=len(grp); vc=grp['reaction'].value_counts(); mx=int(vc.max()); dom=vc.idxmax()
        ratio=mx/n
        if ratio>=0.6:
            rows.append((uid,dom,ratio))
    r=pd.DataFrame(rows,columns=['user_id','dominant_reaction','ratio_raw'])
    r=r.sort_values(['ratio_raw','user_id'],ascending=[False,True])
    r['reaction_ratio']=r['ratio_raw'].apply(r2)
    return r[['user_id','dominant_reaction','reaction_ratio']].reset_index(drop=True)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 9 行：`for uid, grp in reactions.groupby('user_id'):` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 5 行 `return float(Decimal(str(x)).quantize(Decimal('0.01'), rounding=`；第 18 行 `return r[['user_id','dominant_reaction','reaction_ratio']].reset` |

代码的骨架是“维护 综合算法 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

对状态数或递归深度归纳：初始状态正确；每次转移只依赖已证明正确的状态，终止时得到目标解。

## 八、复杂度分析

- **时间**：O(n)（线性扫描）
- **空间**：O(1) 或 O(n)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 输入为空
- 答案不存在
- 极端数据规模

## 十、算法地图

```mermaid
flowchart LR
    A["读题：寻找情绪一致的用户"] --> B["抽象：综合算法"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **综合算法** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

