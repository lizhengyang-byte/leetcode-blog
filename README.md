# LeetCode 全解档案

> 3724 道 LeetCode 免费题，逐题形成「题意 → 思考 → 数学模型 → 代码 → 代码解析 → 正确性 → 复杂度 → 易错点 → 算法地图」的完整技术档案。

## 这是什么

这不是把 AC 代码堆在一起，而是把每道题写成可复习、可迁移的算法笔记：

- **完整题面**：题干、示例、约束、提示；
- **思考过程**：从第一反应到不变量；
- **数学模型**：状态、转移、单调性、复杂度；
- **AC 代码**：Python 3 为主，另含 JavaScript / Bash / MySQL；
- **代码解析**：入口、循环、分支、数据结构、返回位置；
- **正确性论证**：初始状态 → 转移保持 → 终止结论；
- **算法地图**：Mermaid 思维流程；
- **分层深读**：每个主题挑选代表题目增加深读章节。

## 站点结构

```text
posts/                 # 3724 篇 Markdown（构建时生成）
docs/                  # GitHub Pages 静态站
docs/problems/         # 每题独立 HTML
docs/md/               # 网页可访问的 Markdown 副本
docs/data/index.json   # 搜索索引
generate.py            # Markdown + HTML 生成器
scripts/assemble_data.py
data/chunks/           # 压缩语料分片（Base64）
```

## 构建

```bash
pip install beautifulsoup4 markdown
python scripts/assemble_data.py
python generate.py --data data/corpus.json --out docs --posts posts
```

推送 `main` 后，GitHub Actions 会自动重建并部署 Pages。站点同时保留 Markdown 副本：`/md/<题号>-<slug>.md`。

## 范围

- LeetCode 中国站全部 **3724 道免费题**；不含 793 道会员专享题。
- 代码来源于本账号的历史 AC 提交，按题落盘。
- 题目描述与示例版权归 LeetCode 所有；题解内容仅供学习交流。

## 说明

这是一套**分层档案**：全部题目具备统一、完整的基础分析；每个算法主题另选代表题目进入「深读」层。数学建模与复杂度按标签、代码结构和题面约束推导，极限数据仍应以实际提交结果为准。

---

维护者：[lizhengyang-byte](https://github.com/lizhengyang-byte)
