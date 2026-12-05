---
title: "3606. 优惠券校验器"
problem_id: "3606"
slug: "coupon-code-validator"
difficulty: "简单"
category: "哈希表"
tags: ["数组", "哈希表", "字符串", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/coupon-code-validator/"
generated: "2026-12-05"
---

# 3606. 优惠券校验器

> **难度**：简单　**主题**：数组 · 哈希表 · 字符串 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/coupon-code-validator/)

## 一、题意与约束

给你三个长度为 `n` 的数组，分别描述 `n` 个优惠券的属性：`code`、`businessLine` 和 `isActive`。其中，第 `i` 个优惠券具有以下属性：

- `code[i]`：一个 <strong>字符串</strong>，表示优惠券的标识符。

- `businessLine[i]`：一个 <strong>字符串</strong>，表示优惠券所属的业务类别。

- `isActive[i]`：一个 <strong>布尔值</strong>，表示优惠券是否当前有效。

当以下所有条件都满足时，优惠券被认为是 <strong>有效的</strong>：

- `code[i]` 不能为空，并且仅由字母数字字符（a-z、A-Z、0-9）和下划线（`_`）组成。

- `businessLine[i]` 必须是以下四个类别之一：`"electronics"`、`"grocery"`、`"pharmacy"`、`"restaurant"`。

- `isActive[i]` 为 <strong>true</strong>。

返回所有 <strong>有效优惠券的标识符</strong>组成的数组，按照以下规则排序：

- 先按照其 <strong>businessLine</strong> 的顺序排序：`"electronics"`、`"grocery"`、`"pharmacy"`、`"restaurant"`。

- 在每个类别内，再按照 <strong>标识符的字典序（升序）</strong>排序。

<strong>示例 1：</strong>

<strong>输入：</strong> code = ["SAVE20","","PHARMA5","SAVE@20"], businessLine = ["restaurant","grocery","pharmacy","restaurant"], isActive = [true,true,true,true]

<strong>输出：</strong> ["PHARMA5","SAVE20"]

<strong>解释：</strong>

- 第一个优惠券有效。

- 第二个优惠券的标识符为空（无效）。

- 第三个优惠券有效。

- 第四个优惠券的标识符包含特殊字符 `@`（无效）。

<strong>示例 2：</strong>

<strong>输入：</strong> code = ["GROCERY15","ELECTRONICS_50","DISCOUNT10"], businessLine = ["grocery","electronics","invalid"], isActive = [false,true,true]

<strong>输出：</strong> ["ELECTRONICS_50"]

<strong>解释：</strong>

- 第一个优惠券无效，因为它未激活。

- 第二个优惠券有效。

- 第三个优惠券无效，因为其业务类别无效。

<strong>提示：</strong>

- `n == code.length == businessLine.length == isActive.length`

- `1 <= n <= 100`

- `0 <= code[i].length, businessLine[i].length <= 100`

- `code[i]` 和 `businessLine[i]` 由可打印的 ASCII 字符组成。

- `isActive[i]` 的值为 `true` 或 `false`。

## 二、思考过程

先抓住题目的对象与目标：**优惠券校验器**。它被标记为「数组、哈希表、字符串、排序」，难度为「简单」。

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
    def validateCoupons(self, code: List[str], businessLine: List[str], isActive: List[bool]) -> List[str]:
        allowed = ["electronics", "grocery", "pharmacy", "restaurant"]
        res = []
        for c, b, a in zip(code, businessLine, isActive):
            if not a or not c:
                continue
            if b not in allowed:
                continue
            if all(ch.isalnum() and ord(ch) < 128 or ch == '_' for ch in c):
                res.append((allowed.index(b), c))
        res.sort()
        return [c for _, c in res]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 5 行：`for c, b, a in zip(code, businessLine, isActive):` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 13 行 `return [c for _, c in res]` |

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
    A["读题：优惠券校验器"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

