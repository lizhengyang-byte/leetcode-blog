---
title: "1996. 游戏中弱角色的数量"
problem_id: "1996"
slug: "the-number-of-weak-characters-in-the-game"
difficulty: "中等"
category: "堆与有序集合"
tags: ["栈", "贪心", "数组", "排序", "单调栈"]
language: "Python 3"
source: "https://leetcode.cn/problems/the-number-of-weak-characters-in-the-game/"
generated: "2026-12-05"
---

# 1996. 游戏中弱角色的数量

> **难度**：中等　**主题**：栈 · 贪心 · 数组 · 排序 · 单调栈　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/the-number-of-weak-characters-in-the-game/)

## 一、题意与约束

你正在参加一个多角色游戏，每个角色都有两个主要属性：<strong>攻击</strong> 和 <strong>防御</strong> 。给你一个二维整数数组 `properties` ，其中 `properties[i] = [attack<sub>i</sub>, defense<sub>i</sub>]` 表示游戏中第 `i` 个角色的属性。

如果存在一个其他角色的攻击和防御等级 <strong>都严格高于</strong> 该角色的攻击和防御等级，则认为该角色为 <strong>弱角色</strong> 。更正式地，如果认为角色 `i` <strong>弱于</strong> 存在的另一个角色 `j` ，那么 `attack<sub>j</sub>> attack<sub>i</sub>` 且 `defense<sub>j</sub>> defense<sub>i</sub>` 。

返回 <strong>弱角色</strong> 的数量。

<strong>示例 1：</strong>

```
输入：properties = [[5,5],[6,3],[3,6]]
输出：0
解释：不存在攻击和防御都严格高于其他角色的角色。
```

<strong>示例 2：</strong>

```
输入：properties = [[2,2],[3,3]]
输出：1
解释：第一个角色是弱角色，因为第二个角色的攻击和防御严格大于该角色。
```

<strong>示例 3：</strong>

```
输入：properties = [[1,5],[10,4],[4,3]]
输出：1
解释：第三个角色是弱角色，因为第二个角色的攻击和防御严格大于该角色。
```

<strong>提示：</strong>

- `2 <= properties.length <= 10⁵`

- `properties[i].length == 2`

- `1 <= attack<sub>i</sub>, defense<sub>i</sub><= 10⁵`

## 二、思考过程

先抓住题目的对象与目标：**游戏中弱角色的数量**。它被标记为「栈、贪心、数组、排序」，难度为「中等」。

第一层思考：每次只需要当前最小/最大候选，而不需要完整排序。堆用局部有序性换取更低的维护成本；有序集合则支持排名与前后驱查询。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **堆与有序集合**。形式化建模如下：

堆维护偏序：父节点不大于（或不小于）子节点。插入与删除堆顶的代价为 $O(\log n)$，取极值为 $O(1)$。若只需前 $k$ 个候选，保留大小为 $k$ 的堆即可把空间压到 $O(k)$。

![堆与有序集合结构示意图](../assets/diagrams/heap.svg)

*图：局部堆序：堆顶始终是当前最优候选。*

## 四、算法设计

1. 选择极值方向
2. 维护容量或堆序
3. 弹出无效候选
4. 取堆顶作为答案

## 五、代码实现

```python3
class Solution:
    def numberOfWeakCharacters(self, properties):
        properties.sort(key=lambda x:(-x[0],x[1]))
        mx=0; ans=0; i=0; n=len(properties)
        while i<n:
            j=i
            while j<n and properties[j][0]==properties[i][0]: j+=1
            for k in range(i,j):
                if properties[k][1]<mx: ans+=1
            for k in range(i,j): mx=max(mx,properties[k][1])
            i=j
        return ans
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 5 行：`while i<n:` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 12 行 `return ans` |

代码的骨架是“维护 堆与有序集合 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

堆序保证堆顶是当前极值；每次弹出后下沉恢复堆序，因此连续取出的序列单调。

## 八、复杂度分析

- **时间**：O(n log n)（堆操作）或 O(n log k)
- **空间**：O(n) 或 O(k)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 堆顶为空
- 相同优先级元素的稳定性
- 容量 k 大于元素数

## 十、算法地图

```mermaid
flowchart LR
    A["读题：游戏中弱角色的数量"] --> B["抽象：堆与有序集合"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **堆与有序集合** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

