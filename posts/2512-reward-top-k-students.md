---
title: "2512. 奖励最顶尖的 K 名学生"
problem_id: "2512"
slug: "reward-top-k-students"
difficulty: "中等"
category: "哈希表"
tags: ["数组", "哈希表", "字符串", "排序", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/reward-top-k-students/"
generated: "2026-12-05"
---

# 2512. 奖励最顶尖的 K 名学生

> **难度**：中等　**主题**：数组 · 哈希表 · 字符串 · 排序 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/reward-top-k-students/)

## 一、题意与约束

给你两个字符串数组 `positive_feedback` 和 `negative_feedback` ，分别包含表示正面的和负面的词汇。<strong>不会</strong> 有单词同时是正面的和负面的。

一开始，每位学生分数为 `0` 。每个正面的单词会给学生的分数 <strong>加</strong>`3` 分，每个负面的词会给学生的分数 <strong>减</strong> `1` 分。

给你 `n` 个学生的评语，用一个下标从 <strong>0</strong> 开始的字符串数组 `report` 和一个下标从 <strong>0</strong> 开始的整数数组 `student_id` 表示，其中 `student_id[i]` 表示这名学生的 ID ，这名学生的评语是 `report[i]` 。每名学生的 ID <strong>互不相同</strong>。

给你一个整数 `k` ，请你返回按照得分 <strong>从高到低</strong> 最顶尖的<em></em>`k` 名学生。如果有多名学生分数相同，ID 越小排名越前。

<strong>示例 1：</strong>

```
输入：positive_feedback = ["smart","brilliant","studious"], negative_feedback = ["not"], report = ["this student is studious","the student is smart"], student_id = [1,2], k = 2
输出：[1,2]
解释：
两名学生都有 1 个正面词汇，都得到 3 分，学生 1 的 ID 更小所以排名更前。
```

<strong>示例 2：</strong>

```
输入：positive_feedback = ["smart","brilliant","studious"], negative_feedback = ["not"], report = ["this student is not studious","the student is smart"], student_id = [1,2], k = 2
输出：[2,1]
解释：
- ID 为 1 的学生有 1 个正面词汇和 1 个负面词汇，所以得分为 3-1=2 分。
- ID 为 2 的学生有 1 个正面词汇，得分为 3 分。
学生 2 分数更高，所以返回 [2,1] 。
```

<strong>提示：</strong>

- `1 <= positive_feedback.length, negative_feedback.length <= 10⁴`

- `1 <= positive_feedback[i].length, negative_feedback[j].length <= 100`

- `positive_feedback[i]` 和 `negative_feedback[j]` 都只包含小写英文字母。

- `positive_feedback` 和 `negative_feedback` 中不会有相同单词。

- `n == report.length == student_id.length`

- `1 <= n <= 10⁴`

- `report[i]` 只包含小写英文字母和空格 `' '` 。

- `report[i]` 中连续单词之间有单个空格隔开。

- `1 <= report[i].length <= 100`

- `1 <= student_id[i] <= 10⁹`

- `student_id[i]` 的值 <strong>互不相同</strong> 。

- `1 <= k <= n`

## 二、思考过程

先抓住题目的对象与目标：**奖励最顶尖的 K 名学生**。它被标记为「数组、哈希表、字符串、排序」，难度为「中等」。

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
    def topStudents(self, positive_feedback, negative_feedback, report, student_id, k):
        pos=set(positive_feedback); neg=set(negative_feedback)
        items=[]
        for r,i in zip(report,student_id):
            sc=sum(3 if w in pos else -1 if w in neg else 0 for w in r.split())
            items.append((-sc,i))
        items.sort()
        return [i for _,i in items[:k]]
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 5 行：`for r,i in zip(report,student_id):` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 9 行 `return [i for _,i in items[:k]]` |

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
    A["读题：奖励最顶尖的 K 名学生"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

