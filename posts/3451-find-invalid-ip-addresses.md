---
title: "3451. 查找无效的 IP 地址"
problem_id: "3451"
slug: "find-invalid-ip-addresses"
difficulty: "困难"
category: "数据库"
tags: ["数据库"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-invalid-ip-addresses/"
generated: "2026-12-05"
---

# 3451. 查找无效的 IP 地址

> **难度**：困难　**主题**：数据库　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-invalid-ip-addresses/)

## 一、题意与约束

表：`logs`

```
+-------------+---------+
| Column Name | Type |
+-------------+---------+
| log_id | int |
| ip | varchar |
| status_code | int |
+-------------+---------+
log_id 是这张表的唯一主键。
每一行包含服务器访问日志信息，包括 IP 地址和 HTTP 状态码。
```

编写一个解决方案来查找 <strong>无效的 IP 地址</strong>。每个 IP 地址中的八位字节包含 `1` 到 `3` 位数字。一个 IPv4 地址如果满足以下任何条件之一，则无效：

- 任何 8 位字节中包含 <strong>大于</strong> `255` 的数字

- 任何 8 位字节中含有 <strong>前导零</strong>（如 `01.02.03.04`）

- <strong>少于或多于</strong> `4` 个 8 位字节

返回结果表分别以 `invalid_count`，`ip` <strong>降序</strong> 排序。

结果格式如下所示。

<strong>示例：</strong>

<strong>输入：</strong>

logs 表：

```
+--------+---------------+-------------+
| log_id | ip | status_code | 
+--------+---------------+-------------+
| 1 | 192.168.1.1 | 200 | 
| 2 | 256.1.2.3 | 404 | 
| 3 | 192.168.001.1 | 200 | 
| 4 | 192.168.1.1 | 200 | 
| 5 | 192.168.1 | 500 | 
| 6 | 256.1.2.3 | 404 | 
| 7 | 192.168.001.1 | 200 | 
+--------+---------------+-------------+
```

<strong>输出：</strong>

```
+---------------+--------------+
| ip | invalid_count|
+---------------+--------------+
| 256.1.2.3 | 2 |
| 192.168.001.1 | 2 |
| 192.168.1 | 1 |
+---------------+--------------+
```

<strong>解释：</strong>

- 256.1.2.3 是无效的，因为 256 > 255

- 192.168.001.1 是无效的，因为有前导零

- 192.168.1 是非法的，因为只有 3 个 8 位字节

输出表分别以 `invalid_count`，`ip` 降序排序。

## 二、思考过程

先抓住题目的对象与目标：**查找无效的 IP 地址**。它被标记为「数据库」，难度为「困难」。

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

def find_invalid_ips(logs: pd.DataFrame) -> pd.DataFrame:
    def bad(ip):
        parts=str(ip).split('.')
        if len(parts)!=4: return True
        for p in parts:
            if not p.isdigit() or len(p)<1 or len(p)>3: return True
            if len(p)>1 and p[0]=='0': return True
            if int(p)>255: return True
        return False
    r=logs[logs['ip'].apply(bad)].groupby('ip').size().reset_index(name='invalid_count')
    return r.sort_values(['invalid_count','ip'],ascending=[False,False]).reset_index(drop=True)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 7 行：`for p in parts:` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 6 行 `if len(parts)!=4: return True`；第 8 行 `if not p.isdigit() or len(p)<1 or len(p)>3: return True` |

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
    A["读题：查找无效的 IP 地址"] --> B["抽象：数据库"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数据库** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

