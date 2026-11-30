# 基因组拼装 Python 入门

《基因组拼装 Python 入门：从 reads 到基因组》的 Astro 静态书站，以及可单独分发的合并稿 `book.md`。

- 作者：YHM
- 版本：2026-11-29
- 结构：导读 + 5 篇 25 章 + 附录
- 站点 base：`/GenomicPythonStudyBook/`

## 目录

```
GenomicPythonStudyBook/
├─ src/content/book/      # 26 个 Markdown 章节（intro、ch01–ch25、appendix）
├─ src/layouts/           # BookLayout：侧边篇/章目录、小节跳转、上下章
├─ src/pages/             # 封面页与章节页
├─ src/data/site.ts       # 书名、作者、篇名
├─ public/figures/        # 14 张自绘 SVG 插图（fig01–fig14）
├─ public/notebooks/      # lesson15.ipynb（第 20 章配套下载）
├─ dist/                  # 构建产物（Astro + Pagefind 搜索索引）
├─ book.md                # 合并版全书（图片指向 public/figures）
└─ package.json
```

## 本地预览与构建

```bash
cd GenomicPythonStudyBook
npm install          # 首次；本机已带 node_modules 时可跳过
npm run dev          # 开发预览，打开 http://localhost:4321/GenomicPythonStudyBook/
npm run build        # astro build && pagefind --site dist
npm run preview      # 预览构建产物
```

`dist/` 需要从站点根路径访问（因为 `base` 是 `/GenomicPythonStudyBook/`），直接双击 `dist/index.html` 不会加载样式与相对链接。

## 部署到 GitHub Pages

- 线上地址：https://yin-huamin.github.io/GenomicPythonStudyBook/
- 仓库：https://github.com/yin-huamin/GenomicPythonStudyBook
- 推送 `main` 触发 `.github/workflows/deploy.yml`；仓库 Settings → Pages 的 Source 设为 **GitHub Actions**。
- `astro.config.mjs` 的 `base` 必须与仓库名一致（当前 `/GenomicPythonStudyBook/`），`site` 为 `https://yin-huamin.github.io`。

首次上传：

```bash
cd GenomicPythonStudyBook
git init -b main
git add -A
git commit -m "init: 基因组拼装 Python 入门"
git remote add origin git@github.com:yin-huamin/GenomicPythonStudyBook.git
git push -u origin main
```

之后更新内容只需：

```bash
git add -A && git commit -m "update chapters" && git push
```

## 章节结构

- 第 I 篇（1–7）：环境、变量、字符串、容器、循环、推导式
- 第 II 篇（8–15）：函数、文件、FASTA/FASTQ、generator、正则、模块、类
- 第 III 篇（16–18）：NumPy、axis/broadcasting、Pandas
- 第 IV 篇（19–23）：序列算法、k-mer、图、Eulerian path、组装评估与分箱
- 第 V 篇（24–25）：PyTorch 数据流、CNN/Transformer

导读里有原 Lesson 01–20 与本书章号的完整对照表。

## 内容来源

由 `D:\project\rosalind` 下的原始讲义整合而来，原始文件保持不动：

- `lession1.md`–`lesson14.md`（Lesson 01–14）
- `lesson15.ipynb`（Lesson 15，k-mer）
- `Metagenomics_Python_Handbook_L16_to_L20.md`（Lesson 16–20）

新增内容：第 1 章（环境与工具）、第 13 章（正则）、第 15 章（类与对象）、导读、附录；第 10–12 章由 Lesson 09 拆分，第 14 章在第 10 课内部补充了 3 个过渡小节。

生成与校对脚本放在上一级目录 `_bookbuild/`（`build_chapters.py`、`build_part2/3/4.py`、`split_ch14.py`、`insert_figures.py`、`make_figures.py`、`postprocess.py`、`build_book_md.py`、`check_code*.py`）。

## 已知限制

- 练习答案：第 1、13、15、20 章及第 20 章转换内容使用 `<details>` 折叠；Lesson 01–14 的原始练习答案多为随文讲解，未强制折叠。
- 代码验证：全书 1789 个 `python` 代码块做了语法检查；173 个“失败”绝大多数是示意图、伪代码或依赖上下文的片段。第 13 章 30 个可运行块全部通过，第 15 章可运行块通过（3 个失败是运行器跳过含 `...` 的类定义导致的误报），第 20 章部分片段依赖 notebook 上下文。
- 构建时偶发 `glob-loader duplicate id` 警告，来自 Astro 内容缓存，不影响生成的 29 个页面。
