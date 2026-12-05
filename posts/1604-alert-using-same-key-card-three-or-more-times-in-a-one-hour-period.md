---
title: "1604. 警告一小时内使用相同员工卡大于等于三次的人"
problem_id: "1604"
slug: "alert-using-same-key-card-three-or-more-times-in-a-one-hour-period"
difficulty: "中等"
category: "哈希表"
tags: ["数组", "哈希表", "字符串", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/alert-using-same-key-card-three-or-more-times-in-a-one-hour-period/"
generated: "2026-12-05"
---

# 1604. 警告一小时内使用相同员工卡大于等于三次的人

> **难度**：中等　**主题**：数组 · 哈希表 · 字符串 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/alert-using-same-key-card-three-or-more-times-in-a-one-hour-period/)

## 一、题意与约束

力扣公司的员工都使用员工卡来开办公室的门。每当一个员工使用一次他的员工卡，安保系统会记录下员工的名字和使用时间。如果一个员工在一小时时间内使用员工卡的次数大于等于三次，这个系统会自动发布一个 <strong>警告</strong> 。

给你字符串数组 `keyName` 和 `keyTime` ，其中 `[keyName[i], keyTime[i]]` 对应一个人的名字和他在 <strong>某一天</strong> 内使用员工卡的时间。

使用时间的格式是 <strong>24小时制</strong> ，形如<strong>"HH:MM"</strong> ，比方说 `"23:51"` 和 `"09:49"` 。

请你返回去重后的收到系统警告的员工名字，将它们按 <strong>字典序</strong><strong>升序</strong>排序后返回。

请注意 `"10:00"` - `"11:00"` 视为一个小时时间范围内，而 `"22:51"` - `"23:52"` 不被视为一小时时间范围内。

<strong>示例 1：</strong>

```
输入：keyName = ["daniel","daniel","daniel","luis","luis","luis","luis"], keyTime = ["10:00","10:40","11:00","09:00","11:00","13:00","15:00"]
输出：["daniel"]
解释："daniel" 在一小时内使用了 3 次员工卡（"10:00"，"10:40"，"11:00"）。
```

<strong>示例 2：</strong>

```
输入：keyName = ["alice","alice","alice","bob","bob","bob","bob"], keyTime = ["12:01","12:00","18:00","21:00","21:20","21:30","23:00"]
输出：["bob"]
解释："bob" 在一小时内使用了 3 次员工卡（"21:00"，"21:20"，"21:30"）。
```

<strong>提示：</strong>

- `1 <= keyName.length, keyTime.length <= 10⁵`

- `keyName.length == keyTime.length`

- `keyTime` 格式为 <strong>"HH:MM"</strong>。

- 保证 `[keyName[i], keyTime[i]]` 形成的二元对 <strong>互不相同</strong>。

- `1 <= keyName[i].length <= 10`

- `keyName[i]` 只包含小写英文字母。

## 二、思考过程

先抓住题目的对象与目标：**警告一小时内使用相同员工卡大于等于三次的人**。它被标记为「数组、哈希表、字符串、排序」，难度为「中等」。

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
    def alertNames(self, keyName, keyTime):
        from collections import defaultdict
        rec = defaultdict(list)
        for n, t in zip(keyName, keyTime):
            h, m = t.split(":")
            rec[n].append(int(h) * 60 + int(m))
        ans = []
        for n, ts in rec.items():
            ts.sort()
            for i in range(len(ts) - 2):
                if ts[i + 2] - ts[i] <= 60:
                    ans.append(n)
                    break
        return sorted(ans)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 5 行：`for n, t in zip(keyName, keyTime):` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 15 行 `return sorted(ans)` |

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
    A["读题：警告一小时内使用相同员工卡大于等于三次的人"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

