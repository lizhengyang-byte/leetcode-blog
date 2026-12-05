---
title: "2013. 检测正方形"
problem_id: "2013"
slug: "detect-squares"
difficulty: "中等"
category: "哈希表"
tags: ["设计", "数组", "哈希表", "计数", "数据流"]
language: "Python 3"
source: "https://leetcode.cn/problems/detect-squares/"
generated: "2026-12-05"
---

# 2013. 检测正方形

> **难度**：中等　**主题**：设计 · 数组 · 哈希表 · 计数 · 数据流　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/detect-squares/)

## 一、题意与约束

给你一个在 X-Y 平面上的点构成的数据流。设计一个满足下述要求的算法：

- <strong>添加</strong> 一个在数据流中的新点到某个数据结构中<strong>。</strong>可以添加 <strong>重复</strong> 的点，并会视作不同的点进行处理。

- 给你一个查询点，请你从数据结构中选出三个点，使这三个点和查询点一同构成一个 <strong>面积为正</strong> 的 <strong>轴对齐正方形</strong> ，<strong>统计</strong> 满足该要求的方案数目<strong>。</strong>

<strong>轴对齐正方形</strong> 是一个正方形，除四条边长度相同外，还满足每条边都与 x-轴 或 y-轴 平行或垂直。

实现 `DetectSquares` 类：

- `DetectSquares()` 使用空数据结构初始化对象

- `void add(int[] point)` 向数据结构添加一个新的点 `point = [x, y]`

- `int count(int[] point)` 统计按上述方式与点 `point = [x, y]` 共同构造 <strong>轴对齐正方形</strong> 的方案数。

<strong>示例：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/09/01/image.png)

```
输入：
["DetectSquares", "add", "add", "add", "count", "count", "add", "count"]
[[], [[3, 10]], [[11, 2]], [[3, 2]], [[11, 10]], [[14, 8]], [[11, 2]], [[11, 10]]]
输出：
[null, null, null, null, 1, 0, null, 2]

解释：
DetectSquares detectSquares = new DetectSquares();
detectSquares.add([3, 10]);
detectSquares.add([11, 2]);
detectSquares.add([3, 2]);
detectSquares.count([11, 10]); // 返回 1 。你可以选择：
 // - 第一个，第二个，和第三个点
detectSquares.count([14, 8]); // 返回 0 。查询点无法与数据结构中的这些点构成正方形。
detectSquares.add([11, 2]); // 允许添加重复的点。
detectSquares.count([11, 10]); // 返回 2 。你可以选择：
 // - 第一个，第二个，和第三个点
 // - 第一个，第三个，和第四个点
```

<strong>提示：</strong>

- `point.length == 2`

- `0 <= x, y <= 1000`

- 调用 `add` 和 `count` 的 <strong>总次数</strong> 最多为 `5000`

## 二、思考过程

先抓住题目的对象与目标：**检测正方形**。它被标记为「设计、数组、哈希表、计数」，难度为「中等」。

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
class DetectSquares:
    def __init__(self):
        self.c={}
    def add(self, point):
        p=(point[0],point[1]); self.c[p]=self.c.get(p,0)+1
    def count(self, point):
        x,y=point; ans=0
        for (a,b),n in list(self.c.items()):
            if a==x and abs(b-y)>0:
                d=abs(b-y)
                for dx in (d,-d):
                    ans+=n*self.c.get((x+dx,b),0)*self.c.get((x+dx,y),0)
        return ans
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 8 行：`for (a,b),n in list(self.c.items()):` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 13 行 `return ans` |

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
    A["读题：检测正方形"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

