# LeetCode 全解档案

> 3724 道 LeetCode 免费题，逐题形成「题意 → 思考 → 数学模型 → 代码 → 代码解析 → 正确性 → 复杂度 → 易错点 → 算法地图」的完整技术档案。

站点已上线：<https://lizhengyang-byte.github.io/leetcode-blog/>

## 这是什么

这不是把 AC 代码堆在一起，而是把每道题写成可复习、可迁移的算法笔记：

- **完整题面**：题干、示例、约束、提示；
- **思考过程**：从第一反应到不变量；
- **数学模型**：状态、转移、单调性、复杂度；
- **AC 代码**：Python 3 3632 篇，MySQL 50 篇，JavaScript 37 篇，Bash 4 篇，C++ 1 篇；
- **代码解析**：入口、循环、分支、数据结构、返回位置；
- **正确性论证**：初始状态 → 转移保持 → 终止结论；
- **算法地图**：Mermaid 思维流程；
- **分层深读**：每个主题挑选代表题目增加深读章节；
- **文章导航**：每页带上一题 / 下一题链接。

## 仓库结构

```text
posts/                  # 3724 篇 Markdown
docs/                   # 构建产物（部署时生成，不提交 main）
.github/workflows/pages.yml  # 构建并发布 gh-pages 分支
generate.py             # Markdown + HTML 生成器
assets/                 # 样式、脚本、18 张分类示意图
scripts/                # 语料打包与示意图生成
```

## 构建

```bash
pip install -r requirements.txt
python generate.py --data data/corpus.json --out docs --posts posts
```

## 站点发布

`main` 每次推送后，GitHub Actions 会重新构建并强制发布到 `gh-pages` 分支，同时把刷新后的 `posts/` 提交回 `main`。GitHub Pages 的 Source 已设为 **Deploy from a branch**，分支 **gh-pages**，目录 **/(root)**，日常推送无需再次配置。

站点地址：<https://lizhengyang-byte.github.io/leetcode-blog/>

## 范围

- LeetCode 中国站全部 **3724 道免费题**；不含会员专享题。
- 代码来源于本账号的历史 AC 提交，按题落盘。
- 题目描述与示例版权归 LeetCode 所有；题解内容仅供学习交流。

## 说明

这是一套**分层档案**：全部题目具备统一、完整的基础分析；每个算法主题另选代表题目进入「深读」层。数学建模与复杂度按标签、代码结构和题面约束推导，极限数据仍应以实际提交结果为准。

---

维护者：[lizhengyang-byte](https://github.com/lizhengyang-byte)
