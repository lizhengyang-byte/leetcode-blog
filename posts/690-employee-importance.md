---
title: "690. 员工的重要性"
problem_id: "690"
slug: "employee-importance"
difficulty: "中等"
category: "哈希表"
tags: ["树", "深度优先搜索", "广度优先搜索", "数组", "哈希表"]
language: "Python 3"
source: "https://leetcode.cn/problems/employee-importance/"
generated: "2026-12-05"
---

# 690. 员工的重要性

> **难度**：中等　**主题**：树 · 深度优先搜索 · 广度优先搜索 · 数组 · 哈希表　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/employee-importance/)

## 一、题意与约束

你有一个保存员工信息的数据结构，它包含了员工唯一的 id ，重要度和直系下属的 id 。

给定一个员工数组 `employees`，其中：

- `employees[i].id` 是第 `i` 个员工的 ID。

- `employees[i].importance` 是第 `i` 个员工的重要度。

- `employees[i].subordinates` 是第 `i` 名员工的直接下属的 ID 列表。

给定一个整数 `id` 表示一个员工的 ID，返回这个员工和他所有下属的重要度的 <strong>总和</strong>。

<strong>示例 1：</strong>

<strong>

![题面示意图](https://pic.leetcode.cn/1716170448-dKZffb-image.png)

</strong>

```
输入：employees = [[1,5,[2,3]],[2,3,[]],[3,3,[]]], id = 1
输出：11
解释：
员工 1 自身的重要度是 5 ，他有两个直系下属 2 和 3 ，而且 2 和 3 的重要度均为 3 。因此员工 1 的总重要度是 5 + 3 + 3 = 11 。
```

<strong>示例 2：</strong>

<strong>

![题面示意图](https://pic.leetcode.cn/1716170929-dkWpra-image.png)

</strong>

```
输入：employees = [[1,2,[5]],[5,-3,[]]], id = 5
输出：-3
解释：员工 5 的重要度为 -3 并且没有直接下属。
因此，员工 5 的总重要度为 -3。
```

<strong>提示：</strong>

- `1 <= employees.length <= 2000`

- `1 <= employees[i].id <= 2000`

- 所有的 `employees[i].id` <strong>互不相同</strong>。

- `-100 <= employees[i].importance <= 100`

- 一名员工最多有一名直接领导，并可能有多名下属。

- `employees[i].subordinates` 中的 ID 都有效。

## 二、思考过程

先抓住题目的对象与目标：**员工的重要性**。它被标记为「树、深度优先搜索、广度优先搜索、数组」，难度为「中等」。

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
    def getImportance(self, employees: List['Employee'], id: int) -> int:
        d = {e.id: e for e in employees}
        total = 0
        st = [id]
        seen = set()
        while st:
            x = st.pop()
            if x in seen:
                continue
            seen.add(x)
            e = d[x]
            total += e.importance
            st.extend(e.subordinates)
        return total

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 3 行：`d = {e.id: e for e in employees}` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 15 行 `return total` |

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
    A["读题：员工的重要性"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

