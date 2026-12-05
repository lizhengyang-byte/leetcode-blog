---
title: "2166. 设计位集"
problem_id: "2166"
slug: "design-bitset"
difficulty: "中等"
category: "哈希表"
tags: ["设计", "数组", "哈希表", "字符串"]
language: "Python 3"
source: "https://leetcode.cn/problems/design-bitset/"
generated: "2026-12-05"
---

# 2166. 设计位集

> **难度**：中等　**主题**：设计 · 数组 · 哈希表 · 字符串　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/design-bitset/)

## 一、题意与约束

<strong>位集 Bitset</strong> 是一种能以紧凑形式存储位的数据结构。

请你实现 `Bitset` 类。

- `Bitset(int size)` 用 `size` 个位初始化 Bitset ，所有位都是 `0` 。

- `void fix(int idx)` 将下标为 `idx` 的位上的值更新为 `1` 。如果值已经是 `1` ，则不会发生任何改变。

- `void unfix(int idx)` 将下标为 `idx` 的位上的值更新为 `0` 。如果值已经是 `0` ，则不会发生任何改变。

- `void flip()` 翻转 Bitset 中每一位上的值。换句话说，所有值为 `0` 的位将会变成 `1` ，反之亦然。

- `boolean all()` 检查 Bitset 中 <strong>每一位</strong> 的值是否都是 `1` 。如果满足此条件，返回 `true` ；否则，返回 `false` 。

- `boolean one()` 检查 Bitset 中 是否 <strong>至少一位</strong> 的值是 `1` 。如果满足此条件，返回 `true` ；否则，返回 `false` 。

- `int count()` 返回 Bitset 中值为 1 的位的 <strong>总数</strong> 。

- `String toString()` 返回 Bitset 的当前组成情况。注意，在结果字符串中，第 `i` 个下标处的字符应该与 Bitset 中的第 `i` 位一致。

<strong>示例：</strong>

```
输入
["Bitset", "fix", "fix", "flip", "all", "unfix", "flip", "one", "unfix", "count", "toString"]
[[5], [3], [1], [], [], [0], [], [], [0], [], []]
输出
[null, null, null, null, false, null, null, true, null, 2, "01010"]

解释
Bitset bs = new Bitset(5); // bitset = "00000".
bs.fix(3); // 将 idx = 3 处的值更新为 1 ，此时 bitset = "00010" 。
bs.fix(1); // 将 idx = 1 处的值更新为 1 ，此时 bitset = "01010" 。
bs.flip(); // 翻转每一位上的值，此时 bitset = "10101" 。
bs.all(); // 返回 False ，bitset 中的值不全为 1 。
bs.unfix(0); // 将 idx = 0 处的值更新为 0 ，此时 bitset = "00101" 。
bs.flip(); // 翻转每一位上的值，此时 bitset = "11010" 。
bs.one(); // 返回 True ，至少存在一位的值为 1 。
bs.unfix(0); // 将 idx = 0 处的值更新为 0 ，此时 bitset = "01010" 。
bs.count(); // 返回 2 ，当前有 2 位的值为 1 。
bs.toString(); // 返回 "01010" ，即 bitset 的当前组成情况。
```

<strong>提示：</strong>

- `1 <= size <= 10⁵`

- `0 <= idx <= size - 1`

- 至多调用 `fix`、`unfix`、`flip`、`all`、`one`、`count` 和 `toString` 方法 <strong>总共</strong> `10⁵` 次

- 至少调用 `all`、`one`、`count` 或 `toString` 方法一次

- 至多调用 `toString` 方法 `5` 次

## 二、思考过程

先抓住题目的对象与目标：**设计位集**。它被标记为「设计、数组、哈希表、字符串」，难度为「中等」。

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
class Bitset:
    def __init__(self, size):
        self.b = [0] * size
        self.size = size
        self.cnt = 0
        self.rev = False

    def fix(self, idx):
        if not self.rev:
            if self.b[idx] == 0:
                self.b[idx] = 1
                self.cnt += 1
        else:
            if self.b[idx] == 1:
                self.b[idx] = 0
                self.cnt += 1

    def unfix(self, idx):
        if not self.rev:
            if self.b[idx] == 1:
                self.b[idx] = 0
                self.cnt -= 1
        else:
            if self.b[idx] == 0:
                self.b[idx] = 1
                self.cnt -= 1

    def flip(self):
        self.rev = not self.rev
        self.cnt = self.size - self.cnt

    def all(self):
        return self.cnt == self.size

    def one(self):
        return self.cnt > 0

    def count(self):
        return self.cnt

    def toString(self):
        if not self.rev:
            return ''.join(str(x) for x in self.b)
        return ''.join('1' if x == 0 else '0' for x in self.b)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 43 行：`return ''.join(str(x) for x in self.b)` |
| 分支 | 10 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 33 行 `return self.cnt == self.size`；第 36 行 `return self.cnt > 0` |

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
    A["读题：设计位集"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

