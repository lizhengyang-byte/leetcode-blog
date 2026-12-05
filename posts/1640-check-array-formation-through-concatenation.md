---
title: "1640. 能否连接形成数组"
problem_id: "1640"
slug: "check-array-formation-through-concatenation"
difficulty: "简单"
category: "哈希表"
tags: ["数组", "哈希表"]
language: "Python 3"
source: "https://leetcode.cn/problems/check-array-formation-through-concatenation/"
generated: "2026-12-05"
---

# 1640. 能否连接形成数组

> **难度**：简单　**主题**：数组 · 哈希表　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/check-array-formation-through-concatenation/)

## 一、题意与约束

给你一个整数数组 `arr` ，数组中的每个整数 <strong>互不相同</strong> 。另有一个由整数数组构成的数组 `pieces`，其中的整数也 <strong>互不相同</strong> 。请你以 <strong>任意顺序</strong> 连接 `pieces` 中的数组以形成 `arr` 。但是，<strong>不允许</strong> 对每个数组 `pieces[i]` 中的整数重新排序。

如果可以连接<em></em>`pieces` 中的数组形成 `arr` ，返回 `true` ；否则，返回 `false` 。

<strong>示例 1：</strong>

```
输入：arr = [15,88], pieces = [[88],[15]]
输出：true
解释：依次连接 [15] 和 [88]
```

<strong>示例 2：</strong>

```
输入：arr = [49,18,16], pieces = [[16,18,49]]
输出：false
解释：即便数字相符，也不能重新排列 pieces[0]
```

<strong>示例 3：</strong>

```
输入：arr = [91,4,64,78], pieces = [[78],[4,64],[91]]
输出：true
解释：依次连接 [91]、[4,64] 和 [78]
```

<strong>提示：</strong>

- `1 <= pieces.length <= arr.length <= 100`

- `sum(pieces[i].length) == arr.length`

- `1 <= pieces[i].length <= arr.length`

- `1 <= arr[i], pieces[i][j] <= 100`

- `arr` 中的整数 <strong>互不相同</strong>

- `pieces` 中的整数 <strong>互不相同</strong>（也就是说，如果将 `pieces` 扁平化成一维数组，数组中的所有整数互不相同）

## 二、思考过程

先抓住题目的对象与目标：**能否连接形成数组**。它被标记为「数组、哈希表」，难度为「简单」。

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
    def canFormArray(self, arr: list, pieces: list) -> bool:
        d = {p[0]: p for p in pieces}
        i = 0
        while i < len(arr):
            if arr[i] not in d:
                return False
            p = d[arr[i]]
            if arr[i:i+len(p)] != p:
                return False
            i += len(p)
        return True
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 3 行：`d = {p[0]: p for p in pieces}` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 7 行 `return False`；第 10 行 `return False` |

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
    A["读题：能否连接形成数组"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

