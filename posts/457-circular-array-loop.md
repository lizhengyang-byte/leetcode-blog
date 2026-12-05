---
title: "457. 环形数组是否存在循环"
problem_id: "457"
slug: "circular-array-loop"
difficulty: "中等"
category: "哈希表"
tags: ["数组", "哈希表", "双指针", "Floyd 判圈算法"]
language: "Python 3"
source: "https://leetcode.cn/problems/circular-array-loop/"
generated: "2026-12-05"
---

# 457. 环形数组是否存在循环

> **难度**：中等　**主题**：数组 · 哈希表 · 双指针 · Floyd 判圈算法　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/circular-array-loop/)

## 一、题意与约束

存在一个不含 `0` 的<strong>环形</strong>数组 `nums` ，每个 `nums[i]` 都表示位于下标 `i` 的角色应该向前或向后移动的下标个数：

- 如果 `nums[i]` 是正数，<strong>向前</strong>（下标递增方向）移动 `nums[i]` 步

- 如果 `nums[i]` 是负数，<strong>向后</strong>（下标递减方向）移动 `abs(nums[i])` 步

因为数组是 <strong>环形</strong> 的，所以可以假设从最后一个元素向前移动一步会到达第一个元素，而第一个元素向后移动一步会到达最后一个元素。

数组中的 <strong>循环</strong> 由长度为 `k` 的下标序列 `seq` 标识：

- 遵循上述移动规则将导致一组重复下标序列 `seq[0] -> seq[1] -> ... -> seq[k - 1] -> seq[0] -> ...`

- 所有 `nums[seq[j]]` 应当不是 <strong>全正</strong> 就是 <strong>全负</strong>

- `k > 1`

如果 `nums` 中存在循环，返回 `true` ；否则，返回<em></em>`false`<em></em>。

<strong>示例 1：</strong>

![题面示意图](https://pic.leetcode.cn/1723688159-qYjpWT-image.png)

```
输入：nums = [2,-1,1,2,2]
输出：true
解释：图片展示了节点间如何连接。白色节点向前跳跃，而红色节点向后跳跃。
我们可以看到存在循环，按下标 0 -> 2 -> 3 -> 0 --> ...，并且其中的所有节点都是白色（以相同方向跳跃）。
```

<strong>示例 2：</strong>

![题面示意图](https://pic.leetcode.cn/1723688183-lRSkjp-image.png)

```
输入：nums = [-1,-2,-3,-4,-5,6]
输出：false
解释：图片展示了节点间如何连接。白色节点向前跳跃，而红色节点向后跳跃。
唯一的循环长度为 1，所以返回 false。
```

<strong>示例 3：</strong>

![题面示意图](https://pic.leetcode.cn/1723688199-nhaMuF-image.png)

```
输入：nums = [1,-1,5,1,4]
输出：true
解释：图片展示了节点间如何连接。白色节点向前跳跃，而红色节点向后跳跃。
我们可以看到存在循环，按下标 0 --> 1 --> 0 --> ...，当它的大小大于 1 时，它有一个向前跳的节点和一个向后跳的节点，所以 它不是一个循环。
我们可以看到存在循环，按下标 3 --> 4 --> 3 --> ...，并且其中的所有节点都是白色（以相同方向跳跃）。
```

<strong>提示：</strong>

- `1 <= nums.length <= 5000`

- `-1000 <= nums[i] <= 1000`

- `nums[i] != 0`

<strong>进阶：</strong>你能设计一个时间复杂度为 `O(n)` 且额外空间复杂度为 `O(1)` 的算法吗？

## 二、思考过程

先抓住题目的对象与目标：**环形数组是否存在循环**。它被标记为「数组、哈希表、双指针、Floyd 判圈算法」，难度为「中等」。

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
    def circularArrayLoop(self, nums: list[int]) -> bool:
        n = len(nums)
        for i in range(n):
            if nums[i] == 0:
                continue
            slow = fast = i
            sign = 1 if nums[i] > 0 else -1
            while True:
                slow = (slow + nums[slow]) % n
                if nums[slow] * sign <= 0 or nums[slow] % n == 0:
                    break
                fast = (fast + nums[fast]) % n
                if nums[fast] * sign <= 0 or nums[fast] % n == 0:
                    break
                fast = (fast + nums[fast]) % n
                if nums[fast] * sign <= 0 or nums[fast] % n == 0:
                    break
                if slow == fast:
                    return True
        return False

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 4 行：`for i in range(n):` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 20 行 `return True`；第 21 行 `return False` |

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
    A["读题：环形数组是否存在循环"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

