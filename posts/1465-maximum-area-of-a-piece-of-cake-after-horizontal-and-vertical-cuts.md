---
title: "1465. 切割后面积最大的蛋糕"
problem_id: "1465"
slug: "maximum-area-of-a-piece-of-cake-after-horizontal-and-vertical-cuts"
difficulty: "中等"
category: "排序与选择"
tags: ["贪心", "数组", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-area-of-a-piece-of-cake-after-horizontal-and-vertical-cuts/"
generated: "2026-12-04"
---

# 1465. 切割后面积最大的蛋糕

> **难度**：中等　**主题**：贪心 · 数组 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-area-of-a-piece-of-cake-after-horizontal-and-vertical-cuts/)

## 一、题意与约束

矩形蛋糕的高度为 `h` 且宽度为 `w`，给你两个整数数组 `horizontalCuts` 和 `verticalCuts`，其中：

- `horizontalCuts[i]` 是从矩形蛋糕顶部到第 `i` 个水平切口的距离

- `verticalCuts[j]` 是从矩形蛋糕的左侧到第 `j` 个竖直切口的距离

请你按数组 <em>`horizontalCuts`</em>和<em>`verticalCuts`</em>中提供的水平和竖直位置切割后，请你找出 <strong>面积最大</strong> 的那份蛋糕，并返回其 <strong>面积</strong> 。由于答案可能是一个很大的数字，因此需要将结果 <strong>对</strong> `10⁹+ 7` <strong>取余</strong> 后返回。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/05/30/leetcode_max_area_2.png)

```
输入：h = 5, w = 4, horizontalCuts = [1,2,4], verticalCuts = [1,3]
输出：4 
解释：上图所示的矩阵蛋糕中，红色线表示水平和竖直方向上的切口。切割蛋糕后，绿色的那份蛋糕面积最大。
```

<strong>示例 2：</strong>

<strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/05/30/leetcode_max_area_3.png)

</strong>

```
输入：h = 5, w = 4, horizontalCuts = [3,1], verticalCuts = [1]
输出：6
解释：上图所示的矩阵蛋糕中，红色线表示水平和竖直方向上的切口。切割蛋糕后，绿色和黄色的两份蛋糕面积最大。
```

<strong>示例 3：</strong>

```
输入：h = 5, w = 4, horizontalCuts = [3], verticalCuts = [3]
输出：9
```

<strong>提示：</strong>

- `2 <= h, w <= 10⁹`

- `1 <= horizontalCuts.length <= min(h - 1, 10⁵)`

- `1 <= verticalCuts.length <= min(w - 1, 10⁵)`

- `1 <= horizontalCuts[i] < h`

- `1 <= verticalCuts[i] < w`

- 题目数据保证 `horizontalCuts` 中的所有元素各不相同

- 题目数据保证 `verticalCuts` 中的所有元素各不相同

## 二、思考过程

先抓住题目的对象与目标：**切割后面积最大的蛋糕**。它被标记为「贪心、数组、排序」，难度为「中等」。

第一层思考：排序把无序集合变成可利用的单调结构；很多“第 k 小/相邻差/区间合并”问题在排序后只需一次线性扫描。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **排序与选择**。形式化建模如下：

排序建立全序关系 $\preceq$，使任意相邻元素满足 $a_i\preceq a_{i+1}$。比较排序的决策树下界为
$$T(n)\ge \log_2(n!)=\Theta(n\log n).$$
排序后，第 $k$ 小、相邻差与区间合并都可在线性扫描中解决。

![排序与选择结构示意图](../assets/diagrams/sort.svg)

*图：排序把无序集合变成单调序列。*

## 四、算法设计

1. 确定排序键
2. 排序或维护前 k
3. 线性扫描统计
4. 输出结果

## 五、代码实现

```python3
class Solution:
    def maxArea(self, h, w, horizontalCuts, verticalCuts):
        MOD = 10 ** 9 + 7
        hs = sorted([0] + horizontalCuts + [h])
        vs = sorted([0] + verticalCuts + [w])
        mh = max(hs[i + 1] - hs[i] for i in range(len(hs) - 1))
        mv = max(vs[i + 1] - vs[i] for i in range(len(vs) - 1))
        return mh * mv % MOD

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 6 行：`mh = max(hs[i + 1] - hs[i] for i in range(len(hs) - 1))` |
| 分支 | 0 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 8 行 `return mh * mv % MOD` |

代码的骨架是“维护 排序与选择 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

比较排序的每次交换消除一个逆序；排序后全序成立。基于比较的决策树下界由 $n!$ 种可能排列推出。

## 八、复杂度分析

- **时间**：O(n log n)（比较排序）或 O(n + k)（计数排序）
- **空间**：O(n) 或 O(1)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 比较器是否满足全序
- 相同键的稳定性
- 第 k 小从 0 还是 1 开始

## 十、算法地图

```mermaid
flowchart LR
    A["读题：切割后面积最大的蛋糕"] --> B["抽象：排序与选择"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **排序与选择** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

