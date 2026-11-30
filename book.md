# 基因组拼装 Python 入门

> 从 reads 到基因组　·　YHM　·　最后更新 2026-11-29

---

## 目录

- 导读　这本书怎么用
- 第 1 章　开始之前：环境、工具与第一个脚本
- 第 2 章　Python 的基本世界观
- 第 3 章　String 与 DNA 序列
- 第 4 章　List、Tuple 与可变对象
- 第 5 章　Dictionary、Set 与高效查找
- 第 6 章　条件判断与循环
- 第 7 章　Pythonic Iteration：comprehension 与迭代思维
- 第 8 章　Function：把一次性代码变成可复用的工具
- 第 9 章　文件与路径：让 Python 处理真实数据
- 第 10 章　FASTA 解析与 generator：逐条处理大文件
- 第 11 章　FASTQ 与序列文件流水线
- 第 12 章　阶段实战：FASTA summary 与练习
- 第 13 章　正则表达式：从 FASTA header 到 GFF 属性
- 第 14 章　模块、包与 collections：把脚本组织成科研代码
- 第 15 章　类与对象：从 SeqRecord 到自定义 Dataset
- 第 16 章　NumPy：从 Python list 进入科学计算
- 第 17 章　NumPy 高维数据：axis、broadcasting 与 boolean indexing
- 第 18 章　Pandas：从 NumPy array 到组学数据表
- 第 19 章　Sequence Algorithms：从 DNA 字符串到生物信息学算法
- 第 20 章　k-mer：从序列切片到组装的基本数据单位
- 第 21 章　Graph：邻接表、degree 与 de Bruijn graph
- 第 22 章　Genome Assembly：Eulerian path、图简化与序列重建
- 第 23 章　组装评估与分箱特征：Biopython、pysam 与 TNF
- 第 24 章　NumPy → PyTorch：Tensor、序列编码与 DataLoader
- 第 25 章　Genomic Deep Learning：CNN、Transformer 与端到端项目
- 附录　速查表、标准库、术语与常见问题

---

# 导读　这本书怎么用

这是从一套 20 课的 Python 讲义整理成的书。它不打算把 Python 讲全，而是围绕一个目标：**让你能从一堆测序 reads 出发，用 Python 一步步走到基因组组装**。语法、数据结构、文件处理、NumPy、Pandas、图算法与深度学习，都是为这条主线服务的。

## 这本书写给谁

假设你：

- 会用 R 做基本的统计和画图，知道 vector、data.frame 是什么；
- 熟悉 Linux 命令行，跑过比对、变异检测或组装工具；
- 知道 FASTA/FASTQ 长什么样，但**没有系统写过 Python**。

如果你完全没碰过编程，这本书仍然能读，只是第 1–7 章会慢一些；如果你已经会 Python，可以直接从第 8 章或第 19 章开始。

## 全书结构

![图 1 全书地图：五篇与 25 章的主线](public/figures/fig01.svg)


全书分五篇：

- **第 I 篇（第 1–7 章）**：环境、变量、字符串、容器、循环与推导式。目标是把 Python 当成处理序列的工具。
- **第 II 篇（第 8–15 章）**：函数、文件、FASTA/FASTQ 解析、generator、正则、模块与类。目标是把一次性脚本写成可复用的科研代码。
- **第 III 篇（第 16–18 章）**：NumPy 与 Pandas。目标是处理矩阵形态的测序数据。
- **第 IV 篇（第 19–23 章）**：序列算法、k-mer、图、Eulerian path 与组装评估。这是全书的主线高潮。
- **第 V 篇（第 24–25 章）**：PyTorch 数据流与序列深度学习，属于进阶内容。

## 四条阅读路线

- **完整精读**：按顺序读。第 1–7 章不要跳，后面的 `yield`、comprehension、类都建立在这些基础上。
- **直取组装**：先读第 10–12 章（FASTA/FASTQ 与 generator）、第 19–23 章（算法与组装）；遇到语法障碍再回查前面。
- **只补 Python**：第 1–15 章，配合附录速查表。
- **30 分钟速览**：第 2、3、20、21、22 章，先建立“序列 → k-mer → 图 → 组装”的直觉。

## 每章怎么读

每章开头有一小段导语，说明这一章在主线上的位置；正文按 `N.1`、`N.2` 编号；章末是练习，答案默认折叠，建议先自己做一遍再展开。代码块可以直接复制运行；标注为 `text` 的块是输出、文件内容或伪代码，不需要运行。

## 与原讲义（第 2–25 章）的对照

本书由原来的 20 课整合而来，章号按阅读顺序重排。原始讲义文件保持不动；对照关系如下：

| 原讲义 | 本书 |
|---|---|
| 第 2 章 | 第 2 章 |
| 第 3 章 | 第 3 章 |
| 第 4 章 | 第 4 章 |
| 第 5 章 | 第 5 章 |
| 第 6 章 | 第 6 章 |
| 第 7 章 | 第 7 章 |
| 第 8 章 | 第 8 章 |
| 第 9 章 | 第 9 章 |
| 第 10–12 章 | 第 10–12 章（拆为 FASTA、FASTQ、阶段实战） |
| 第 14 章 | 第 14 章 |
| 第 16 章 | 第 16 章 |
| 第 17 章 | 第 17 章 |
| 第 18 章 | 第 18 章 |
| 第 19 章 | 第 19 章 |
| 第 20 章 | 第 20 章 |
| 第 21 章 | 第 21 章 |
| 第 22 章 | 第 22 章 |
| 第 23 章 | 第 23 章 |
| 第 24 章 | 第 24 章 |
| 第 25 章 | 第 25 章 |
| — | 第 1、13、15 章为新增（环境、正则、类与对象） |

## 代码与版本

示例使用 Python 3.11 及以上版本。主要依赖：

```bash
pip install numpy pandas biopython pysam torch
```

第 16–18 章需要 numpy 与 pandas；第 23 章需要 biopython 与 pysam；第 24–25 章需要 torch。环境准备见第 1 章。示例中的测序数据多为内嵌的小型序列，或由代码现场生成，不需要额外下载。

## 关于术语

全书采用“中文（English，缩写）”的首次出现写法，例如读段（read）、重叠群（contig）、k-mer、德布鲁因图（de Bruijn graph）。代码、文件名、命令与函数名一律保留英文。

## 反馈

如果发现错误，欢迎在本书的 GitHub 仓库提 issue。原始讲义与本书的差异，以本书为准；讲义的 `.ipynb` 文件保留在 `public/notebooks/` 下，方便对照运行。

---

# 第 1 章　开始之前：环境、工具与第一个脚本

这一章不急着讲语法，而是先把 Python 装好、把项目环境隔离好，再让一个最小的脚本在终端里跑起来。你会看清 Notebook 与 .py 脚本各自的位置，也会亲手建立贯穿全书的 `genomicpy` 环境。等 `hello_genome.py` 打印出第一条序列的 GC 含量，第 2 章的语法才有落脚点。

## 1.1 为什么先装环境：Notebook 与 .py 脚本

Python 程序能不能跑，不取决于你写了多少行，而取决于“哪一个解释器（interpreter）在执行它、这个解释器能找到哪些包（package）”。R 里装好 RStudio 就基本只有一个 R；Python 的编辑器、Notebook、解释器和包管理器（package manager）是分开的，所以先把它们理清，比急着写代码更重要。

环境（environment）可以理解成“一个解释器 + 一组只属于它的包”。同一个包在不同环境里可以是不同版本，互不干扰。第 2 章开始，本书默认你已经激活 `genomicpy` 环境；没有这一步，后面的 `import` 很容易失败。

交互式笔记本（notebook，文件后缀 `.ipynb`）把代码、输出和说明放在同一个文档里，适合边看边改；`.py` 脚本则是一个从上到下执行的纯文本文件，适合放进流程、批处理和版本管理。

| 对比项 | Notebook（`.ipynb`） | 脚本（`.py`） |
| --- | --- | --- |
| 执行方式 | 按单元格逐块运行 | 整个文件从上到下运行 |
| 典型用途 | 探索 FASTA、画 GC 分布、比较参数 | 批量修剪 reads、生成报告、接入流程 |
| 主要风险 | 单元格顺序乱，变量状态不透明 | 改一行就要重跑整段 |
| R 中的近亲 | R Markdown / Quarto | `Rscript script.R` |

Notebook 最大的陷阱是隐藏状态：你先运行了下面的单元格，又回头改上面的单元格，内存里留下的可能是一组“从未按顺序出现过”的变量。保存下来的输出也不等于证据，因为它可能来自旧代码。交付 Notebook 前，至少执行一次 Restart Kernel and Run All Cells。脚本没有这个问题，但脚本不适合快速看一条序列长什么样。

本书的分工是：第 2 章先在 Notebook 里逐段运行，获得即时反馈；第 8 章开始把逻辑收进函数，第 10 章之后处理 FASTA/FASTQ 时以 `.py` 脚本为主。两者用的必须是同一个环境，否则你在 Notebook 里装好的包，脚本仍然找不到。

## 1.2 三条安装路线：官网安装包、Miniconda 与系统包管理器

装 Python 有三条常见路线。它们没有绝对优劣，选一条走通即可；最怕的是三条混用，最后连 `python` 到底指向哪一个都不知道。包管理器在这里指负责下载、安装和升级软件的工具，Python 自己的包管理器是 pip，系统的则是 winget、Homebrew、apt 等，conda 则跨平台管理 Python 包和环境。

| 路线 | 适合 | 优点 | 要注意 |
| --- | --- | --- | --- |
| 官网安装包 | Windows / macOS 单机 | 干净、步骤直观 | 不负责项目隔离，还要自己建虚拟环境 |
| Miniconda | 需要多版本 Python、pysam/torch | 环境隔离，能装非 Python 依赖 | 体积较大，需要理解 conda 通道（channel） |
| 系统包管理器 | Linux 服务器、已有 Homebrew/winget | 快，和系统一致 | 版本受发行版限制，可能低于 3.11 |

### 路线一：官网安装包

Windows 打开 python.org 的 Downloads 页面，下载 64 位安装包。安装第一屏勾选“Add python.exe to PATH”，再点“Install Now”；如果没勾，`py` 启动器通常仍可用。装完关闭旧终端，重新打开 PowerShell 验证：

**Windows PowerShell**
```bash
py --version
python --version
```

macOS 同样从 python.org 下载 universal2 安装包，双击安装。macOS 自带的 `python3` 可能来自 Command Line Tools，版本未必够新；安装后用 `python3 --version` 验证。

Linux 一般不建议用官网安装包，因为发行版已经维护了 Python，自己编译容易和系统工具打架；请直接用路线三，或选 Miniconda。确有特殊版本需求时，可以下载源码，解压后执行 `./configure --prefix="$HOME/.local/python3.12"`、`make -j` 和 `make install`，再把 `$HOME/.local/python3.12/bin` 加进 PATH；新手不建议走这条路。

### 路线二：Miniconda

Miniconda 是 conda 的最小发行版，只带 Python 和 conda 本身，不预装几百个科学包。它既能创建隔离环境，也能安装带 C 库的二进制包，后面装 pysam、torch 时更省心。本书推荐这条路线。

Windows 从 docs.anaconda.com/miniconda/ 下载 `Miniconda3-latest-Windows-x86_64.exe`，安装时选“Just Me”，路径用没有空格和中文的目录（例如 `D:\miniconda3`），不要勾选把 conda 加进 PATH。装完后从开始菜单打开“Anaconda Prompt (miniconda3)”，执行 `conda --version` 应能输出版本号。

如果希望在普通 PowerShell 里使用 conda，执行一次 `conda init powershell`，关闭并重开终端。若提示脚本被禁止运行，再执行 `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`。

macOS 和 Linux 用命令行安装。macOS 的 Apple silicon 机器下载 arm64 版本，Intel 机器下载 x86_64 版本；Linux 用 x86_64 或 aarch64 版本：

**macOS（Apple silicon）**
```bash
curl -O https://repo.anaconda.com/miniconda/Miniconda3-latest-MacOSX-arm64.sh
bash Miniconda3-latest-MacOSX-arm64.sh -b -p "$HOME/miniconda3"
"$HOME/miniconda3/bin/conda" init zsh
```

**Linux（x86_64）**
```bash
curl -O https://repo.anaconda.com/miniconda/Miniconda3-latest-Linux-x86_64.sh
bash Miniconda3-latest-Linux-x86_64.sh -b -p "$HOME/miniconda3"
"$HOME/miniconda3/bin/conda" init bash
```

完成后重开终端，`conda --version` 应能输出版本号。

### 路线三：系统包管理器

| 平台 | 命令 | 验证 |
| --- | --- | --- |
| Windows | `winget install -e --id Python.Python.3.12` | 新终端里 `py --version` |
| macOS | `brew install python@3.12` | `python3.12 --version` |
| Ubuntu / Debian | `sudo apt update && sudo apt install -y python3.12 python3.12-venv python3-pip` | `python3 --version` |
| Fedora | `sudo dnf install -y python3.12 python3-pip` | `python3 --version` |

如果 `python3 --version` 只有 3.10，说明发行版版本太旧，直接用 Miniconda；不要为了升级系统 Python 去替换 `/usr/bin/python3`。在集群上，优先使用 `module avail python` 和 `module load python/3.11` 这类模块系统，不要覆盖管理员维护的环境。

选定路线后，把“用哪个命令启动 Python”记下来：Windows 通常是 `py` 或 `python`，macOS/Linux 通常是 `python3`。下一节开始，命令默认在已经激活的环境里执行；未特别注明平台的命令，表示 Windows PowerShell 与 macOS/Linux 相同。

## 1.3 conda 环境与 venv：一个项目一个环境

为什么不把所有包都装进 base？因为两个项目经常需要同一个包的不同版本：一个组装流程锁在 pysam 0.22，另一个新项目要用最新版；一个项目要图形处理器（Graphics Processing Unit，GPU）版 torch，另一个只要中央处理器（Central Processing Unit，CPU）版。装在一起，升级一个项目就会弄坏另一个。虚拟环境（virtual environment）就是给每个项目一套独立的包目录，conda 还能连 Python 解释器本身一起隔离。

conda 的常用操作如下：

| 操作 | Windows PowerShell | macOS / Linux |
| --- | --- | --- |
| 创建环境 | `conda create -n genomicpy python=3.11 -y` | 同左 |
| 激活 | `conda activate genomicpy` | 同左 |
| 查看当前解释器 | `Get-Command python` | `which python` |
| 退出 | `conda deactivate` | 同左 |
| 列出环境 | `conda env list` | 同左 |
| 删除环境 | `conda env remove -n genomicpy -y` | 同左 |

激活后提示符前会出现 `(genomicpy)`。用 `python --version` 确认是 3.11.x，用 `Get-Command python` 或 `which python` 确认路径里同时出现 `envs` 和 `genomicpy`。如果 PowerShell 提示找不到 `conda activate`，先执行 `conda init powershell` 并重开终端；临时救急也可以继续用 Anaconda Prompt。删除环境前先 `conda deactivate`。

如果你不想装 conda，用 Python 自带的 venv 也能达到“一项目一环境”。它只隔离包，不提供新的 Python 版本：

| 操作 | Windows PowerShell | macOS / Linux |
| --- | --- | --- |
| 创建 | `py -3.11 -m venv .venv` | `python3.11 -m venv .venv` |
| 激活 | `.\.venv\Scripts\Activate.ps1` | `source .venv/bin/activate` |
| 退出 | `deactivate` | 同左 |
| 删除 | `Remove-Item -Recurse -Force .venv` | `rm -rf .venv` |

Windows 如果激活时报“禁止运行脚本”，执行一次 `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`，或者改用 `.\.venv\Scripts\activate.bat`（cmd）。删除前先 `deactivate`；`.venv` 应该写进 `.gitignore`，不要把几百 MB 的包目录提交到仓库。

| 对比 | conda | venv |
| --- | --- | --- |
| 是否管理 Python 本身 | 是，可指定 3.11 | 否，依赖已有解释器 |
| 安装来源 | conda 通道与 PyPI | 主要是 PyPI |
| 适合 | 多版本、pysam/torch 等二进制依赖 | 纯 Python、已有 3.11+ |
| 体积与速度 | 较大、较慢 | 很小、很快 |

本书统一使用 conda 环境 `genomicpy`；如果你用 venv，把下文所有 `conda activate genomicpy` 换成 venv 的激活命令即可。判断自己有没有激活成功，最可靠的办法不是看提示符，而是看 `python` 的绝对路径。

## 1.4 pip 与包管理：把书里的依赖装上

pip 是 Python 的包安装器，包来自 Python 包索引（Python Package Index，PyPI）。在激活的环境里，永远优先写 `python -m pip`，而不是裸的 `pip`：前者明确使用当前 `python` 对应的 pip，后者可能指向另一个环境的旧 pip，这是“装了包却 import 不到”的头号原因。

先升级 pip，再安装本书的主依赖：

**Windows PowerShell 与 macOS / Linux（激活环境后命令相同）**
```bash
python -m pip install --upgrade pip
python -m pip install numpy pandas biopython pysam torch
```

这五个包分别负责：

| 包 | 用途 | R 中的大致对应 |
| --- | --- | --- |
| numpy | 数组与向量化数值计算 | 向量、矩阵 |
| pandas | 表格数据与分组统计 | `data.frame`、dplyr |
| biopython | FASTA/FASTQ/NCBI 等生物序列工具 | Bioconductor 里的序列包 |
| pysam | BAM/CRAM/VCF 读写，封装 htslib | Rsamtools |
| torch | 张量、自动微分与 GPU 计算 | 无直接对应 |

torch 的安装包很大，从几百 MB 到数 GB 不等。如果你只读第 I–IV 篇，可以先去掉 torch，等进入第 V 篇再装；其余四个包建议现在就装好。需要 GPU 版时，不要直接抄这里的命令，按 pytorch.org 上针对你的 CUDA（Compute Unified Device Architecture）版本生成的命令安装。

检查版本（激活环境后两个平台相同）：

```bash
python -m pip list
python -m pip show biopython
python -c "import numpy, pandas, Bio, pysam; print(numpy.__version__, pandas.__version__, Bio.__version__, pysam.__version__)"
python -c "import torch; print(torch.__version__)"
```

`pip show` 还会告诉你包的安装位置，路径里应同时出现 `envs` 和 `genomicpy`；如果显示的是系统目录，说明你装错了环境。版本号随发布日期变化，不要求和书里完全一致，能正常导入即可。如果暂时没装 torch，最后一行会报 `ModuleNotFoundError`，先跳过即可。

把当前环境固定下来，方便换机器或半年后复现（按平台选择）：

```bash
# Windows PowerShell
python -m pip freeze | Out-File -Encoding utf8 requirements.txt
# macOS / Linux
python -m pip freeze > requirements.txt
```

换到新环境后用 `python -m pip install -r requirements.txt` 恢复。`freeze` 会把间接依赖也写进去，文件较长，但胜在忠实。

国内网络下载慢时，可以临时用清华镜像源（mirror）：`python -m pip install -i https://pypi.tuna.tsinghua.edu.cn/simple numpy pandas biopython pysam`。也可以写成默认配置：`python -m pip config set global.index-url https://pypi.tuna.tsinghua.edu.cn/simple`。镜像同步可能滞后，遇到“找不到某个新版本”时去掉 `-i` 再试；torch 的 GPU 包通常要走 PyTorch 官方源，镜像未必完整。镜像只是加速手段，不是必选项，也不要把个人镜像配置提交进项目。

最后一条纪律：同一个环境里尽量只用一种安装器。用 conda 装了 numpy，又用 pip 装一个会带 numpy 的包，容易出现两个版本共存的怪问题。本书的约定是“conda 只负责创建环境，Python 包统一用 pip 装”。

## 1.5 JupyterLab / Notebook：先让代码跑在单元格里

JupyterLab 是带文件浏览器、终端和内核管理的网页界面；Jupyter Notebook 是更老的经典界面。两者打开的都是 `.ipynb` 文件，本书不区分得太细，统称 Notebook。安装（激活环境后两个平台命令相同）：

```bash
python -m pip install jupyterlab notebook
```

在项目目录启动：

```bash
jupyter lab
```

终端会打印类似 `http://localhost:8888/lab?token=...` 的地址，浏览器通常会自动打开；没有就手动复制。这个终端不能关，关掉服务就停了；在终端按两次 Ctrl+C 可以退出。

启动后在 Launcher 里点 Notebook → Python 3（或 File → New → Notebook）新建一个文件，再确认内核（kernel）：内核是真正执行单元格代码的进程，选错内核等于选错解释器。如果 Kernel 菜单里没有 `Python (genomicpy)`，在环境里补装并注册：

```bash
python -m pip install ipykernel
python -m ipykernel install --user --name genomicpy --display-name "Python (genomicpy)"
```

刷新页面，再通过 Kernel → Change Kernel 选择它。在任何 Notebook 里都可以用下面两行确认自己到底连到了哪里：

```python
import sys
print(sys.executable)
```

输出：

```text
<path>
```

输出路径里应同时出现 `envs` 和 `genomicpy`。单元格的常用快捷键是 Shift+Enter（运行并跳到下一格）、Ctrl+Enter（原地运行）、Alt+Enter（运行并在下面插入一格）。改完代码后，用 Restart Kernel and Run All Cells 从头跑一遍，能排掉大部分“隐藏状态”问题。

如果 Jupyter 跑在远端服务器上，用 `jupyter lab --no-browser --port 8888` 启动，再在本地做 SSH（Secure Shell）端口转发 `ssh -L 8888:localhost:8888 user@server`，最后打开本地浏览器里的地址。本书第 2 章会大量使用 Notebook，你可以先建一个空文件练手。

## 1.6 VS Code：写脚本与调试

Notebook 适合探索，但真正的流程代码最终要落在 `.py` 文件里。VS Code 是免费的集成开发环境（Integrated Development Environment，IDE），装好扩展后既能编辑脚本，也能连 Notebook 和远程服务器。

先从 code.visualstudio.com 安装，再在扩展面板搜索并安装“Python”（Microsoft）和可选的“Jupyter”。不要用 Code Runner 这类“一键运行”扩展代替官方 Python 扩展，它经常不激活当前环境，报错会让你怀疑人生。

用 File → Open Folder 打开整个项目目录，而不是只打开一个文件。然后按 Ctrl+Shift+P（macOS 是 Cmd+Shift+P），输入 `Python: Select Interpreter`，选择 `genomicpy` 环境，或手动指向：

| 平台 | 解释器路径 |
| --- | --- |
| Windows（conda） | `...\envs\genomicpy\python.exe` |
| Windows（venv） | `.venv\Scripts\python.exe` |
| macOS / Linux（conda） | `.../envs/genomicpy/bin/python` |
| macOS / Linux（venv） | `.venv/bin/python` |

选好后，VS Code 底部状态栏会显示 Python 版本。打开 `.py` 文件，点右上角的 ▷ 选择“Run Python File”，它会在集成终端里用选中的解释器运行；也可以自己开终端执行 `python hello_genome.py`。终端提示符前应有 `(genomicpy)`。

调试（debugging）是 VS Code 最值得先学会的功能。在 `hello_genome.py` 里 `gc = ...` 那一行左侧的空白处点一下，出现红点就是断点（breakpoint）；按 F5，第一次选择“Python File”，程序会停在断点处。左侧 Variables 面板能看到 `sequence` 的当前值，鼠标悬停也能看；F10 单步跳过，F11 单步进入函数，Shift+F5 停止。与其到处 `print`，不如在断点处看清变量。

macOS 上 F5 可能被系统功能键占用，用菜单 Run → Start Debugging 即可。若代码在服务器上，安装 Remote - SSH 扩展后连过去，解释器选择步骤完全一样，只是路径变成服务器上的环境。

## 1.7 第一个脚本：hello_genome.py

先建一个项目目录；`mkdir genomic-python` 和 `cd genomic-python` 这两条命令在 Windows PowerShell 与 macOS/Linux 上相同，在终端依次执行即可。

新建 `hello_genome.py`，内容如下。这个脚本不依赖任何第三方包，只要 Python 能启动就能运行：

```python
def gc_content(sequence: str) -> float:
    sequence = sequence.upper()
    gc = sequence.count("G") + sequence.count("C")
    return gc / len(sequence)


def main() -> None:
    sequence = "ATGCGTACGTAGCTAGCTAGCTAGCTAGCT"
    print(f"长度：{len(sequence)} bp")
    print(f"GC 含量：{gc_content(sequence):.2%}")


if __name__ == "__main__":
    main()
```

输出：

```text
长度：30 bp
GC 含量：50.00%
```

运行：

| 平台 | 命令 |
| --- | --- |
| Windows PowerShell | `python hello_genome.py` |
| macOS / Linux | `python3 hello_genome.py` |

输出：

```text
长度：30 bp
GC 含量：50.00%
```

几处语法先混个眼熟，第 2、3、8、9 章会逐一展开：`def` 把一段计算包成函数（function），参数后的 `: str` 和 `-> float` 只是类型提示（type hint），不参与运行；`sequence.upper()` 把软屏蔽（soft-masked）的小写碱基转成大写，否则 `g` 和 `c` 不会被计入；`len()` 取长度；`:.2%` 把 0.5 显示成 `50.00%`。脚本不会像 Notebook 那样自动显示最后一个表达式的值，所以结果要自己 `print`。

关键是最后两行。每个 `.py` 文件都是一个模块（module），有一个模块名存在 `__name__` 里：直接运行 `python hello_genome.py` 时，`__name__` 是 `"__main__"`，于是 `main()` 被调用；当这个文件被别的程序 `import hello_genome` 时，`__name__` 是 `"hello_genome"`，条件不成立，`main()` 不会执行。这样函数可以被复用、被测试，而不会在导入时偷偷跑一遍全流程。

可以验证一下（已激活环境，且终端在脚本所在目录时，两平台相同）：

```bash
python -c "import hello_genome; print('imported')"
```

输出只有 `imported`，没有长度和 GC 含量。R 里 `source("script.R")` 会把文件里的代码从头执行一遍；Python 的 `import` 则可以通过这个保护条件（guard）避免副作用。写流程时，这个习惯能省掉很多“为什么一 import 就开始跑”的事故。

如果提示 `can't open file 'hello_genome.py'`，先确认终端当前目录是脚本所在目录（`pwd` 或 `Get-Location`），或者用相对路径 `python scripts/hello_genome.py`。

## 1.8 本书代码的运行约定

本书以 Python 3.11+ 为基线，推荐 3.11 或 3.12；不建议第一个环境就用刚发布的最新大版本，因为 pysam、torch 的二进制包可能还没跟上。每章开始前先激活环境，并确认（两个平台命令相同）：

```bash
python --version
python -c "import sys; print(sys.executable)"
```

项目目录按下面的方式组织，路径尽量只用 ASCII 字符，不要带空格：

```text
genomic-python/
├── data/          # 小型 FASTA、FASTQ、BAM
├── notebooks/     # 探索用的 .ipynb
├── scripts/       # 可复用的 .py
└── hello_genome.py
```

本书的示例数据都很小，前几章直接写在代码里，从第 9 章开始读写文件，示例路径以 `data/` 为主；不需要下载几十 GB 的测序数据。所有相对路径都默认相对于项目根目录，所以运行脚本前先 `cd` 到项目根目录，不要双击文件碰运气。

依赖与章节的对应关系如下：

| 包 | 什么时候真正需要 |
| --- | --- |
| numpy、pandas | 第 III 篇的科学计算与表格处理 |
| biopython | 序列文件解析与公共数据库相关章节 |
| pysam | BAM/CRAM/VCF 等比对与变异文件 |
| torch | 只有第 V 篇的基因组深度学习（genomic deep learning）需要 |

Notebook 里的代码默认按小节独立可运行，但涉及文件时仍要先设置好工作目录（working directory）。凡是需要反复运行、接进管道或交给别人的代码，都放进 `.py` 文件，并在文件末尾加上 `if __name__ == "__main__":`。

## 1.9 常见报错：先看解释器，再看代码

### command not found：系统找不到 Python

Windows 的完整报错通常是“无法将‘python’项识别为 cmdlet、函数、脚本文件或可运行程序的名称”，macOS/Linux 则是 `command not found`。先分清是没装、没进 PATH，还是环境没激活：Windows 试 `py --version`，macOS/Linux 试 `python3 --version`；再用 `Get-Command python` 或 `which python` 看实际路径。如果路径指向 `WindowsApps`，多半是应用商店别名，在“管理应用执行别名”里关掉它，或改用 `py`。conda 用户重开终端，必要时执行 `conda init powershell` 或 `conda init zsh`。

### ModuleNotFoundError：包被装到了另一个解释器

报错形如 `ModuleNotFoundError: No module named 'pandas'`。九成不是“没装”，而是当前 Python 不是你以为的那个。先执行：

```bash
python -c "import sys; print(sys.executable)"

（示意，不运行）
python -m pip show pandas
```

如果 `pip show` 有输出，但 `sys.executable` 指向系统 Python，说明终端和安装用的不是同一个环境；重新激活 `genomicpy` 再装。在 Notebook 里则检查 Kernel 是否选错，在 VS Code 里检查右下角的解释器。确认缺包后，用 `python -m pip install pandas`，不要用裸 `pip`。

### 编码（encoding）问题：Windows 默认不一定是 UTF-8

读 UTF-8 的 FASTA 时可能遇到 `UnicodeDecodeError: 'gbk' codec can't decode byte ...`。Python 3 在 Windows 上仍可能按系统区域设置打开文件，所以读写文本时显式写编码：

```python
with open("data/example.fasta", encoding="utf-8") as handle:
    text = handle.read()
```

不要在分析代码里用 `errors="ignore"` 把问题糊过去，那会悄悄丢掉碱基或样本名。反向的 `UnicodeEncodeError` 常出现在往旧终端打印中文时，可以临时设置 `$env:PYTHONUTF8=1`（PowerShell）或 `export PYTHONUTF8=1`（macOS/Linux），或者用 `python -X utf8 hello_genome.py` 启动。

### 路径里的空格与中文

`cd C:\Users\Zhang San\genomic-python` 会把路径断成两段，必须加引号：`cd "C:\Users\Zhang San\genomic-python"`；macOS/Linux 同理。调用带空格的解释器时，PowerShell 用 `& "C:\Program Files\Python312\python.exe" hello_genome.py`，bash 用 `"/opt/my python/bin/python" hello_genome.py`。更彻底的做法是把项目、Miniconda 和数据都放在无空格、无中文的路径下；脚本内部用 `pathlib.Path` 拼路径，不要手工拼字符串。

## 1.10 本章小结

1. Notebook 适合探索，`.py` 脚本适合复用和流程；两者必须指向同一个环境。
2. 三条安装路线选一条即可；本书推荐 Miniconda，并给每个项目建独立环境。
3. 激活环境后再安装和运行，始终用 `python -m pip`，并用 `sys.executable` 验证解释器。
4. Jupyter 看内核，VS Code 看解释器；选错这两者，装再多包也没用。
5. `if __name__ == "__main__":` 让脚本既能直接运行，又能被安全导入。

## 练习

### 练习 1｜建立并验证 genomicpy 环境

在终端中创建名为 `genomicpy` 的 conda 环境，指定 Python 3.11；激活后输出 Python 版本和解释器的绝对路径（absolute path）；退出后列出所有环境。若你使用 venv，也写出等价步骤。

<details class="answer"><summary>参考答案</summary>

```bash
conda create -n genomicpy python=3.11 -y
conda activate genomicpy
python --version
python -c "import sys; print(sys.executable)"
conda deactivate
conda env list
```

路径中应同时出现 `envs` 和 `genomicpy`，版本应为 3.11.x。PowerShell 若无法激活，执行 `conda init powershell` 后重开终端。

venv 的等价做法：

| 平台 | 创建并激活 |
| --- | --- |
| Windows PowerShell | `py -3.11 -m venv .venv`，然后 `.\.venv\Scripts\Activate.ps1` |
| macOS / Linux | `python3.11 -m venv .venv`，然后 `source .venv/bin/activate` |

退出都用 `deactivate`；激活后用 `python -c "import sys; print(sys.executable)"` 确认路径。

</details>

### 练习 2｜安装依赖并导出 requirements.txt

在 `genomicpy` 中安装 numpy、pandas、biopython、pysam，打印它们的版本；把环境导出为 `requirements.txt`，并说明为什么 torch 可以稍后再装。给出恢复环境的命令。

<details class="answer"><summary>参考答案</summary>

```bash
python -m pip install --upgrade pip
python -m pip install numpy pandas biopython pysam
python -c "import numpy, pandas, Bio, pysam; print(numpy.__version__, pandas.__version__, Bio.__version__, pysam.__version__)"
```

导出并恢复（按平台选择导出命令）：

```bash
# Windows PowerShell
python -m pip freeze | Out-File -Encoding utf8 requirements.txt
# macOS / Linux
python -m pip freeze > requirements.txt

# 换机器后，在已激活的环境里恢复
python -m pip install -r requirements.txt
```

torch 体积大、且只有第 V 篇需要，所以单独安装：`python -m pip install torch`。若 `import` 报错，先执行 `python -c "import sys; print(sys.executable)"`，确认自己在 `genomicpy` 里。

</details>

### 练习 3｜写一个可导入的 GC 脚本

新建 `gc_report.py`，用 `main()` 计算小写序列 `atgcgtacgtagctagctagctagctagct` 的长度和 GC 含量，并加上 `if __name__ == "__main__":`。先直接运行，再执行 `python -c "import gc_report; print('imported')"`（macOS/Linux 用 `python3`），确认导入时不会打印长度和 GC。

<details class="answer"><summary>参考答案</summary>

```python
def gc_content(sequence: str) -> float:
    sequence = sequence.upper()
    gc = sequence.count("G") + sequence.count("C")
    return gc / len(sequence)


def main() -> None:
    sequence = "atgcgtacgtagctagctagctagctagct"
    print(f"长度：{len(sequence)} bp")
    print(f"GC 含量：{gc_content(sequence):.2%}")


if __name__ == "__main__":
    main()
```

输出：

```text
长度：30 bp
GC 含量：50.00%
```

保存后运行 `python gc_report.py`（Windows PowerShell）或 `python3 gc_report.py`（macOS/Linux），应输出：

```text
长度：30 bp
GC 含量：50.00%
```

导入测试只输出 `imported`。如果 `gc_content` 里忘了 `upper()`，GC 会算成 0.00%，这是 soft-masked 序列常见的坑。

</details>

---

# 第 2 章　Python 的基本世界观

## 2.1 从第一条 Python 代码开始

```python
print("Hello, genome!")
```

输出：

```text
Hello, genome!
```

```python
"Hello, genome!"
```

输出：

```text
'Hello, genome!'
```

```python
print(1+2)
```

输出：

```text
3
```

但是在 .py 脚本中：1+2一般不会显示任何东西，需要print(1 + 2)
这是 Notebook 和脚本之间一个很基础但很重要的区别。

### Python 的赋值

```python
gene = "TP53"
```

### Python 变量不需要提前声明类型

```python
gene = "TP53"
type(gene)
```

输出：

```text
<class 'str'>
```

```python
length = 19149
type(length)
```

输出：

```text
<class 'int'>
```

Python 和 R 一样，属于动态类型语言。

你不需要像 C/C++ 那样：

```text
int length = 19149;
```

也不需要：

```text
int length
```

## 2.2 数字与最基础的 5 个类型

| Python  | 含义  | R 中大致对应           |
| ------- | --- | ----------------- |
| `int`   | 整数  | integer / numeric |
| `float` | 浮点数 | numeric           |
| `str`   | 字符串 | character         |
| `bool`  | 布尔值 | logical           |
| `None`  | 没有值 | NA / NULL，但不完全相同  |

### int：整数

```python
chr_num = 17
gene_lenth = 19149
read_length = 150

type(read_length)
```

输出：

```text
<class 'int'>
```

### float：小数

```python
gc_content = 0.417
coverage = 32.5

type(gc_content)
```

输出：

```text
<class 'float'>
```

### int 和 float 的运算

```python
10+5
```

输出：

```text
15
```

/永远是普通除法

```python
10/5
```

输出：

```text
2.0
```

//整除

```python
10//5
```

输出：

```text
2
```

```python
11//5
```

输出：

```text
2
```

### %：取余数

```python
11 % 5
```

输出：

```text
1
```

```python
length = 1002
length % 3
```

输出：

```text
0
```

结果为0，说明可以完整分成codon

```python
length = 999
length % 3 == 0
```

输出：

```text
True
```

### ：乘方

```python
2 ** 3
```

输出：

```text
8
```

## 2.3 字符串、引号与类型转换

```python
gene = "TP53"
sequence = "ATGCGTACGT"
chromosome = "chr17"

type(sequence)
```

输出：

```text
<class 'str'>
```

### 单引号和双引号

python中单引号和双引号基本一样，建议初期统一使用"TP53"，视觉上比较清晰。

```python
gene = "TP53"
gene = 'TP53'
```

### 字符串和数字完全不同

```python
x = "100"
type(x)
```

输出：

```text
<class 'str'>
```

```python
x = 100
type(x)
```

输出：

```text
<class 'int'>
```

```python
"100" + "200"
```

输出：

```text
'100200'
```

```python
100 + 200
```

输出：

```text
300
```

### 类型转换

```python
x = "100"
x = int(x)
type(x)
```

输出：

```text
<class 'int'>
```

```python
int("100")
```

输出：

```text
100
```

```python
float("0.25")
```

输出：

```text
0.25
```

```python
str(100)
```

输出：

```text
'100'
```

```python
coverage = "32.5"
coverage = float(coverage)
print(coverage)
```

输出：

```text
32.5
```

## 2.4 布尔值、比较与 None

必须严格要求大小写

```python
True
False
```

输出：

```text
False
```

### 比较运算

```python
gc = 0.61
gc > 0.5
```

输出：

```text
True
```

常用：

> \
< \
>= \
<= \
== \
!=

### and、or、not

R：\
& | !

Python 常见：\
and \
or \
not

```python
gc = 0.55
length = 1500
```

```python
gc > 0.5 and length > 1000
```

输出：

```text
True
```

```python
gene == "TP53" or gene == "BRCA1"
```

输出：

```text
True
```

### None

Python 有一个特殊值：\
None

```python
gene_name = None
type(gene_name)
```

输出：

```text
<class 'NoneType'>
```

Python 的 None 常用于表示“暂无结果”或“缺失对象”。

### 如何检查 None

```python
gene_name is None
```

输出：

```text
True
```

虽然有些情况下gene_name == None也能运行，但 Python 社区推荐：

## 2.5 一个非常重要的思想：对象

```python
gene = "TP53"
```

传统入门教材经常说：

创建一个叫 gene 的盒子，把 TP53 放进去。

这个模型初期勉强能用，但很快会误导你。

更准确的理解是：

gene ───────→ "TP53"


也就是说：

· "TP53" 是一个对象

· gene 是一个名字

· gene 指向 "TP53"

再比如：

### 为什么这个概念重要？

因为你可以

```python
x = 100
y = x
```

此时可以理解为：

x ──→ 100 \
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; ↑ \
y ─────┘

```python
x == y
```

输出：

```text
True
```

现在看起来没什么特别

但到了list:

```python
a = [1,2,3]
b = a
```

事情就会非常有意思。
我们下一章/之后讲 list 时会发现：

```python
b.append(4)
a
```

输出：

```text
[1, 2, 3, 4]
```

a竟然也会变成：[1, 2, 3, 4]

所以现在先埋下一个概念：

&nbsp;&nbsp;&nbsp;&nbsp;  Python 中变量更准确地说是“名字绑定到对象”。

这个观念以后特别重要。

## 2.6 命名、注释与代码风格

```python
gene = "TP53"
Gene = "EGFR"
gene is Gene
```

输出：

```text
False
```

### Python 变量命名

推荐：

gene_name \
read_length \
gc_content \
sample_id


这种风格叫：

snake_case


Python 通常推荐这种命名方式。

### 不建议这样命名

例如：

`x = 100` \
`y = 0.5` \
`z = "TP53"`


临时计算可以。

但科研代码最好：

`read_length = 100` \
`gc_content = 0.5` \
`gene_name = "TP53"`


三个月之后你会感谢自己。

### 不要覆盖 Python 内置函数

比如这些名字尽量别当变量：

list \
str \
int \
sum \
min \
max \
type


例如：

`sum = 100`


技术上可以。

但是之后：

`sum([1, 2, 3])`


就可能出问题，因为你把 Python 自己的 sum() 覆盖了。

推荐：

`total = 100`

### 注释

```python
# This is a comment

# TP53 is located on chromosome 17
gene = "TP53"
chromosome = "chr17"
```

### Python 不需要分号

R：

`x <- 10` \
`y <- 20`


Python：

`x = 10` \
`y = 20`


通常不写：

`x = 10;`


虽然 Python 某些情况下允许，但不推荐。

## 2.7 第一个 genomics 示例与 f-string

假设我们有一个 genomic region：

```python
gene = "TP53"
chrom = "chr17"
start = 7661779
end = 7687550
strand = "-"
```

计算长度

```python
length = end - start  + 1
print(length)
```

输出：

```text
25772
```

### f-string：现代 Python 非常推荐

```python
gene = "TP53"
length = 25772
```

```python
print(f"{gene} length is {length} bp")
```

输出：

```text
TP53 length is 25772 bp
```

这种写法叫：

    f-string

以后科研脚本中会非常常用。

```python
sample = "sample01"
reads = 1234567

print(f"{sample}: {reads} reads")
```

输出：

```text
sample01: 1234567 reads
```

比下面的代码优雅

```python
print(sample + ": " + str(reads) + " reads")
```

输出：

```text
sample01: 1234567 reads
```

### 一个你以后会频繁用的工具：type()

任何时候不知道对象是什么类型：\
`type(...)`

```python
seq = "ATGC"
type(seq)
```

输出：

```text
<class 'str'>
```

```python
length = 100
type(length)
```

输出：

```text
<class 'int'>
```

```python
gc = 0.5
type(gc)
```

输出：

```text
<class 'float'>
```

```python
is_valid = True
type(is_valid)
```

输出：

```text
<class 'bool'>
```

### 另一个很好用的工具：len()

```python
seq = "ATGCGT"
len(seq)
```

输出：

```text
6
```

## 2.8 第一段真正的 DNA Python

```python
seq = "ATGCGCGTAA"

length = len(seq)

a_count = seq.count("A")
c_count = seq.count("C")
g_count = seq.count("G")
t_count = seq.count("T")

gc_content = (g_count + c_count) / length
```

```python
print(f"Sequence length: {length}")
print(f"A: {a_count}")
print(f"C: {c_count}")
print(f"G: {g_count}")
print(f"T: {t_count}")
print(f"GC content: {gc_content}")
```

输出：

```text
Sequence length: 10
A: 3
C: 2
G: 3
T: 2
GC content: 0.5
```

### 让 GC content 显示为百分比

```python
gc_content = 0.6
print(f"GC content: {gc_content:.2%}")
```

输出：

```text
GC content: 60.00%
```

这里，:.2%表示百分比形式，保留两位小数。

## 2.9 R → Python 对照与本章要点

| 目的   | R                        | Python     |
| ---- | ------------------------ | ---------- |
| 赋值   | `x <- 10`                | `x = 10`   |
| 打印   | `print(x)`               | `print(x)` |
| 字符串  | `"TP53"`                 | `"TP53"`   |
| 布尔   | `TRUE`                   | `True`     |
| 判断相等 | `x == 10`                | `x == 10`  |
| 不等于  | `x != 10`                | `x != 10`  |
| 幂    | `2^3`                    | `2**3`     |
| 字符长度 | `nchar(x)`               | `len(x)`   |
| 类型   | `class(x)` / `typeof(x)` | `type(x)`  |
| 缺失/空 | `NA`, `NULL`             | `None`     |

### 这一章最重要的 8 个知识点

你今天最好真正记住的是：

1. Python 用：

`=`


赋值。

2. 常见类型：

`int` \
`float` \
`str` \
`bool` \
`None`


3. 类型检查：

`type()`


4. 字符串长度：

`len()`


5. 相等判断：

`==`


6. 普通除法：

`/`


7. 取余：

`%`


8. Python 变量更准确地理解成：

`name → object`


最后这一条短期看不重要，但后面会越来越重要。

## 练习

### 练习 1｜变量
定义下面几个变量：

gene: BRCA1 \
chromosome: chr17 \
start: 43044295 \
end: 43170245 \
strand: -


然后分别用：

type()


检查类型。

```python
gene = "BRCA1"
chromosome = "chr17"
start = 43044295
end = 43170245
```

---

# 第 3 章　String 与 DNA 序列

## 3.1 String 与 0-based indexing

学完以后，你应该能熟练理解并使用：

```python
seq = "ATGCGTACGT"

seq[0]
seq[-1]
seq[2:6]
seq[::-1]

len(seq)

seq.count("G")
seq.find("CG")
seq.replace("T", "U")
seq.upper()
seq.lower()

"GC" in seq
```

输出：

```text
True
```

并且能够自己完成：

nucleotide counting

transcription

reverse sequence

reverse complement

motif searching

GC content

### String 到底是什么？

Python 中：

`seq = "ATGCGTACGT"`


seq 是一个：

`str`


检查：

`type(seq)`


得到：

`str`


你可以暂时把 string 理解成：

一串有顺序的字符。

例如：

`A T G C G T A C G T`


它们有明确顺序，因此 Python 可以通过“位置”访问其中每一个字符。

这就是：

&nbsp;&nbsp;&nbsp; indexing

### Python 最重要的规则：从 0 开始

这是 R 用户必须尽快形成肌肉记忆的地方。

假设：

```python
seq = "ATGCGT"
```

字符位置是：

```python
字符:      A   T   G   C   G   T

Python:    0   1   2   3   4   5
```

所以：

```python
seq[0]
```

输出：

```text
'A'
```

```python
seq[1]
```

输出：

```text
'T'
```

### R 与 Python indexing 对照

假设：

ATGCGT


R 的思维：

1 2 3 4 5 6


Python：

0 1 2 3 4 5


所以：


| 想取的位置 | R 思维 | Python |
| ----- | ---: | -----: |
| 第1个   |    1 |      0 |
| 第2个   |    2 |      1 |
| 第3个   |    3 |      2 |
| 第6个   |    6 |      5 |


以后凡是看到：

`seq[i]`


请先在脑中提醒自己：

&nbsp;&nbsp;&nbsp;&nbsp; i 是 Python index，不是人类习惯的第 i 个。

### 从末尾开始取：负数 indexing

-1表示最后一个字符

```python
seq = "ATGCGT"
seq[-1]
```

输出：

```text
'T'
```

```python
seq[-2]
```

输出：

```text
'G'
```

位置可以想象成

```python
字符:       A   T   G   C   G   T

正向:       0   1   2   3   4   5
反向:      -6  -5  -4  -3  -2  -1
```

这个在序列处理中非常好用。

比如判断末尾是不是 stop codon：

```python
seq[-3:]
```

输出：

```text
'CGT'
```

## 3.2 Slicing：一次取一段序列

Python slice：

&nbsp;&nbsp; [start:end]

包含 start，不包含 end

即左开右闭：

&nbsp;&nbsp; [start, end)

```python
seq = "ATGCGTACGT"
seq[2:6]
```

输出：

```text
'GCGT'
```

### 为什么 Python 要这么设计？

一开始 R 用户通常觉得“不包含末端很奇怪”。

但其实很有逻辑。

例如：

```python
seq[2:6]
```

输出：

```text
'GCGT'
```

长度正好：

```python
6 - 2
```

输出：

```text
4
```

```python
len(seq[2:6])
```

输出：

```text
4
```

这让很多序列和坐标计算非常方便。

### slicing 的生信意义非常大

以后你会频繁写：

`seq[start:end]`

比如提取 genomic region、read 的一部分、k-mer 等。

而且一个特别重要的联系是：

&nbsp;&nbsp;&nbsp;&nbsp; Python slicing 的 [start:end) 思维，与 BED 文件常用的 0-based half-open coordinate 非常接近。

所以学会 Python slice 后，以后理解 BED 坐标体系其实会自然很多。

### slice 可以省略 start

```python
seq = "ATGCGTACGT"
seq[:3]
```

输出：

```text
'ATG'
```

这对于 codon 很直观：

```python
start_codon = seq[:3]
print(start_codon)
```

输出：

```text
ATG
```

### slice 可以省略 end

```python
seq = "ATGCGT"
seq[3:]
```

输出：

```text
'CGT'
```

### 取最后三个字符

```python
seq = "ATGAAATGA"
seq[-3:]
```

输出：

```text
'TGA'
```

```python
stop_codon = seq[-3:]
print(stop_codon)
```

输出：

```text
TGA
```

### slice 还有第三个参数：step

完整形式：

`seq[start:end:step]`

例如：

`seq[::2]`


表示：

&nbsp;&nbsp;&nbsp;&nbsp;每隔一个字符取一个。

```python
seq = "ATGCGT"
seq[::2]
```

输出：

```text
'AGG'
```

### 一个非常经典的写法：反转字符串

```python
seq = "ATGCGT"
seq[::-1]
```

输出：

```text
'TGCGTA'
```

## 3.3 String 是 immutable 的

```python
seq = "ATGC"
seq[0] = "G"
```

报错：

```text
TypeError: 'str' object does not support item assignment  (第 2 行)
```

python的str是immutable的，创建之后不能直接修改其中某一个位置。

### 为什么不能修改？

字符串对象：

"ATGC"


创建以后本身不能被原地修改。

所以：

`seq[0] = "G"`


不允许。

如果你想得到：

GTGC


需要创建一个新的字符串。

```python
seq = "G" + seq[1:]
print(seq)
```

输出：

```text
GTGC
```

### 这和 第 2 章 的对象概念连起来了

之前我们说：

```python
seq = "ATGC"
```

可以理解为：

```python
seq ─────→ "ATGC"
```

执行：

```python
seq = "GTGC"
```

之后：

```python
seq ─────→ "GTGC"
```

`seq` 改变了它绑定的对象。

不是原来的 `"ATGC"` 被修改了。

这个概念以后理解 list 的 mutable 行为会非常关键

## 3.4 拼接、重复、长度与计数

```python
seq1 = "ATGC"
seq2 = "GGTA"

seq = seq1 + seq2
print(seq)
```

输出：

```text
ATGCGGTA
```

### 字符串重复

```python
"AT" * 3
```

输出：

```text
'ATATAT'
```

```python
"N" * 10
```

输出：

```text
'NNNNNNNNNN'
```

这在生成 padding 或 mock sequence 时偶尔很好用

### len()：序列长度

```python
seq = "ATGCGT"
len(seq)
```

输出：

```text
6
```

### .count()：统计字符出现次数

```python
seq = "ATGCGCGTAA"
print(seq.count("A"))
print(seq.count("GC"))
```

输出：

```text
3
2
```

### 第一个 Rosalind 风格程序：碱基计数

```python
seq = "ATGCGCGTAA"

a = seq.count("A")
c = seq.count("C")
g = seq.count("G")
t = seq.count("T")

print(a, c, g, t)
```

输出：

```text
3 2 3 2
```

注意：

`print(a, c, g, t)`


默认会用空格隔开多个对象。

## 3.5 常用字符串方法

```python
seq = "atGcGTaa"

seq = seq.upper()
print(seq)
```

输出：

```text
ATGCGTAA
```

```python
seq = "atGcGTaa"

seq = seq.lower()
print(seq)
```

输出：

```text
atgcgtaa
```

### .replace()：字符串替换

一个非常直接的生信应用：

DNA → RNA transcription

```python
dna = "ATGCGT"

rna = dna.replace("T","U")
print(rna)
```

输出：

```text
AUGCGU
```

### 注意 .replace() 不会修改原字符串

```python
dna = "ATGCGT"

dna.replace("T", "U")

print(dna)
```

输出：

```text
ATGCGT
```

### in：判断 motif 是否存在

```python
seq = "ATGCGTACGT"
"CGT" in seq
```

输出：

```text
True
```

```python
"AAA" in seq
```

输出：

```text
False
```

### not in

判断 sequence 是否没有 ambiguous base N。

```python
seq = "ATGCGT"
"N" not in seq
```

输出：

```text
True
```

实际数据 QC 时非常实用。

## 3.6 查找 motif：find、index 与 startswith

```python
seq = "ATGCGTACGT"
seq.find("CGT")
```

输出：

```text
3
```

注意返回的是：

Python 的 0-based index。

即第一个 "CGT" 从 index 3 开始。

### 找不到时会返回 -1

```python
seq.find("AAA")
```

输出：

```text
-1
```

```python
position = seq.find("AAA")

if position == -1:
    print("Motif not found")
```

输出：

```text
Motif not found
```

### .index() 和 .find() 很像

```python
seq.index("CGT")
```

输出：

```text
3
```

区别在于：

如果找不到：

`seq.find("AAA")`返回-1，

而

`seq.index("AAA")`会报错

```python
seq.index("AAA")
```

报错：

```text
ValueError: substring not found  (第 1 行)
```

所以对于探索性代码使用find()

### .startswith() 与 .endswith()

```python
seq = "ATGCGTAA"

seq.startswith("ATG")
```

输出：

```text
True
```

```python
seq.endswith("TAA")
```

输出：

```text
True
```

## 3.7 strip 与特殊字符

```python
seq = "ATGCGT\n"
```

```python
len(seq)
```

输出：

```text
7
```

```python
seq = seq.strip()
print(seq)
len(seq)
```

输出：

```text
ATGCGT
6
```

以后读 FASTA / FASTQ 文件时，.strip() 会频繁出现。

### 特殊字符：\n 与 \t

```python
print("ATGC\nGGTA")
```

输出：

```text
ATGC
GGTA
```

```python
print("gene\tlength")
```

输出：

```text
gene	length
```

## 3.8 GC content 与空序列

```python
seq = "ATGCGCGTAA"

gc_count = seq.count("G") + seq.count("C")

gc_content = gc_count / len(seq)
print(f"GC content: {gc_content:.2%}")
```

输出：

```text
GC content: 50.00%
```

### 注意空序列问题

```python
seq = ""
len(seq)
```

输出：

```text
0
```

如果计算：

`gc_count / len(seq)`


会发生：

`ZeroDivisionError`


以后写科研级函数时就需要处理这种情况。

不过等我们学到 function + if 后再正式解决。

## 3.9 Reverse complement

reverse sequence

```python
seq = "ATGC"
seq[::-1]
```

输出：

```text
'CGTA'
```

reverse complement

GCAT

陷阱：

### 怎么计算 complement？

```python
seq = "ATGC"
seq[::-1].replace("A", "T").replace("T", "A").replace("G", "C").replace("C", "G")
```

输出：

```text
'GGAA'
```

错在哪里？

### 一个非常值得理解的字符串陷阱

```python
seq = "AT"
seq[::-1].replace("A", "T").replace("T", "A")
```

输出：

```text
'AA'
```

### 方法一：用 translate()

```python
table = str.maketrans("ATCG","TAGC")

seq = "ATGC"

complement = seq.translate(table)

print(complement)
print(complement[::-1])
```

输出：

```text
TACG
GCAT
```

### 为什么这里先给你 translate()？

虽然这个方法稍微超前一点，但它非常适合：

字符到字符的一一映射。

所以它比连续 .replace() 更安全、更清晰。

以后我们还会用 dictionary 写一次 reverse complement，届时你会更理解其内部逻辑。

### Reverse complement 推荐写法

```python
seq = "AAAACCCGGT"

table = str.maketrans("ACGT", "TGCA")

revcomp = seq.translate(table)[::-1]

print(revcomp)
```

输出：

```text
ACCGGGTTTT
```

## 3.10 序列清洗与 method chaining

```python
seq = seq.upper()
table = str.maketrans("ACGT", "TGCA")
revcomp = seq.translate(table)[::-1]
```

### 一个很实用的 sequence cleaning

实际序列可能有空格或换行：

```python
seq = " ATGCGT\n"
seq = seq.strip().upper()
```

意思就是：

去掉头尾空白和换行

转成大写

以后从文本文件读取序列时，你会大量看到这种 chaining。

### Method chaining

`seq.strip().upper()`叫做 method chaining。

因为：

`seq.strip()`


返回一个 string。

string 又可以继续：

`.upper()`


所以：

`seq.strip().upper()`


非常自然。

例如：

```python
dna = "atgc\n"

rna = dna.strip().upper().replace("T","U")

print(rna)
```

输出：

```text
AUGC
```

## 3.11 R → Python：函数与方法的差异

R 中很多字符串操作：

`str_replace(...)`
`str_detect(...)`


Python 原生 string 则大量使用：

`seq.replace(...)`
`motif in seq`

### 一个重要思维差异：函数 vs 方法

Python：

`len(seq)`


这是：

`function`

而：

`seq.upper()`


这是：

`method`

看语法区别：

function:

`function(object)`


例如：

`len(seq)`


method：

`object.method()`


例如：

`seq.upper()`


后面你会大量遇到这种模式：

`df.head()`
`array.mean()`
`path.exists()`


理解“对象的方法”是 Python 面向对象语法的第一步。

### 为什么是 len(seq) 而不是 seq.len()？

这是 Python 自己的设计。

你不需要现在纠结为什么。

先熟悉：

`len(seq)`


但：

`seq.upper()`
`seq.count("A")`
`seq.replace("T", "U")`


这些是字符串自己的 method。

## 3.12 f-string 与合法碱基校验

```python
seq = "ATGCGT"

print(f"Sequence: {seq}")
print(f"Length: {len(seq)}")

print(f"GC count: {seq.count('G') + seq.count('C')}")
```

输出：

```text
Sequence: ATGCGT
Length: 6
GC count: 3
```

所以科研代码推荐：

```python
gc_count = seq.count("G") + seq.count("C")
gc_content = gc_count / len(seq)

print(f"GC content: {gc_content:.2%}")
```

输出：

```text
GC content: 50.00%
```

### 判断 DNA 是否只含合法碱基

```python
seq = "ATGCGT"
"A" in seq
```

输出：

```text
True
```

下一章学：

for


后我们就能自己检查每个 base。

再之后学：

set


会得到非常漂亮的写法：

```python
set(seq) <= {"A", "C", "G", "T"}
```

输出：

```text
True
```

## 3.13 三个 Rosalind 小练习

给定：

```python
seq = "AGCTTTTCATTCTGACTGCAACGGGCAATATGTCTCTGTGTGGATTAAAAAAAGAGTGTCTGATAGCAGC"
```

要求输出：

A C G T


数量。

```python
seq = "AGCTTTTCATTCTGACTGCAACGGGCAATATGTCTCTGTGTGGATTAAAAAAAGAGTGTCTGATAGCAGC"

a = seq.count("A")
c = seq.count("C")
g = seq.count("G")
t = seq.count("T")

print(a, c, g, t)
```

输出：

```text
20 12 17 21
```

### Rosalind 题 2：Transcription

```python
dna = "GATGGAACTTGACTACGTAAATT"
```

```python
dna = "GATGGAACTTGACTACGTAAATT"

rna = dna.replace("T","U")
print(rna)
```

输出：

```text
GAUGGAACUUGACUACGUAAAUU
```

### Rosalind 题 3：Reverse complement

```python
dna = "AAAACCCGGT"
```

```python
dna = "AAAACCCGGT"

table = str.maketrans("ACGT","TGCA")

rev_comp = dna.translate(table)[::-1]

print(rev_comp)
```

输出：

```text
ACCGGGTTTT
```

```python
dna = "AAAACCCGGT"

rev = dna[::-1]
rev

rev_comp = rev.replace("A","t").replace("T","A").replace("t","T")
rev_comp = rev_comp.replace("C","g").replace("G","C").replace("g","G")

rev_comp
```

输出：

```text
'ACCGGGTTTT'
```

## 3.14 Motif、k-mer 与 de Bruijn 伏笔

```python
seq = "GATATATGCATATACTT"
motif = "ATAT"

seq.find(motif) + 1
```

输出：

```text
2
```

### 但是 .find() 只能直接找到第一处

里面其实出现不止一次。

`.find()：`

`seq.find(motif)`


只会告诉你第一处。

如果我们要找：

所有 motif positions

就需要：

`for`


所以这正好是下一章要解决的问题。

### slicing 和 k-mer 的关系

```python
seq = "ATGCGT"

# k = 3

print(seq[0:3])
print(seq[1:4])
print(seq[2:5])
print(seq[3:6])

# seq[i:i+k]
```

输出：

```text
ATG
TGC
GCG
CGT
```

以后 genome assembly 中的核心操作：

```python
kmer = seq[i:i+k]
```

### 再看 de Bruijn graph 的一个伏笔

比如

```python
kmer = "ATGC"
```

prefix：

```python
kmer[:-1]
```

输出：

```text
'ATG'
```

suffix：

```python
kmer[1:]
```

输出：

```text
'TGC'
```

于是一个 k-mer：

`ATGC`


可以形成一条 edge：

`ATG → TGC`


这就是 de Bruijn graph 的最基本结构。

所以今天的：

`[:-1]`
`[1:]`


以后会直接出现在 genome assembly 代码里。

### 请特别记住几个 slice

```python
sqe = "ATGCGT"
```

第一个字符

```python
seq[0]
```

输出：

```text
'A'
```

最后一个字符

```python
seq[-1]
```

输出：

```text
'T'
```

前三个

```python
seq[:3]
```

输出：

```text
'ATG'
```

后三个

```python
seq[-3:]
```

输出：

```text
'CGT'
```

去掉第一个

```python
seq[1:]
```

输出：

```text
'TGCGT'
```

去掉最后一个

```python
seq[:-1]
```

输出：

```text
'ATGCG'
```

反转

```python
seq[::-1]
```

输出：

```text
'TGCGTA'
```

## 3.15 五个常见错误

```python
seq[1] # 是第二个
```

输出：

```text
'T'
```

### 常见错误 2：以为 slice 包含终点

```python
seq[2:5] # 是第2个到第4个
```

输出：

```text
'GCG'
```

### 常见错误 3：直接修改字符串

```python
seq[0] = "A" # 不改变seq
```

报错：

```text
TypeError: 'str' object does not support item assignment  (第 1 行)
```

### 常见错误 4：忘记保存方法返回值

```python
seq = "atgc"

seq.upper()
print(seq)

seq = seq.upper()
print(seq)
```

输出：

```text
atgc
ATGC
```

### 常见错误 5：文件中的换行符

```python
seq.strip()
```

输出：

```text
'ATGC'
```

## 3.16 速查表

| 操作         | Python                  |
| ---------- | ----------------------- |
| 长度         | `len(seq)`              |
| 第一个字符      | `seq[0]`                |
| 最后一个字符     | `seq[-1]`               |
| 前3个        | `seq[:3]`               |
| 后3个        | `seq[-3:]`              |
| 子序列        | `seq[2:6]`              |
| 反转         | `seq[::-1]`             |
| 大写         | `seq.upper()`           |
| 小写         | `seq.lower()`           |
| 数 A        | `seq.count("A")`        |
| DNA→RNA    | `seq.replace("T", "U")` |
| motif 是否存在 | `"ATG" in seq`          |
| motif 第一位置 | `seq.find("ATG")`       |
| 去空白换行      | `seq.strip()`           |
| 是否以 ATG 开头 | `seq.startswith("ATG")` |
| 是否以 TAA 结尾 | `seq.endswith("TAA")`   |

## 3.17 Challenge：用 slicing 理解 codon

给定：

`cds = "ATGGCCATTGTAATGGGCCGCTGAAAGGGTGCCCGATAG"`


请取出：

第一个 codon \
第二个 codon \
最后一个 codon

```python
cds = "ATGGCCATTGTAATGGGCCGCTGAAAGGGTGCCCGATAG"

print(cds[0:3])
print(cds[3:6])
print(cds[-3:])
```

输出：

```text
ATG
GCC
TAG
```

## 3.18 Genome assembly 预热题

给定：

`kmer = "ATGCG"`


请分别得到：

`prefix = ATGC` \
`suffix = TGCG`

```python
kmer = "ATGCG"

prefix = kmer[:-1]
suffix = kmer[1:]

print(prefix)
print(suffix)
```

输出：

```text
ATGC
TGCG
```

如果这一题你能非常自然地写出来，那么以后看到：

`graph[kmer[:-1]].append(kmer[1:])`


就不会觉得神秘。

## 练习

这次建议你真正动手写。

### 练习 1｜Indexing

`seq = "ATGCCGTAGC"`


请分别得到：

第一个碱基 \
第三个碱基 \
最后一个碱基 \
倒数第二个碱基

```python
seq = "ATGCCGTAGC"

print(seq[0])
print(seq[2])
print(seq[-1])
print(seq[-2])
```

输出：

```text
A
G
C
G
```

### 练习 2｜Slicing

还是：

`seq = "ATGCCGTAGC"`


请提取：

前 3 个碱基 \
后 3 个碱基 \
index 2 到 index 6 之前 \
去掉第一个碱基 \
去掉最后一个碱基

```python
seq = "ATGCCGTAGC"

print(seq[:3])
print(seq[-3:])
print(seq[2:7])
print(seq[1:])
print(seq[:-1])
```

输出：

```text
ATG
AGC
GCCGT
TGCCGTAGC
ATGCCGTAG
```

### 练习 3｜Reverse

`seq = "ATGCCGTA"`


得到 reversed sequence。

```python
seq = "ATGCCGTA"
seq[::-1]
```

输出：

```text
'ATGCCGTA'
```

### 练习 4｜DNA → RNA

`dna = "ATGCGTACCTTAG"`

转为 RNA。


```python
dna = "ATGCGTACCTTAG"

dna.replace("T","U")
```

输出：

```text
'AUGCGUACCUUAG'
```

### 练习 5｜GC content

`seq = "ATGCGCGTAACCGT"`


输出：

Length: ... \
A: ... \
C: ... \
G: ... \
T: ... \
GC content: ...%

```python
seq = "ATGCGCGTAACCGT"

seq_len = len(seq)

a = seq.count("A")
c = seq.count("C")
g = seq.count("G")
T = seq.count("T")

gc_content = (c + g) / seq_len

print(f"Length: {seq_len}")
print(f"A: {a}")
print(f"C: {c}")
print(f"G: {g}")
print(f"T: {t}")
print(f"GC content: {gc_content:.2%}")
```

输出：

```text
Length: 14
A: 3
C: 4
G: 4
T: 21
GC content: 57.14%
```

### 64. Exercise 6：Reverse complement

给定：

`seq = "AGTCCTAG"`


请用：

`str.maketrans()` \
`translate()` \
`[::-1]`

得到 reverse complement。

```python
seq = "AGTCCTAG"

table = str.maketrans("ATCG","TAGC")

rev_comp = seq.translate(table)[::-1]

print(rev_comp)
```

输出：

```text
CTAGGACT
```

### 65. Exercise 7：motif

`seq = "AAGCTTAGCTAGCTA"` \
`motif = "GCTA"`


请回答：

motif 是否存在？

第一处 Python index 是多少？

第一处按 1-based position 是多少？

```python
seq = "AAGCTTAGCTAGCTA"
motif = "GCTA"
```

```python
motif in seq
```

输出：

```text
True
```

```python
seq.find(motif)
```

输出：

```text
7
```

```python
seq.find(motif) + 1
```

输出：

```text
8
```

---

# 第 4 章　List、Tuple 与可变对象

## 4.1 List：Python 中最常用的序列容器

### 1.1 创建和读取 list

```python
genes = ["TP53", "EGFR", "KRAS"]
print(genes)
```

输出：

```text
['TP53', 'EGFR', 'KRAS']
```

```python
type(genes)
```

输出：

```text
<class 'list'>
```

```python
len(genes)
```

输出：

```text
3
```

```python
print(genes[0])
print(genes[-1])
print(genes[1:3])
```

输出：

```text
TP53
KRAS
['EGFR', 'KRAS']
```

### 1.2 List 和 R vector 很像，但绝对不能画等号

对于 R 用户，很自然会先把：

```python
genes = ["TP53", "EGFR", "KRAS"]
```

理解成：

```python
genes <- c("TP53", "EGFR", "KRAS")
```

初期这样类比没有问题。

但 Python list 实际上更接近：

一个有顺序、可以修改、可以存放不同类型对象的通用容器。

例如：

```python
record = ["TP53", 19419, 0.52, True]

print(record)
```

输出：

```text
['TP53', 19419, 0.52, True]
```

可以同时存在一个 list 中。

**还有一个 R 用户一定要记住的差异**

```python
x = [1, 2, 3]
x*2
```

输出：

```text
[1, 2, 3, 1, 2, 3]
```

因为这里的 * 2 表示：

把 list 重复两次。

真正类似 R 向量化运算的是以后学习的 NumPy：

```python
import numpy as np

x = np.array([1, 2, 3])

x*2
```

输出：

```text
array([2, 4, 6])
```

才得到：

```python
[2, 4, 6]
```

所以以后看到：

```python
Python list ≠ R numeric vector
```

一定要有这个意识。

### 1.3 修改 list：append、extend、insert、remove、pop

它们本质上只有两类操作：

**往 list 中加入东西**，或者**从 list 中删除东西。**

最常用的是：

#### 1.3.1 append

```python
genes = ["TP53", "EGFR"]

genes.append("KRAS")

print(genes)
```

输出：

```text
['TP53', 'EGFR', 'KRAS']
```

#### 1.3.2 extend

```python
genes = ["TP53", "EGFR"]

genes.extend(["BRCA1", "MTC"])

print(genes)
```

输出：

```text
['TP53', 'EGFR', 'BRCA1', 'MTC']
```

#### 1.3.3 append 和 extend 区别

```python
genes = ["TP53", "EGFR"]

genes.append(["BRCA1", "MTC"])

print(genes)
```

输出：

```text
['TP53', 'EGFR', ['BRCA1', 'MTC']]
```

```python
genes = ["TP53", "EGFR"]

genes.extend(["BRCA1", "MTC"])

print(genes)
```

输出：

```text
['TP53', 'EGFR', 'BRCA1', 'MTC']
```

append相当于把整个list当成一个元素，extend才是加入两个元素。

这是初学 list 时最值得真正搞懂的区别之一。

#### 1.3.4 insert, remove, pop

insert在index=1插入BRCA1

```python
genes = ["TP53", "EGFR"]

genes.insert(1,"BRCA1")

print(genes)
```

输出：

```text
['TP53', 'BRCA1', 'EGFR']
```

remove去除

```python
genes = ["TP53", "EGFR"]

genes.remove("EGFR")

print(genes)
```

输出：

```text
['TP53']
```

pop：删除最后一个元素，还会把被删除的元素返回给你。

以后数据结构和算法里会再次遇到这种模式。

```python
genes = ["TP53", "EGFR"]

print(genes.pop())

print(genes)
```

输出：

```text
EGFR
['TP53']
```

### 1.4 List 是 mutable

因为seq是immutable，下方代码会报错

```python
seq = "ATGC"
seq[0] = "G"
```

报错：

```text
TypeError: 'str' object does not support item assignment  (第 2 行)
```

然而list却可以

```python
bases = ["A", "T", "C", "G"]

bases[0] = "G"

print(bases)
```

输出：

```text
['G', 'T', 'C', 'G']
```

所以 append()：

```python
genes.append("KRAS")
```

不是创建一个与原 list 无关的新 list。

它是在**原来的 list 对象上修改内容**。

这也解释了为什么很多 list method 的写法是：

```python
genes.append("KRAS")
```

而不是：

```python
genes = genes.append("KRAS")
```

事实上，后者会导致一个非常经典的错误：

```python
genes = ["TP53", "EGFR"]

genes = genes.append("KRAS")

print(genes)
```

输出：

```text
None
```

因为 append() 的主要工作是**原地修改 list**，并不返回修改后的 list。

这和 第 3 章：

```python
seq = seq.upper()
```

形成非常好的对照。

String：

```python
seq.upper()
```

输出：

```text
'ATGC'
```

创建新的 string。

List：

```python
genes.append(...)
```

修改原 list。

你现在应该开始真正理解：

&nbsp;&nbsp;&nbsp;mutable / immutable 不只是一个定义，它会直接改变我们写代码的方式。

## 4.2 Reference 与 Copy：为什么 b 改了，a 也会变？

这是本章最值得花时间理解的地方。

看下面:

```python
a = [1, 2, 3]

b = a
```

如果仍然把变量理解成“盒子”，很容易想象成：

```python
a = 一个盒子：[1, 2, 3]

b = 复制一个新盒子：[1, 2, 3]
```

但这不是实际发生的事情。

第 2 章 的模型现在终于真正派上用场：

```python
a ─────┐
       ↓
    [1, 2, 3]
       ↑
b ─────┘
```

也就是说：

```python
b = a
```

并没有复制 list。

它只是让：

```python
a
b
```

输出：

```text
[1, 2, 3]
```

两个名字指向**同一个 list 对象**。

所以：

```python
b.append(4)
```

修改的是那个共同的 list 对象。

现在：

```python
a
```

输出：

```text
[1, 2, 3, 4]
```

得到：

```python
[1, 2, 3, 4]
```

而：

```python
b
```

输出：

```text
[1, 2, 3, 4]
```

当然也是：

```python
[1, 2, 3, 4]
```

这不是 Python 偷偷“同步了两个变量”。

而是：

&nbsp;&nbsp;&nbsp;&nbsp;从头到尾实际上就只有一个 list。

### 如果你希望真正复制一个 list

```python
a = [1, 2, 3]

b = a.copy()

b.append(4)

print(b)
print(a)
```

输出：

```text
[1, 2, 3, 4]
[1, 2, 3]
```

也可以使用 slicing：

```python
b = a[:]

b.append(4)

print(b)
print(a)
```

输出：

```text
[1, 2, 3, 4]
[1, 2, 3]
```

初期使用a.copy()作为最明确的写法即可。

以后我们学 nested list 时，还会回来讨论：

```python
shallow copy
deep copy
```

### == 和 is 的区别

这里顺便认识一个以后 debug 很有用的概念。

```python
a = [1, 2, 3]
b = a

print(a == b)
print(a is b)
```

输出：

```text
True
True
```

```python
a = [1, 2, 3]
b = [1, 2, 3]

print(a == b)
print(a is b)
```

输出：

```text
True
False
```

因为它们是两个不同对象。

所以可以先记成：

```python
==    内容是否相等

is    是否就是同一个对象
```

这也解释了 第 2 章 为什么判断 None 推荐：

```python
x is None
```

输出：

```text
False
```

而不是：

```python
x == None
```

输出：

```text
array([False, False, False])
```

## 4.3 Tuple：一个不能修改的 sequence

```python
region = ("chr17", 7661779, 7687550)

type(region)
```

输出：

```text
<class 'tuple'>
```

```python
print(region[0])
print(region[-1])
print(region[1:3])
```

输出：

```text
chr17
7687550
(7661779, 7687550)
```

```python
region[0] = "chr1"
```

报错：

```text
TypeError: 'tuple' object does not support item assignment  (第 1 行)
```

会报错因为

```python
list   → mutable
tuple  → immutable
```

于是现在前三课的逻辑已经串起来了：

| 类型      | 有顺序 | 可 indexing | 可 slicing | mutable |
| ------- | --: | ---------: | --------: | ------: |
| `str`   |   ✓ |          ✓ |         ✓ |       ✗ |
| `list`  |   ✓ |          ✓ |         ✓ |       ✓ |
| `tuple` |   ✓ |          ✓ |         ✓ |       ✗ |

### 为什么 Python 需要 tuple？

你可能会问：

>已经有 list 了，为什么还需要 tuple？

因为有些数据在逻辑上就是：

> **一组固定结构、不希望随便改变的值**

例如 genomic interval：

```python
region = ("chr17", 1000, 2000)

position = ("chr1", 123456)
```

很多 Python package 也会返回 tuple。

更常见的是：

```python
chrom, start, end = region
```

这叫：

>tuple unpacking

```python
region = ("chr17", 1000, 2000)

chrom, start, end = region

print(chrom)
print(start)
print(end)
```

输出：

```text
chr17
1000
2000
```

这种写法以后你会频繁看到。

甚至：

`start, end = (100, 200)`


也很常见。

### 一个容易漏掉的小语法

空 tuple：

```python
()
```

两个元素：

```python
("chr1", 100)
```

输出：

```text
('chr1', 100)
```

但是只有一个元素时：

```python
("chr1")
```

输出：

```text
'chr1'
```

其实只是字符串。

真正的单元素 tuple 要写：

```python
("chr1",)
```

输出：

```text
('chr1',)
```

关键不是括号，而是逗号,

## 4.4 把 List 用到生物信息学中

现在我们已经可以开始保存“一批”生物信息学对象。

比如多个 reads：

```python
reads = [
    "ATGCGT",
    "ATCCGT",
    "GGGAAA"
]
```

或者多个 k-mer：

```python
kmers = [
    "ATG",
    "TGC",
    "GCG",
    "CGT"
]
```

访问第一个 k-mer：

```python
kmers[0]
```

输出：

```text
'ATG'
```

最后一个

```python
kmers[-1]
```

输出：

```text
'CGT'
```

增加一个：

```python
kmers.append("GTA")

kmers
```

输出：

```text
['ATG', 'TGC', 'GCG', 'CGT', 'GTA']
```

下一章只要加入：

`for`


我们就可以真正开始：

对每一条 read 做某件事


例如：

`for read in reads:` \
&nbsp;&nbsp;&nbsp;&nbsp;`...`


这就是后面 FASTA、FASTQ、k-mer counting 乃至 assembly 的基本程序结构。

### 一个 assembly 的提前联系

第 3 章 我们已经知道：

```python
kmer = "ATGCG"
```

那么：

```python
print(f"prefix = {kmer[:-1]}")
print(f"suffix = {kmer[1:]}")
```

输出：

```text
prefix = ATGC
suffix = TGCG
```

下一章学会 loop 后，就可以对每一个 k-mer 自动计算：

```python
prefix
suffix
```

再过几课学 dictionary 后：

```python
graph[prefix]
```

就会自然出现。

因此现在的知识链已经变成：

```python
String
  ↓
slice
  ↓
List of strings
  ↓
for loop
  ↓
Dictionary
  ↓
k-mer graph
  ↓
de Bruijn graph
```

这正是我们这套课程要走的方向，而不是学一堆互不相关的 Python 语法。

## 练习

### 练习 1｜List 基础

给定：

`genes = ["TP53", "EGFR", "KRAS", "BRCA1"]`


请写代码得到：

`第一个 gene` \
`最后一个 gene` \
`中间两个 gene` \
`gene 的数量`


然后加入：

`MYC`

```python
genes = ["TP53", "EGFR", "KRAS", "BRCA1"]

print(genes[0])
print(genes[-1])
print(genes[1:-1])
print(len(genes))

genes.append("MYC")

print(genes)
```

输出：

```text
TP53
BRCA1
['EGFR', 'KRAS']
4
['TP53', 'EGFR', 'KRAS', 'BRCA1', 'MYC']
```

### 练习 2｜append 还是 extend？

先不要运行，判断：

`genes = ["TP53", "EGFR"]`

`genes.append(["KRAS", "MYC"])`


结果应该是什么？

然后再判断：

`genes = ["TP53", "EGFR"]`

`genes.extend(["KRAS", "MYC"])`


结果又是什么？

你真正需要解释的是：

>为什么二者不同？

第一个结果是["TP53", "EGFR",["KRAS", "MYC"]] \
第二个结果是["TP53", "EGFR","KRAS", "MYC"] \
因为append是把参数作为一个元素添加到列表末尾

```python
genes = ["TP53", "EGFR"]

genes.append(["KRAS", "MYC"])

print(genes)
```

输出：

```text
['TP53', 'EGFR', ['KRAS', 'MYC']]
```

```python
genes = ["TP53", "EGFR"]

genes.extend(["KRAS", "MYC"])

print(genes)
```

输出：

```text
['TP53', 'EGFR', 'KRAS', 'MYC']
```

### 练习 3｜这一章最重要的一题

判断下面最终的 a 和 b：

`a = ["A", "C", "G"]`

`b = a`

`b.append("T")`


然后再改成：

`a = ["A", "C", "G"]`

`b = a.copy()`

`b.append("T")`


两种情况下分别会发生什么？

如果你能不用运行代码就解释清楚，说明 mutable / reference 已经基本理解了。

第一种情况：a和b都是["A", "C", "G", "T"] \
第二种情况，a不变，b是["A", "C", "G, "T"]

### 练习 4｜Genomic tuple

创建：

`region = ("chr7", 55019017, 55211628)`


然后使用 unpacking：

`chrom, start, end = region`


计算：

`length = end - start`


这里不要自动加 +1。

先回答：

>为什么仅仅看到 start/end，我们还不能确定应该用 end - start 还是 end - start + 1？

这个问题考的是 genomic coordinate convention，而不是 Python。

```python
region = ("chr7", 55019017, 55211628)

chrom, start, end = region

length = end - start

print(length)
```

输出：

```text
192611
```

end-start之后是否加1，取决于是否0-based position

### 第 4 章 最终只需要留下四个心智模型

```python
1. list 是 ordered + mutable

2. tuple 是 ordered + immutable

3. b = a 不等于 copy
   对 mutable object 来说尤其重要

4. Python：
   name → object
```

特别是下面这一组对照，我希望到这里你已经能真正理解，而不是死记：

```python
# immutable string
seq = "atgc"
seq = seq.upper()
```

和：

```python
# mutable list
genes = ["TP53", "EGFR"]
genes.append("KRAS")
```

**为什么一个通常需要重新赋值，而另一个直接修改原对象。**

---

# 第 5 章　Dictionary、Set 与高效查找

## 5.1 Dictionary：用 key 找 value

### 1.1 创建 dictionary 与读取数据

#### **Dictionary 用来保存 `key: value` 对应关系。**

例如保存 gene 和 chromosome：

```python
gene_chrom = {
    "TP53": "chr17",
    "EGFR": "chr7",
    "KRAS": "chr12"
}

print(gene_chrom)

type(gene_chrom)
```

输出：

```text
{'TP53': 'chr17', 'EGFR': 'chr7', 'KRAS': 'chr12'}
<class 'dict'>
```

#### 通过 dict[key] 可以根据 key 取得对应的 value。

```python
gene_chrom = {
    "TP53": "chr17",
    "EGFR": "chr7",
    "KRAS": "chr12"
}

gene_chrom["TP53"]
```

输出：

```text
'chr17'
```

### 1.2 Dictionary 的 value 可以是什么？

#### Dictionary 的 value 可以是字符串、数字、list、tuple，甚至另一个 dictionary。

例如保存序列：

```python
sequences = {
    "seq1": "ATGCGT",
    "seq2": "GGCTAA",
    "seq3": "ATCCGT"
}
```

保存 read counts：

```python
read_counts = {
    "sample01": 12500000,
    "sample02": 9800000,
    "sample03": 14300000
}
```

也可以：

```python
gene_info = {
    "gene": "TP53",
    "chrom": "chr17",
    "strand": "-",
    "exons": [1, 2, 3, 4, 5]
}

print(gene_info["gene"])
print(gene_info["exons"])
```

输出：

```text
TP53
[1, 2, 3, 4, 5]
```

### 1.3 Dictionary 和 R 的对应关系

你可以暂时把：

```python
gene_info = {
    "gene": "TP53",
    "chrom": "chr17",
    "strand": "-"
}
```

类比成 R 的 named list：

```python
gene_info <- list(
    gene = "TP53",
    chrom = "chr17",
    strand = "-"
)
```

报错：

```text
TypeError: list() takes no keyword arguments  (第 1 行)
```

但 Python dictionary 更应该建立成：

>key-value mapping / hash table

这个概念。

尤其以后出现：

```python
sequences[sequence_id]
```

或者：

```python
graph[node]
```

时，你不应该再把它理解成“像 R list 一样取东西”。

而应该直接想到：

```python
key
 ↓
快速找到对应 value
```

## 5.2 添加、修改与删除 dictionary 内容

Dictionary 和上一课的 list 一样，是mutable

所以我们可以直接修改原来的 dictionary。

### 2.1 添加和修改 key-value

#### 给一个不存在的 key 赋值，就是添加新的 key-value。

例如：

```python
gene_chrom = {
    "TP53": "chr17",
    "EGFR": "chr7"
}

gene_chrom["KRAS"] = "chr12"

print(gene_chrom)
```

输出：

```text
{'TP53': 'chr17', 'EGFR': 'chr7', 'KRAS': 'chr12'}
```

#### 给已经存在的 key 重新赋值，就是修改它对应的 value。

```python
gene_chrom = {
    "TP53": "chr17",
    "EGFR": "chr7"
}
print(gene_chrom)

gene_chrom["TP53"] = "chromosome 17"
print(gene_chrom)
```

输出：

```text
{'TP53': 'chr17', 'EGFR': 'chr7'}
{'TP53': 'chromosome 17', 'EGFR': 'chr7'}
```

所以同一句语法：

```python
dictionary[key] = value
```

可能表示两件事情：

```python
key 不存在 → 添加

key 已存在 → 修改
```

这非常重要

### 2.2 删除：pop() 与 del

#### `pop()` 用来删除指定 key，并且把被删除的 value 返回出来。

例如：

```python
gene_chrom = {
    "TP53": "chr17",
    "EGFR": "chr7",
    "KRAS": "chr12"
}

chrom = gene_chrom.pop("KRAS")

print(chrom)
print(gene_chrom)
```

输出：

```text
chr12
{'TP53': 'chr17', 'EGFR': 'chr7'}
```

#### `del` 用来直接删除指定的 key-value。

例如：

```python
del gene_chrom["EGFR"]
```

删除之后就不存在 "EGFR" 这个 key 了。

初期不用纠结什么时候一定要 pop()、什么时候一定要 del。

先记住：

```python
pop() → 删除，并取得被删除的 value

del   → 直接删除
```

## 5.3 查找 dictionary：`in`、`get()` 与 `keys/values/items`

这一部分是 dictionary 真正高频的操作。

### 3.1 `in`：判断 key 是否存在

#### `in` 用来判断一个 key 是否存在于 dictionary 中。

例如：

```python
gene_chrom = {
    "TP53": "chr17",
    "EGFR": "chr7"
}

"TP53" in gene_chrom
```

输出：

```text
True
```

```python
"KRAS" in gene_chrom
```

输出：

```text
False
```

这里有一个特别容易忽略的点：

>对 dictionary 使用 `in`，默认检查的是 key。

例如：

```python
"chr17" in gene_chrom
```

输出：

```text
False
```

虽然 "chr17" 明明是 dictionary 里的 value。

因为 Python 实际问的是：

>有没有一个 key 叫 "chr17"？

没有。

所以：

```python
"TP53" in gene_chrom
```

输出：

```text
True
```

和：

```python
"chr17" in gene_chrom
```

输出：

```text
False
```

回答的是完全不同的问题。

### 3.2 `get()`：安全地取得 value

#### `get()` 用来根据 key 获取 value；如果 key 不存在，它不会直接报错。

例如：

```python
gene_chrom.get("TP53")
```

输出：

```text
'chr17'
```

```python
gene_chrom.get("BRCA1")
```

得到：

```python
None
```

相比之下：

```python
gene_chrom["BRCA1"]
```

报错：

```text
KeyError: 'BRCA1'  (第 1 行)
```

如果 "BRCA1" 不存在，会产生：

```python
KeyError
```

所以：

```python
dict[key]
```

和：

```python
dict.get(key)
```

虽然都可以取 value，但含义稍有不同：

| 写法           | key 存在   | key 不存在    |
| ------------ | -------- | ---------- |
| `d[key]`     | 返回 value | `KeyError` |
| `d.get(key)` | 返回 value | `None`     |

还可以嵌套

```python
gene_chrom = {
    "TP53" : {
        "chr7": 2245
        }
}

gene_chrom.get("TP53").get("chr7")
```

输出：

```text
2245
```

#### get() 还可以指定 key 不存在时返回的默认值。

```python
gene_chrom.get("BRCA1", "unknown")
```

输出：

```text
'unknown'
```

这个功能以后做 counting 时会非常有用。

例如你以后会看到类似：

```python
counts[base] = counts.get(base, 0) + 1
```

现在不要求你完全理解这句代码。

等学完 for loop 后我们会自己写出来。

### 3.3 `keys()`、`values()` 和 `items()`

这三个方法放在一起学最合理，因为它们只是从 dictionary 的三个角度看数据。

#### `keys()` 用来取得 dictionary 中所有 key。

```python
gene_chrom = {
    "TP53": "chr17",
    "EGFR": "chr7"
}

gene_chrom.keys()
```

输出：

```text
dict_keys(['TP53', 'EGFR'])
```

#### values() 用来取得所有 value

```python
gene_chrom.values()
```

输出：

```text
dict_values(['chr17', 'chr7'])
```

#### items() 用来取得所有 (key, value) 对。

```python
gene_chrom.items()
```

输出：

```text
dict_items([('TP53', 'chr17'), ('EGFR', 'chr7')])
```

注意这里每一对：

```python
("TP53", "chr17")
```

输出：

```text
('TP53', 'chr17')
```

```python
其实就是上一课学习的：`tuple`
```

下一章学习 for 后，你会经常看到：

```python
for gene, chrom in gene_chrom.items():
    ...
```

## 5.4 Dictionary 在生物信息学中的典型用途

### 4.1 Sequence ID → sequence

FASTA：

```python
>seq1
ATGCGT
>seq2
GGCTAA
```

以后我们自己解析时，很自然可以得到：

```python
sequences = {
    "seq1": "ATGCGT",
    "seq2": "GGCTAA"
}

sequences["seq1"]
```

输出：

```text
'ATGCGT'
```

### 4.2 碱基 → count

```python
counts = {
    "A": 10,
    "C": 8,
    "G": 12,
    "T": 9
}

counts["G"]
```

输出：

```text
12
```

### 4.3 Node → neighbors

再往后进入 graph 时：

```python
graph = {
    "ATG": ["TGC"],
    "TGC": ["GCG", "GCA"],
    "GCG": ["CGT"]
}

graph["TGC"]
```

输出：

```text
['GCG', 'GCA']
```

其生物信息学含义可以理解成：

```python
TGC
 ├──→ GCG
 └──→ GCA
```

于是：

```python
dictionary
key   → node
value → neighbors
```

这就是为什么 dictionary 最后可以非常自然地表示 adjacency list。

原课程大纲里强调 dictionary 对 assembly 很重要，核心正是这种 `graph[node] = neighbors` 的结构。

## 5.5 Set：只关心“有哪些”，不关心重复

Set 解决的则是另外一个问题：

>**有哪些不同的元素？**

```python
bases = {"A", "C", "G", "T"}
type(bases)
```

输出：

```text
<class 'set'>
```

Set 最重要的三个特点可以先记成：

```python
无重复
没有 index
特别适合 membership testing
```

### 5.1 创建 set 与自动去重

#### Set 用来保存不重复的元素，因此重复值只会保留一次。

例如：

```python
kmers = {"ATG", "TGC", "ATG", "GCG"}

kmers
```

输出：

```text
{'GCG', 'ATG', 'TGC'}
```

#### 把其他可迭代对象传给 `set()`，可以得到其中所有不同的元素。

```python
seq = "ATGCGT"

set(seq)
```

输出：

```text
{'A', 'C', 'T', 'G'}
```

set 实际上回答：

>这条序列中出现过哪些不同字符？

而不是：

>每个字符出现了几次？

#### 5.2 Set 没有 indexing

Set 不表示元素的固定位置，因此不能像 list 一样：

```python
bases[0]
```

报错：

```text
TypeError: 'set' object is not subscriptable  (第 1 行)
```

这种写法会报错。

## 5.6 Set 的添加、删除与集合运算

### 6.1 `add()`：加入一个元素

`add()` 用来向 set 中加入一个元素。

```python
base = {"A", "C", "G"}

base.add('T')

base
```

输出：

```text
{'A', 'C', 'T', 'G'}
```

```python
base = {"A", "C", "G"}

base.add('T')
base.add('T')

base
```

输出：

```text
{'A', 'C', 'T', 'G'}
```

### 6.2 `remove()` 与 `discard()`：删除元素

这两个方法功能非常接近，所以应该放在一起比较。

#### `remove()` 用来删除指定元素；如果元素不存在，会报错。

```python
bases = {"A", "T", "G", "C"}

bases.remove("T")

bases
```

输出：

```text
{'A', 'C', 'G'}
```

```python
bases = {"A", "T", "G", "C"}

bases.remove("T")

bases.remove("T")
```

报错：

```text
KeyError: 'T'  (第 5 行)
```

如果重复执行会产生：KeyError

#### discard() 也用来删除指定元素，但元素不存在时不会报错。

```python
bases = {"A", "T", "G", "C"}

bases.discard("T")
bases.discard("T")

bases
```

输出：

```text
{'A', 'C', 'G'}
```

### 6.3 Set 的交集、并集和差集

假设两个样本检测到的 genes：

```python
sample_a = {"TP53", "EGFR", "KRAS"}
sample_b = {"TP53", "BRCA1", "KRAS"}
```

#### 交集 `&` 用来取得两个 set 共同拥有的元素。

```python
sample_a & sample_b
```

输出：

```text
{'KRAS', 'TP53'}
```

#### 并集 `|` 用来取得两个 set 中出现过的所有不同元素。

```python
sample_a | sample_b
```

输出：

```text
{'KRAS', 'EGFR', 'TP53', 'BRCA1'}
```

#### 差集 `-` 用来取得存在于左边 set、但不存在于右边 set 的元素。

```python
sample_a - sample_b
```

输出：

```text
{'EGFR'}
```

```python
sample_b - sample_a
```

输出：

```text
{'BRCA1'}
```

这部分如果你有 R 的集合操作经验应该会很熟悉：

| 目的 | R                 | Python set |
| -- | ----------------- | ---------- |
| 交集 | `intersect(a, b)` | `a & b`    |
| 并集 | `union(a, b)`     | `a \| b`   |
| 差集 | `setdiff(a, b)`   | `a - b`    |

## 5.7 Dictionary 与 Set 的共同核心：快速判断“有没有”

现在可以把本章两个对象真正串起来。

对于 list：

```python
genes = ["TP53", "EGFR", "KRAS"]
```

我们经常关心：

第几个元素是什么？

对于 dictionary：

```python
gene_chrom = {
    "TP53": "chr17",
    "EGFR": "chr7"
}
```

我们关心：

TP53 这个 key 有没有？\
如果有，它对应什么？

对于 set：

```python
genes = {"TP53", "EGFR", "KRAS"}
```

我们只关心：

TP53 有没有？

| 类型      | 核心结构               | 重复      | 典型问题         |
| ------- | ------------------ | ------- | ------------ |
| `list`  | ordered sequence   | 可以      | 第 i 个是什么？    |
| `tuple` | immutable sequence | 可以      | 一组固定数据是什么？   |
| `dict`  | key → value        | key 不重复 | 这个 key 对应什么？ |
| `set`   | unique elements    | 不可以     | 这个元素存在吗？     |

#### Dictionary 和 Set 也是 mutable

这一点和上一课的 list 连起来。

```python
gene_chrom = {
    "TP53": "chr17"
}

gene_chrom["EGFR"] = "chr7"

gene_chrom
```

输出：

```text
{'TP53': 'chr17', 'EGFR': 'chr7'}
```

| 类型      | Mutable? |
| ------- | -------: |
| `str`   |        ✗ |
| `tuple` |        ✗ |
| `list`  |        ✓ |
| `dict`  |        ✓ |
| `set`   |        ✓ |

## 练习

这次练习仍然只保留真正重要的几组。

### 练习 1｜FASTA-like dictionary

```python
建立：

sequences = {
    "seq1": "ATGCGT",
    "seq2": "GGGAAA",
    "seq3": "ATCCGT"
}


请完成：

1. 取得 seq2 的 sequence。

2. 判断 "seq4" 是否存在。

3. 加入：

    seq4 → TTGGCA

4. 把 seq1 修改成：

    ATGCGTAA

5. 使用 len() 判断现在有多少条 sequence。
```

```python
sequences = {
    "seq1": "ATGCGT",
    "seq2": "GGGAAA",
    "seq3": "ATCCGT"
}

print(sequences["seq2"])

print("seq4" in sequences)

sequences["seq4"] = "TTGGCA"
print(sequences)

sequences["seq1"] = "ATGCGTAA"
print(sequences)

len(sequences)
```

输出：

```text
GGGAAA
False
{'seq1': 'ATGCGT', 'seq2': 'GGGAAA', 'seq3': 'ATCCGT', 'seq4': 'TTGGCA'}
{'seq1': 'ATGCGTAA', 'seq2': 'GGGAAA', 'seq3': 'ATCCGT', 'seq4': 'TTGGCA'}
4
```

### 练习 2｜[] 还是 .get()？

不要先运行，判断下面两句的区别：

`sequences["seq10"]`

`sequences.get("seq10")`


假设 "seq10" 不存在：

>两句分别会发生什么？

进一步思考：

>如果“找不到 seq10”本身就意味着数据有问题，你更希望用哪一种？

这已经开始涉及科研脚本中的设计选择。

第一个产生KeyError，第二个产生None。

如果“找不到 seq10”本身就意味着数据有问题，更希望用第一种，报告错误信息。

相反，如果需要考虑seq10不存在的情况，就用第二种，或者用get指定返回0

sequences.get("seq10", 0)

### 练习 3｜Set 与 DNA QC

给定：

`seq1 = "ATGCGTAC"` \
`seq2 = "ATGCNTAC"`


分别运行：

`set(seq1)` \
`set(seq2)`


思考：

`seq1 中有哪些不同字符？` \
`seq2 中有哪些不同字符？`


然后判断：

`"N" in set(seq1)` \
`"N" in set(seq2)`


结果分别是什么？

实际上这里还可以直接：

`"N" in seq`


所以再思考一个更重要的问题：

>如果只是判断有没有 N，为什么其实完全不需要先 set(seq)？

不要为了“用了高级数据结构”而使用它，这是写科研代码时很重要的习惯。

```python
seq1 = "ATGCGTAC"
seq2 = "ATGCNTAC"

print(set(seq1))
print(set(seq2))

print("N" in set(seq1) )
print("N" in set(seq2) )
```

输出：

```text
{'A', 'C', 'T', 'G'}
{'C', 'G', 'N', 'A', 'T'}
False
True
```

判断是否存在N，可以直接在str层面检测

```python
seq1.count("N")
```

输出：

```text
0
```

```python
"N" in seq2
```

输出：

```text
True
```

### 练习 4｜两个 k-mer 集合

给定：

`sample1 = {"ATG", "TGC", "GCG", "CGT"}` \
`sample2 = {"ATG", "TGC", "GCA", "CAT"}`


请得到：

两个样本共同的 k-mer

两个样本所有不同的 k-mer

sample1 特有的 k-mer

sample2 特有的 k-mer

```python
sample1 = {"ATG", "TGC", "GCG", "CGT"}
sample2 = {"ATG", "TGC", "GCA", "CAT"}

print(sample1 & sample2)
print(sample1 | sample2)
print(sample1 - sample2)
print(sample2 - sample1)
```

输出：

```text
{'ATG', 'TGC'}
{'GCG', 'ATG', 'TGC', 'GCA', 'CAT', 'CGT'}
{'GCG', 'CGT'}
{'CAT', 'GCA'}
```

最后，把前三课的数据结构连起来：

```python
DNA sequence
     ↓
   string

many sequences
     ↓
    list

sequence ID → sequence
     ↓
 dictionary

unique k-mers
     ↓
     set

node → neighbors
     ↓
 dictionary
```

---

# 第 6 章　条件判断与循环

## 6.1 `if`：根据条件决定是否执行代码

### 1.1 `if / elif / else`

#### `if` 用来判断一个条件；条件为 `True` 时，执行对应代码。

例如根据 GC content 做简单判断：

```python
gc_content = 0.62

if gc_content > 0.6:
    print("High GC")
```

输出：

```text
High GC
```

基本结构是：

```python
if condition:
    code
```

这里最需要注意的是两个东西：

```python
:
缩进
```

Python 不使用 R 的 `{}`：

```python
if (gc_content > 0.6) {
    print("High GC")
}
```

而是使用：

```python
if gc_content > 0.6:
    print("High GC")
```

输出：

```text
High GC
```

**缩进本身就是代码结构的一部分。**

#### `elif` 用来继续判断其他条件，`else` 用来处理前面条件都不满足的情况。

```python
gc_content = 0.52

if gc_content > 0.6:
    print("High GC")
elif gc_content >= 0.4:
    print("Medium GC")
else:
    print("Low GC")
```

输出：

```text
Medium GC
```

### 1.2 在条件中组合多个判断

#### `and、or、not` 用来把多个布尔条件组合起来。

```python
seq = "ATGCGTAA"

if seq.startswith("ATG") and seq.endswith("TAA"):
    print("Stars with ATG and ends with TAA")
```

输出：

```text
Stars with ATG and ends with TAA
```

如果只需要满足其中一个条件：

```python
stop_codon = "TAG"

if stop_codon == "TAA" or stop_codon == "TAG" or stop_codon == "TGA":
    print("Stop codon")
```

输出：

```text
Stop codon
```

后面学到 set 之后，其实有一个更清晰的写法：

```python
stop_codons = {"TAA", "TAG", "TGA"}
if stop_codon in stop_codons:
    print("Stop codon")
```

输出：

```text
Stop codon
```

### 1.3 `in` 与 `not in` 在条件判断中的使用

#### `in` 判断某个对象是否存在于容器中，因此特别适合 sequence、list、dict 和 set。

检查 motif：

```python
seq = "ATGCGTACGT"

if "CGT" in seq:
    print("Motif found")
```

输出：

```text
Motif found
```

检查 DNA 是否有 ambiguous base：

```python
if "N" in seq:
    print("Sequence contains N")
```

```python
if "N" not in seq:
    print("No ambiguous base")
```

输出：

```text
No ambiguous base
```

## 6.2 for：逐个处理 sequence 中的元素

`for` 是这一章最重要的部分。

#### `for` 用来依次取得一个 iterable 中的元素，并对每个元素执行相同操作。

最简单的例子：

```python
seq = "ATGC"

for base in seq:
    print(base)
```

输出：

```text
A
T
G
C
```

### 2.1 遍历 string 和 list

#### 遍历 string 时，每次得到一个字符；遍历 list 时，每次得到一个 list 元素。

String:

```python
seq = "ATGC"

for base in seq:
    print(base)
```

输出：

```text
A
T
G
C
```

List:

```python
genes = ["TP53", "EGFR", "KRAS"]

for gene in genes:
    print(gene)
```

输出：

```text
TP53
EGFR
KRAS
```

再比如一批 reads：

```python
reads = [
    "ATGCGT",
    "GGCTAA",
    "ATCCGT"
]

for read in reads:
    print(read)
```

输出：

```text
ATGCGT
GGCTAA
ATCCGT
```

现在我们第一次可以真正表达：

**对每一条 read 做某件事。**

例如计算每条 read 的长度：

```python
for read in reads:
    print(len(read))
```

输出：

```text
6
6
6
```

```python
for read in reads:
    gc_count = read.count("C") + read.count("G")
    gc_content = gc_count / len(read)

    print(f"{read}: {gc_content:.2%}")
```

输出：

```text
ATGCGT: 50.00%
GGCTAA: 50.00%
ATCCGT: 50.00%
```

到这里，你已经开始写真正的批量 sequence-processing code 了。

### 2.2 用循环累积结果

#### 循环中可以不断更新一个变量，从而进行计数或累积。

例如，我们不用 `.count()`，自己统计 G 的数量：

```python
seq = "ATGCGGT"

g_count = 0

for base in seq:
    if base == "G":
        g_count = g_count + 1

print(g_count)
```

输出：

```text
3
```

你以后会大量看到这种模式：

```python
count = 0

for something in data:
    if condition:
        count += 1
```

其中：

```python
count += 1
```

就是：

```python
count = count + 1
```

的简写。

类似：

```python
total += value
```

等价于：

```python
total = total + value
```

### 2.3 用 dictionary 做碱基计数

现在可以把 第 5 章 的 dictionary 加进来。

#### Dictionary 很适合在循环中保存“类别 → 数量”。

先建立：

```python
counts = {
    "A": 0,
    "C": 0,
    "G": 0,
    "T": 0
}

seq = "ATGCGGTAA"

for base in seq:
    counts[base] += 1

print(counts)
```

输出：

```text
{'A': 3, 'C': 1, 'G': 3, 'T': 2}
```

## 6.3 如何遍历 Dictionary

Dictionary 和 list 不太一样，因为它同时有key和value, 所以有几种不同的遍历方式。

### 3.1 直接遍历 dictionary：得到 key

#### 直接对 dictionary 使用 `for`，每次取得的是一个 key。

```python
sequences = {
    "seq1": "ATGCGT",
    "seq2": "GGGAAA",
    "seq3": "ATCCGT"
}

for seq_id in sequences:
    print(seq_id)
    print(sequences[seq_id])
```

输出：

```text
seq1
ATGCGT
seq2
GGGAAA
seq3
ATCCGT
```

### 3.2 `.items()`：同时得到 key 和 value

`items()` 用来在循环中同时取得 dictionary 的 key 和 value。

这是以后最常用的 dictionary 遍历方式之一：

```python
for seq_id, seq in sequences.items():
    print(seq_id, seq)
```

输出：

```text
seq1 ATGCGT
seq2 GGGAAA
seq3 ATCCGT
```

你应该能看到上一课 tuple unpacking 的影子：

```python
seq_id, seq = ("seq1", "ATGCGT")
```

因为：

```python
sequences.items()
```

输出：

```text
dict_items([('seq1', 'ATGCGT'), ('seq2', 'GGGAAA'), ('seq3', 'ATCCGT')])
```

本质上提供的是一组：

```python
(key, value)
```

```python
for seq_id, seq in sequences.items():

    gc_count = seq.count("G") + seq.count("C")
    gc_content = gc_count / len(seq)

    print(f"{seq_id}: {gc_content:.2%}")
```

输出：

```text
seq1: 50.00%
seq2: 50.00%
seq3: 50.00%
```

这已经非常接近以后处理 FASTA的代码形式

```python
sequence ID → sequence
```

### 3.3 遍历 set

#### Set 也可以被 `for` 遍历，但不要依赖它提供固定的位置顺序。

```python
bases = {"A", "C", "G", "T"}

for base in bases:
    print(base)
```

输出：

```text
A
C
T
G
```

可以逐个取得四种 base。

但是不要写出这种逻辑：

>“set 的第一个一定是 A，第二个一定是 C。”

因为 set 的目的本来就不是保存 position。

所以：

```python
list → position 很重要
set  → membership 更重要
```

## 6.4 `range()`、`enumerate()` 与 `zip()`：需要位置时怎么循环？

普通：

```python
for base in seq:
```

只能直接得到base

但 sequence algorithms 很多时候还需要：

```python
当前位置 i
```

这时会用到这一组工具

### 4.1 `range()`：生成整数序列

### `range()` 用来产生一系列整数，最常用于按 index 循环。

```python
for i in range(5):
    print(i)
```

输出：

```text
0
1
2
3
4
```

`range()` 可以指定起点和终点：

```python
for i in range(2, 6):
    print(i)
```

输出：

```text
2
3
4
5
```

也可以加入 step：

```python
for i in range(0,10,2):
    print(i)
```

输出：

```text
0
2
4
6
8
```

所以基本结构是：

```python
range(start, stop, step)
```

类似于：

```python
seq[start:stop:step]
```

#### 用 `range()` 访问 sequence index

```python
seq = "ATGC"

for i in range(len(seq)):
    print(i, seq[i])
```

输出：

```text
0 A
1 T
2 G
3 C
```

### 4.2 `enumerate()`：同时得到 index 和元素

#### `enumerate()` 用来在遍历对象时，同时取得 index 和当前元素。

刚才我们写：

```python
for i in range(len(seq)):
    print(i, seq[i])
```

输出：

```text
0 A
1 T
2 G
3 C
```

Python 更常写成：

```python
for i, base in enumerate(seq):
    print(i, base)
```

输出：

```text
0 A
1 T
2 G
3 C
```

#### `enumerate()` 默认从 index 0 开始，但可以通过 `start=` 改变显示编号

```python
for position, base in enumerate(seq, start = 1):
    print(position, base)
```

输出：

```text
1 A
2 T
3 G
4 C
```

这里有一个非常重要的生信应用。

Python index：

```python
0-based
```

Rosalind 或某些 biological position：

```python
1-based
```

于是：

```python
enumerate(seq, start=1)
```

输出：

```text
<enumerate object at 0x000001E1A9291080>
```

有时可以让输出位置更符合题目要求。

但要记住：

>改的是循环产生的编号，不是 Python string 自己的 indexing 规则。

`seq[0]` 仍然永远是第一个字符。

### 4.3 `zip()`：同时遍历多个对象

#### `zip()` 用来把多个 iterable 按位置配对，并同时遍历。

```python
genes = ["TP53", "EGFR", "KRAS"]
chroms = ["chr17", "chr7", "chr12"]

for gene, chrom in zip(genes, chroms):
    print(gene, chrom)
```

输出：

```text
TP53 chr17
EGFR chr7
KRAS chr12
```

## 6.5 for 在序列算法中的真正用途

现在进入最重要的应用部分。

### 5.1 找所有 motif，而不是只找第一处

第 3 章 我们学习了：

```python
seq.find(motif)
```

它只能直接告诉我们第一处。

现在我们可以自己检查所有位置。

```python
seq = "GATATATGCATATACTT"
motif = "ATAT"

for i in range(len(seq) - len(motif) + 1):
    if seq[i:i+len(motif)] == motif:
        print(i)
```

输出：

```text
1
3
9
```

为什么是：

```python
len(seq) - len(motif) + 1
```

输出：

```text
14
```

假设：

```python
sequence length = 10
motif length    = 3
```

合法的起始 index 是：

```python
0 1 2 3 4 5 6 7
```

总共：

```python
10 - 3 + 1 = 8
```

个位置。

因此：

```python
range(8)
```

输出：

```text
range(0, 8)
```

恰好生成：

```python
0 ... 7
```

如果继续到：

```python
i = 8
```

剩下的 sequence 已经不够一个完整的 3-mer。

这条公式以后会不断回来：

```python
长度为 n 的 sequence
长度为 k 的 window

共有：

n - k + 1

个完整 window
```

#### Rosalind 的 1-based position

如果题目要求 1-based position：

```python
for i in range(len(seq) - len(motif) + 1):
    if seq[i:i+len(motif)] == motif:
        print(i + 1)
```

输出：

```text
2
4
10
```

### 5.2 生成所有 k-mer

现在 genome assembly 的一个核心操作已经可以正式写出来。

```python
seq = "ATGCGT"
k = 3

for i in range(len(seq) - k +1):
    kmer = seq[i:i+k]
    print(kmer)
```

输出：

```text
ATG
TGC
GCG
CGT
```

#### 把 k-mer 保存进 list

如果不只是打印，而是希望以后继续使用，可以先建立空 list：

```python
kmers = []

for i in range(len(seq) - k + 1):
    kmer = seq[i:i+k]
    kmers.append(kmer)

print(kmers)
```

输出：

```text
['ATG', 'TGC', 'GCG', 'CGT']
```

所以非常经典的模式是：

```python
results = []

for item in data:
    result = ...
    results.append(result)
```

## 6.6 `while` 与循环控制

`for` 的含义通常是：

>对这一批东西逐个处理。

`while` 的思维不同。

#### `while` 用来在某个条件持续为 `True` 时不断执行代码。

```python
count = 0

while count < 5:
    print(count)
    count += 1
```

输出：

```text
0
1
2
3
4
```

为什么 while 要特别小心？

如果我们忘记`count += 1`

那么count永远是0，条件一直为true，于是形成infinite loop，也就是死循环。

所以写 while 时必须问自己：

>**什么东西最终会让这个条件变成 False？**

这是一条非常好的检查原则。

### `break` 与 `continue`

这两个属于“改变循环正常执行流程”，所以放在一起理解。

### `break：立刻结束整个循环`

#### `break` 用来在满足某个条件后，直接退出当前循环。

例如找到第一个 N 就停止：

```python
seq = "ATGCNTA"

for base in seq:
    if base == "N":
        print("N found")
        break
```

输出：

```text
N found
```

一旦碰到N


后面的字符不再继续检查。

适合：

>找到第一个满足条件的对象后就已经完成任务。

### `continue`：跳过当前这一轮

#### `continue` 用来跳过本轮剩余代码，直接进入下一次循环。

```python
seq = "ATGCNTA"

for base in seq:
    if base=="N":
        continue

    print(base)
```

输出：

```text
A
T
G
C
T
A
```

所以：

```python
break
→ 整个循环停止

continue
→ 只跳过当前这一轮
```

## 6.7 一个综合例子：DNA sequence QC

给定：

```python
sequences = {
    "seq1": "ATGCGT",
    "seq2": "ATGCNT",
    "seq3": "GGCCAA",
    "seq4": ""
}
```

我们想检查：

```python
空 sequence
含 N
正常 sequence
```

可以写：

```python
for seq_id, seq in sequences.items():


    if len(seq) == 0:
        print(f"{seq_id}: empty seuence")

    elif "N" in seq:
        print(f"{seq_id}: contains N")

    else:
        print(f"{seq_id}: valid")
```

输出：

```text
seq1: valid
seq2: contains N
seq3: valid
seq4: empty seuence
```

## 练习

这次重点不是写很多题，而是把 if + for + 数据结构真正连起来。

### 练习 1｜检查 DNA sequence

给定：

`seq = "ATGCNTAG"`


逐个检查每个 base。

如果发现：

`A / C / G / T`


以外的字符，打印：

`Invalid base: N`


提示：

`valid_bases = {"A", "C", "G", "T"}`


思考如何组合：

`for` \
`if` \
`not in`

```python
seq = "ATGCNTAG"
valid_bases = {"A", "T", "G", "C"}

for base in seq:
    if base not in valid_bases:
        print("Invalid base:", base)
        print("Vaild bases = ", valid_bases)
```

输出：

```text
Invalid base: N
Vaild bases =  {'A', 'C', 'T', 'G'}
```

### 练习 2｜自己实现 nucleotide counting

不要使用：

`seq.count()`


给定：

`seq = "AGCTTTTCATTCTGACTGCAACGGGCAATATGTCT"`


先建立：

```python
counts = { \
    "A": 0, \
    "C": 0, \
    "G": 0, \
    "T": 0 \
}
```


然后只用：

`for` \
`dictionary`


完成计数。

最后输出：

`A C G T`


的数量。

这题非常重要。

```python
seq = "AGCTTTTCATTCTGACTGCAACGGGCAATATGTCT"

counts = {
    "A" : 0,
    "T" : 0,
    "C" : 0,
    "G" : 0
}

for base in seq:
    if base in counts:
        counts[base] += 1

print(counts)
```

输出：

```text
{'A': 8, 'T': 12, 'C': 8, 'G': 7}
```

### 练习 3｜所有 motif positions

给定：

`seq = "GATATATGCATATACTT"` \
`motif = "ATAT"`


找出 所有 `motif` 出现的位置。

要求输出：

`1-based positions`

```python
seq = "GATATATGCATATACTT"
motif = "ATAT"

for i in range(len(seq) - len(motif) + 1):
    if seq[i:i + len(motif)] == motif:
        print(i+1)
```

输出：

```text
2
4
10
```

### 练习 4｜生成 k-mer

给定：

`seq = "ATGCGTAC"` \
`k = 4`


生成所有 4-mer，并保存进：

`kmers = []`

```python
seq = "ATGCGTAC"
k = 4

kmers = []

for i in range(len(seq) - k + 1):
    kmer = seq[i:i+k]
    print(kmer)

    kmers.append(kmer)
```

输出：

```text
ATGC
TGCG
GCGT
CGTA
GTAC
```

### 练习 5｜小型 genomics QC

给定：

```python
reads = [
    "ATGCGT",
    "NNNNNN",
    "ATGC",
    "",
    "GGCCAATT"
]
```

依次处理每条 read：

· 如果是空字符串，打印 `"empty"`

· 如果含 `N`，打印 `"contains N"`

· 否则，如果长度小于 5，打印 `"too short"`

· 其他情况打印 `"pass"`

```python
reads = [
    "ATGCGT",
    "NNNNNN",
    "ATGC",
    "",
    "GGCCAATT"
]

for read in reads:

    if read == "":
        print("empty")

    elif "N" in read:
        print("contains N")

    elif len(read) < 5:
        print("too short")

    else:
        print("pass")
```

输出：

```text
pass
contains N
too short
empty
pass
```

---

# 第 7 章　Pythonic Iteration：comprehension 与迭代思维

## 7.1 List comprehension：把“循环 + 收集结果”写在一起

### 1.1 从普通 `for` 到 list comprehension

#### List comprehension 用来遍历一个 iterable，对每个元素计算结果，并把结果收集成一个新的 list。

先看普通写法：

```python
reads = [
    "ATGCGT",
    "ATCC",
    "GGGAAA"
]

lengths = []

for read in reads:
    lengths.append(len(read))

print(lengths)
```

输出：

```text
[6, 4, 6]
```

这里的逻辑其实只有一句话：

>对每条 read 计算 len(read)，把结果放进一个 list。

所以 Python 可以写：

```python
lengths = [len(read) for read in reads]

print(lengths)
```

输出：

```text
[6, 4, 6]
```

基本结构是：

```python
[
    expression
    for item in iterable
]
```

也就是：

```python
对 iterable 中的每个 item
↓
计算 expression
↓
收集到新的 list
```

假如想把reads全部变成大写：

```python
reads = ["atgcgt", "atcc", "gggaaa"]
```

普通 `for`：

```python
upper_reads = []

for read in reads:
    upper_reads.append(read.upper())

print(upper_reads)
```

输出：

```text
['ATGCGT', 'ATCC', 'GGGAAA']
```

comprehension:

```python
upper_reads = [read.upper() for read in reads]
print(upper_reads)
```

输出：

```text
['ATGCGT', 'ATCC', 'GGGAAA']
```

所以你可以先把 list comprehension 理解成：

```python
for + append
```

的一种紧凑表达。

### 1.2 和 R 的思维对照

对你来说，这个概念其实不会陌生。

R 中：

```python
reads <- c("ATGC", "GGAA", "ATCG")

nchar(reads)
```

可以直接得到每条 sequence 的长度，因为很多 R 函数本身就是 vectorized 的。

Python list：

```python
reads = ["ATGC", "GGAA", "ATCG"]
```

不是 R vector，所以不能假定：

```python
len(reads)
```

输出：

```text
3
```

因为它问的是：

>这个 list 有多少个元素？

要计算每个元素的长度：

```python
[len(read) for read in reads]
```

输出：

```text
[4, 4, 4]
```

## 7.2 在 comprehension 中筛选元素

### 2.1 `for ... if ...`：只保留满足条件的对象

在 comprehension 末尾加入 `if`，可以只收集满足条件的元素。

```python
reads = [
    "ATGCGT",
    "ATGC",
    "GGCCAATT",
    "AT",
    "CCGTA"
]
```

只保留长度至少为 5 的 reads。

普通写法：

```python
long_reads = []

for read in reads:
    if len(read) >= 5:
        long_reads.append(read)

print(long_reads)
```

输出：

```text
['ATGCGT', 'GGCCAATT', 'CCGTA']
```

comprehension:

```python
long_reads = [
    read
    for read in reads
    if len(read) >= 5
]

long_reads
```

输出：

```text
['ATGCGT', 'GGCCAATT', 'CCGTA']
```

结构是：

```python
[
    expression
    for item in iterable
    if condition
]
```

阅读时不要从左到右机械翻译。

可以按照这个顺序理解：

```python
for read in reads
        ↓
if len(read) >= 5
        ↓
保留 read
```

再比如过滤掉含 N 的 reads：

```python
reads = [
    "ATGCGT",
    "ATGCNT",
    "GGCCAA",
    "NNNNNN"
]
```

```python
valid_reads = [
    read
    for read in reads
    if "N" not in read
]

print(valid_reads)
```

输出：

```text
['ATGCGT', 'GGCCAA']
```

### 2.2 筛选和转换可以同时进行

#### Comprehension 可以先筛选对象，再对保留下来的对象进行转换。

例如：

>只处理没有 N 的 read，然后计算长度。

```python
length = [
    len(read)
    for read in reads
    if "N" not in read
]

print(length)
```

输出：

```text
[6, 6]
```

## 7.3 两种 `if` 不要混淆：筛选 vs `if/else` 转换

这是 list comprehension 最容易写乱的地方之一。

### 3.1 只有 `if`：表示筛选

```python
numbers = [1, 2, 3, 4, 5]
```

只保留偶数：

```python
even_numbers = [
    x
    for x in numbers
    if x % 2 == 0
]

print(even_numbers)
```

输出：

```text
[2, 4]
```

所以：

```python
... for x in data if condition
```

表达的是：

>**filter**

### 3.2 `if ... else ...`：每个元素都保留，但决定产生什么结果

#### **Conditional expression 用来根据条件为每个元素选择不同的结果**。

例如给 read 打标签：

```python
reads = [
    "ATGCGT",
    "ATGC",
    "GGCCAATT"
]
```

如果长度至少为 5：pass，否则 short

```python
labels = [
    "pass" if len(read) >=5 else "short"
    for read in reads
]

labels
```

输出：

```text
['pass', 'short', 'pass']
```

#### 为什么两种 `if` 的位置不同？

筛选：

```python
[
    read
    for read in reads
    if len(read) >= 5
]
```

输出：

```text
['ATGCGT', 'GGCCAATT']
```

而 conditional expression：

```python
[
    "pass" if len(read) >=5 else "short"
    for read in reads
]
```

输出：

```text
['pass', 'short', 'pass']
```

因为：

```python
"pass" if condition else "short"
```

本身就是一个完整的 expression。

类似：

```python
如果条件成立，expression 的结果是 "pass"
否则结果是 "short"
```

## 7.4 把 comprehension 用到 sequence algorithm

这一部分比拿 `[x * 2 for x in numbers]` 举例重要得多。

### 4.1 一行生成所有 k-mer

第 6 章 我们写过：

```python
seq = "ATGCGT"
k = 3

kmers = []

for i in range(len(seq) - k + 1):
    kmer = seq[i:i+k]
    kmers.append(kmer)

print(kmers)
```

输出：

```text
['ATG', 'TGC', 'GCG', 'CGT']
```

**List comprehension 可以直接把每一个滑动窗口收集为 k-mer。**

```python
kmers = [
    seq[i:i+k]
    for i in range(len(seq) - k + 1)
]

print(kmers)
```

输出：

```text
['ATG', 'TGC', 'GCG', 'CGT']
```

甚至可以写成一行：

```python
kmers = [seq[i:i+k] for i in range(len(seq) - k + 1)]
print(kmers)
```

输出：

```text
['ATG', 'TGC', 'GCG', 'CGT']
```

### 4.2 找出所有 motif positions

第 6 章：

```python
seq = "GATATATGCATATACTT"
motif = "ATAT"

positions = []

for i in range(len(seq) - len(motif) + 1):
    if seq[i:i + len(motif)] == motif:
        positions.append(i + 1)

positions
```

输出：

```text
[2, 4, 10]
```

**Comprehension 可以收集所有满足 motif 匹配条件的位置。**

```python
positions = [
    i + 1
    for i in range(len(seq) - len(motif) + 1)
    if seq[i:i+len(motif)] == motif
]

positions
```

输出：

```text
[2, 4, 10]
```

### 4.3 什么时候 `range()` 仍然是正确选择？

上一课我们说：

```python
for i, base in enumerate(seq):
```

通常比：

```python
for i in range(len(seq)):
    base = seq[i]
```

更自然。

但不要因此形成：

>`range(len(...))` 永远是不 Pythonic 的。

比如 k-mer：

```python
seq[i:i + k]
```

输出：

```text
'T'
```

我们真正需要的是：

```python
每一个合法的 window start index
```

所以：

```python
range(len(seq) - k + 1)
```

输出：

```text
range(0, 15)
```

就是非常自然的写法。

**我真正需要的是元素，还是位置？**

如果只需要元素：

```python
for read in reads:
```

需要：

```python
index + element
```

使用：

```python
enumerate()
```

报错：

```text
TypeError: enumerate() missing required argument 'iterable'  (第 1 行)
```

需要：

```python
一系列 window start positions
```

使用

```python
range()
```

报错：

```text
TypeError: range expected at least 1 argument, got 0  (第 1 行)
```

这才是 Pythonic iteration 真正应该建立的判断能力。

## 7.5 Dictionary 和 Set comprehension

Comprehension 不只可以创建 list。

Python 也提供：

```python
list comprehension
dict comprehension
set comprehension
```

### 5.1 Dictionary comprehension：生成 `key: value`

#### Dictionary comprehension 用来遍历数据，并为每个元素建立一个 `key: value `对。

例如：

```python
sequences = {
    "seq1": "ATGCGT",
    "seq2": "ATCC",
    "seq3": "GGGAAA"
}
```

我们想建立：

sequence ID → sequence length

普通写法：

```python
lengths = {}

for seq_id, seq in sequences.items():
    lengths[seq_id] = len(seq)

print(lengths)
```

输出：

```text
{'seq1': 6, 'seq2': 4, 'seq3': 6}
```

Dictionary comprehension：

```python
lengths = {
    seq_id: len(seq)
    for seq_id, seq in sequences.items()
}

print(lengths)
```

输出：

```text
{'seq1': 6, 'seq2': 4, 'seq3': 6}
```

基本结构：

```python
{
    key_expression: value_expression
    for item in iterable
}
```

和 list comprehension 最大的区别只是：

```python
list
→ 收集 expression

dict
→ 收集 key: value
```

还可以加入筛选。

例如：

>只保存长度至少为 5 的 sequence。

```python
long_sequences = {
    seq_id: seq
    for seq_id, seq in sequences.items()
    if len(seq) >= 5

}

print(long_sequences)
```

输出：

```text
{'seq1': 'ATGCGT', 'seq3': 'GGGAAA'}
```

### 5.2 Set comprehension：自动得到 unique elements

#### Set comprehension 用来遍历数据、计算结果，并自动只保存唯一值。

例如：

```python
seq = "ATGCGT"
k = 2
```

生成所有 unique 2-mers：

```python
unique_kmers = {
    seq[i:i+k]
    for i in range(len(seq) - k +1)
}

print(unique_kmers)
```

输出：

```text
{'TG', 'GC', 'GT', 'AT', 'CG'}
```

Set comprehension: `{read for read in reads}`

dictionary comprehension: `{seq_id: seq for seq_id, seq in sequences.items()}`

```python
kmers = ["ATG", "TGC", "ATG", "GCG", "TGC"]
unique_kmers = {kmer for kmer in kmers}

print(unique_kmers)
```

输出：

```text
{'GCG', 'ATG', 'TGC'}
```

```python
不过如果你只是为了去重,set更加直接
```

```python
set(kmers)
```

输出：

```text
{'GCG', 'ATG', 'TGC'}
```

## 7.6 `enumerate()`、`zip()` 与 comprehension 怎么配合？

第 6 章 已经认识了这两个工具。这一章主要解决“什么时候选哪个”。

### 6.1 `enumerate()`：需要“位置 + 元素”

#### `enumerate()` 用来同时取得一个 iterable 中的 index 和元素。

例如:

```python
seq = "ATGC"
```

想得到：

```python
[
    (0, "A"),
    (1, "T"),
    (2, "G"),
    (3, "C")
]
```

输出：

```text
[(0, 'A'), (1, 'T'), (2, 'G'), (3, 'C')]
```

可以：

```python
positions = [
    (i, base)
    for i, base in enumerate(seq)
]

print(positions)
```

输出：

```text
[(0, 'A'), (1, 'T'), (2, 'G'), (3, 'C')]
```

如果只想找到所有 `"G"` 的位置：

```python
seq = "ATGGC"

g_positions = [
    i
    for i, base in enumerate(seq)
    if base == "G"
]

print(g_positions)
```

输出：

```text
[2, 3]
```

```python
seq.find("G")
```

输出：

```text
2
```

### 6.2 `zip()`：需要“多个 iterable 按位置配对”

#### `zip()` 用来同时遍历多个 iterable，并按相同位置配对元素。

例如：

```python
seq_ids = ["seq1", "seq2", "seq3"]
sequences = ["ATGC", "GGAA", "ATCGT"]
```

可以建立 dictionary：

```python
seq_dict = {
    seq_id: seq
    for seq_id, seq in zip(seq_ids, sequences)
}

print(seq_dict)
```

输出：

```text
{'seq1': 'ATGC', 'seq2': 'GGAA', 'seq3': 'ATCGT'}
```

当然这里其实还有一个更直接的写法：

```python
seq_dict = dict(zip(seq_ids, sequences))

print(seq_dict)
```

输出：

```text
{'seq1': 'ATGC', 'seq2': 'GGAA', 'seq3': 'ATCGT'}
```

#### `enumerate`、`zip`、`range` 怎么选？

可以先建立这张表：

| 你真正需要什么               | 更自然的工具             |
| --------------------- | ------------------ |
| 只需要元素                 | `for item in data` |
| 元素 + index            | `enumerate(data)`  |
| 多个 iterable 同时遍历      | `zip(a, b)`        |
| 自己生成整数范围              | `range(...)`       |
| sequence window 的起始位置 | `range(...)`       |

## 7.7 Comprehension 不等于 vectorization

这一点我想专门强调，因为对 R 用户非常重要。

你可能看到

```python
lengths = [len(read) for read in reads]
```

觉得：

>这是不是 Python 的 vectorized operation？

不是。

**List comprehension 本质上仍然是在逐个迭代元素。**

概念上它仍然类似：

```python
lengths = []

for read in reads:
    lengths.append(len(read))
```

只是 Python 提供了一种更适合表达：

```python
遍历 → 转换 → 收集
```

的语法。

真正到了 NumPy，我们才会看到另一种完全不同的思维：

```python
import numpy as np

x = np.array([1, 2, 3])

x * 2
```

输出：

```text
array([2, 4, 6])
```

这里才更加接近你熟悉的 R vectorization。

因此目前最好区分：

```python
Python list comprehension
→ iteration

NumPy array operation
→ vectorization
```

## 7.8 什么时候应该用 comprehension，什么时候继续写普通 for？

这是这一章真正比“会写语法”更重要的地方。

### 适合 comprehension：一个简单的转换

例如：

```python
lengths = [len(read) for read in reads]
```

非常清楚：

>每条 read → length

#### 适合 comprehension：一个简单的筛选

```python
valid_reads = [
    read
    for read in reads
    if "N" not in read
]
```

非常自然：

>从 reads 中选出不含 N 的。

#### 适合 comprehension：简单的“转换 + 筛选”

```python
lengths = [
    len(read)
    for read in reads
    if "N" not in read
]
```

---

但是下面这些情况，通常继续写普通 for 更好。

#### **情况一：循环内部有很多步骤**

例如：

```python
for read in reads:
    gc_count = read.count("G") + read.count("C")
    gc_content = gc_count / len(read)

    if gc_content > 0.6:
        print(read, gc_content)
```

硬压成一行不会更 Pythonic，只会更难读。

---

#### **情况二：需要不断修改多个变量**

例如 nucleotide counting：

```python
counts = {
    "A": 0,
    "C": 0,
    "G": 0,
    "T": 0
}

for base in seq:
    counts[base] += 1
```

这就是很好的普通 loop。

不应该为了“所有循环都改成 comprehension”而强行改写。

后面我们会学：

`Counter(seq)`

那是因为已经有一个更合适的数据结构工具，不是因为 `for` 不好。

---

#### **情况三：主要目的是产生 side effect**

例如：

```python
for read in reads:
    print(read)
```

输出：

```text
ATGCGT
ATGC
GGCCAATT
```

不要写：

```python
[print(read) for read in reads]
```

输出：

```text
ATGCGT
ATGC
GGCCAATT
[None, None, None]
```

虽然 Python 可以执行，但这不是好的用法。

为什么？

因为 comprehension 的语义应该是：

>**创建一个新的 collection。**

而这里我们的真实目的只是：`print`

并不想创建 list。

普通 for 反而最清楚。

---

#### **情况四：需要 break / continue 或复杂分支**

例如：

```python
for base in seq:
    if base == "N":
        print("Invalid sequence")
        break
```

普通 `for` 就非常自然。

不要为了省几行代码把控制逻辑塞进复杂 expression。

---

所以最终可以记成：

```python
简单的
transform / filter / collect
        ↓
comprehension

复杂的
logic / state / side effect / control flow
        ↓
普通 for
```

## 7.9 一个综合例子：从 reads 到 QC 后的 k-mers

现在把前六章连起来。

给定：

```python
reads = [
    "ATGCGT",
    "ATGCNT",
    "GGCCAA",
    "AT",
    "ATGCGT"
]
```

我们的第一步是：

>去掉含 `N` 的 reads，并且只保留长度至少为 3 的 reads。

```python
clean_reads = [
    read
    for read in reads
    if "N" not in read and len(read) >= 3
]

print(clean_reads)
```

输出：

```text
['ATGCGT', 'GGCCAA', 'ATGCGT']
```

如果只是想得到 unique reads：

```python
unique_reads = set(clean_reads)
unique_reads
```

输出：

```text
{'ATGCGT', 'GGCCAA'}
```

然后，对于一条 sequence：

```python
seq = "ATGCGT"
k=3

kmers = [
    seq[i:i+k]
    for i in range(len(seq) - k + 1)
]

kmers
```

输出：

```text
['ATG', 'TGC', 'GCG', 'CGT']
```

再得到 unique k-mers：

```python
unique_kmers = set(kmers)
unique_kmers
```

输出：

```text
{'GCG', 'ATG', 'CGT', 'TGC'}
```

## 练习

这一章我仍然只留几道真正值得写的。

### 练习 1｜普通 `for` → comprehension

给定：

```python
reads = [
    "ATGCGT",
    "ATCC",
    "GGGAAA",
    "A"
]
```

先用普通 for 得到每条 read 的长度，然后改写为list comprehension

```python
read_len = []

for read in reads:
    read_len.append(len(read))

read_len
```

输出：

```text
[6, 4, 6, 1]
```

```python
read_len = [
    len(read)
    for read in reads
]

read_len
```

输出：

```text
[6, 4, 6, 1]
```

### 练习 2｜筛选 reads

仍然使用：

```python
reads = [
    "ATGCGT",
    "ATGCNT",
    "GGCCAA",
    "NNNNNN",
    "AT"
]
```

用一个 list comprehension，只保留：

不含 N \
并且 \
长度 >= 5

```python
clean_reads = [
    read
    for read in reads
    if "N" not in read and len(read) >= 5
]

clean_reads
```

输出：

```text
['ATGCGT', 'GGCCAA']
```

### 练习 3｜`if` 筛选和 `if/else` 转换

给定：

```python
reads = [
    "ATGCGT",
    "AT",
    "GGCCAA"
]
```

分别写两个 comprehension。

第一个：

只保留长度 >= 5 的 read

第二个：

每条 read 都保留，\
长度 >= 5 → "pass" \
否则 → "short"

然后解释：

>为什么两个 comprehension 中 if 的位置不同？

```python
[
    read
    for read in reads
    if len(read) >= 5
]
```

输出：

```text
['ATGCGT', 'GGCCAA']
```

```python
[
    "pass" if len(read) >= 5 else "short"
    for read in reads
]
```

输出：

```text
['pass', 'short', 'pass']
```

因为第一个是筛选read，第二个只是定义label，没有对read进行筛选。并且`"pass" if len(read) >= 5 else "short"`本身就是一个expression，

### 练习 4｜k-mer composition

给定：

```python
seq = "CAATCCAAC"
k = 5
```

使用 list comprehension 生成所有 5-mer。

不要先运行。

先回答：

`sequence length = ?` \
`k = 5`

应该产生多少个 k-mer？


使用：

`n - k + 1`

自己预测结果数量。

然后再写代码。

```python
len(seq) - k + 1
```

输出：

```text
5
```

```python
[
    seq[i:i+k]
    for i in range(len(seq) - k + 1)
]
```

输出：

```text
['CAATC', 'AATCC', 'ATCCA', 'TCCAA', 'CCAAC']
```

### 练习 5｜Motif positions

给定：

```python
seq = "GATATATGCATATACTT"
motif = "ATAT"
```

使用 list comprehension 找到所有：

1-based motif positions

要求最终得到一个：

`positions = [...]`


而不是直接 print()。

```python
positions = [
    i + 1
    for i in range(len(seq) - len(motif) + 1)
    if seq[i:i+len(motif)] == motif
]

positions
```

输出：

```text
[2, 4, 10]
```

### 练习 6｜Dictionary comprehension

给定：

```python
sequences = {
    "seq1": "ATGCGT",
    "seq2": "ATCC",
    "seq3": "GGGAAA"
}
```

建立：

lengths

让结果表示：

`seq_id → sequence length`

然后进一步只保留：

`length >= 5`

的sequence。

```python
seq_len = {
    seq_id: len(seq)
    for seq_id, seq in sequences.items()
}

seq_len
```

输出：

```text
{'seq1': 6, 'seq2': 4, 'seq3': 6}
```

```python
long_seq = {
    seq_id:seq
    for seq_id, seq in sequences.items()
    if len(seq) >= 5
}

long_seq
```

输出：

```text
{'seq1': 'ATGCGT', 'seq3': 'GGGAAA'}
```

---

# 第 8 章　Function：把一次性代码变成可复用的工具

## 8.1 Function 的基本结构：输入 → 处理 → 输出

### 1.1 def：定义一个 function

#### `def` 用来定义一个函数，并给这段逻辑一个名字。

最简单的例子：

```python
def sequence_length(seq):
    return len(seq)
```

调用：

```python
sequence_length("ATGCGT")
```

输出：

```text
6
```

一个 Python function 的基本结构是：

```python
def function_name(parameters):
    code
    return result
```

可以把它理解成：

```python
         input
           ↓
      parameters
           ↓
┌────────────────────┐
│      function      │
│                    │
│    process data    │
└────────────────────┘
           ↓
         return
           ↓
         output
```

例如：

```python
def gc_content(seq):
    gc = seq.count("G") + seq.count("C")
    return gc / len(seq)
```

这里：

```python
gc_content    → function name
seq           → parameter
函数内部两行   → processing
return ...    → output
```

### 1.2 和 R function 对照

这个概念对你其实非常熟悉。

R：

```python
gc_content <- function(seq) {
    gc <- stringr::str_count(seq, "[GC]")
    return(gc / nchar(seq))
}
```

Python:

```python
def gc_content(seq):
    gc = seq.count("G") + seq.count("C")
    return gc / len(seq)
```

思维几乎完全一样：

```python
R                     Python

function(...)         def ...(...):
{                     indentation
    ...
}
return(x)             return x
```

真正需要适应的是 Python 的：

```python
:
+
缩进
```

函数体同样依赖缩进：

```python
def gc_content(seq):
    gc = seq.count("G") + seq.count("C")
    return gc / len(seq)
```

## 8.2 Parameter 与 Argument：函数怎样接收数据

这两个词以后看文档会不断出现，所以现在最好区分。

### 2.1 Parameter 是定义时的变量，argument 是调用时传进去的值

#### Parameter 是函数定义中用于接收输入的名字。

例如：

```python
def gc_content(seq):
    ...
```

这里

```python
seq
```

是parameter。

调用：

```python
gc_content("ATGCGT")
```

输出：

```text
0.5
```

这里：

```python
"ATGCGT"
```

输出：

```text
'ATGCGT'
```

是 argument。

所以：

```python
定义 function：

def gc_content(seq):
               ↑
           parameter


调用 function：

gc_content("ATGCGT")
           ↑
        argument
```

实际交流中大家有时不会严格区分，但看 Python 文档时知道这个差别很有帮助。

---

### 2.2 一个 function 可以有多个参数

**多个参数用逗号分开，使函数能够接收多个输入。**

例如我们在 第 6 章/06 一直写：

```python
seq = "ATGCGT"
k = 3

kmers = [
    seq[i:i + k]
    for i in range(len(seq) - k + 1)
]
```

现在可以把它包装成：

```python
def generate_kmers(seq, k):
    return [
        seq[i:i + k]
        for i in range(len(seq) - k + 1)
    ]
```

调用：

```python
generate_kmers("ATGCGT",3)
```

输出：

```text
['ATG', 'TGC', 'GCG', 'CGT']
```

---

## 8.3 Positional、Keyword 与 Default Arguments

这是科研代码里很常见的一组参数设计。

### 3.1 Positional arguments：按照位置传值

#### Positional argument 根据参数出现的位置决定传给谁。

函数：

```python
def generate_kmers(seq, k):
    ...
```

调用：

```python
generate_kmers("ATGCGT", 3)
```

输出：

```text
['ATG', 'TGC', 'GCG', 'CGT']
```

Python 根据位置知道：

```python
"ATGCGT" → seq
3        → k
```

---

### 3.2 Keyword arguments：直接写参数名字

#### Keyword argument 通过 `parameter=value` 明确指定参数，因此代码往往更容易读。

例如：

```python
generate_kmers(
    seq="ATGCGT",
    k=3
)
```

输出：

```text
['ATG', 'TGC', 'GCG', 'CGT']
```

结果和：

```python
generate_kmers("ATGCGT", 3)
```

输出：

```text
['ATG', 'TGC', 'GCG', 'CGT']
```

相同。

但前者读起来更加明确：

```python
seq = "ATGCGT"
k   = 3
```

对于参数很多的科研函数，这种写法尤其有价值。

例如未来你可能看到：

```python
some_function(
    min_quality=30,
    min_length=100,
    remove_adapter=True
)
```

比：

```python
some_function(30, 100, True)
```

明显更容易知道这些数字和布尔值分别代表什么。

---

### 3.3 Default arguments：给参数一个默认值

#### Default argument 让某个参数在调用时可以不提供；如果没有提供，就使用默认值。

课程最初就计划用：

```python
def gc_content(seq, percentage=False):
    ...
```

作为例子。

我们现在把它真正实现出来：

```python
def gc_content(seq, percentage=False):
    gc = seq.count("G") + seq.count("C")
    value = gc / len(seq)

    if percentage:
        return value * 100

    return value

gc_content("ATGCGT")
```

输出：

```text
0.5
```

```python
gc_content("ATGCGT", percentage=True)
```

输出：

```text
50.0
```

这里函数设计表达的是：

```python
必须告诉我：
seq

可选告诉我：
percentage

如果不告诉我：
percentage = False
```

这就是 default argument 最主要的用途。

---

#### Required parameter 和 optional parameter

所以可以先理解成：

```python
def gc_content(seq, percentage=False):
```

其中：

```python
seq
→ required

percentage
→ optional
```

因此：

```python
gc_content()
```

报错：

```text
TypeError: gc_content() missing 1 required positional argument: 'seq'  (第 1 行)
```

不行，因为缺少 `seq`。

而：

```python
gc_content("ATGC")
```

输出：

```text
0.5
```

可以。

---

## 8.4 `return`：Function 真正把什么交出去？

这是这一章最重要的概念之一。

### 4.1 `return` 和 `print()` 完全不是一回事

#### `return` 把结果交给调用函数的代码；`print()` 只是把内容显示在屏幕上。

先看：

```python
def gc_content(seq):
    gc = seq.count("G") + seq.count("C")
    print(gc / len(seq))

gc_content("ATGCGT")
```

输出：

```text
0.5
```

看起来似乎没问题。

但：

```python
result = gc_content("ATGCGT")

print(result)
```

输出：

```text
0.5
None
```

因为函数根本没有`return`,它只是打印了一次结果。

---

正确写法：

```python
def gc_content(seq):
    gc = seq.count("G") + seq.count("C")
    return gc / len(seq)

result = gc_content("ATGCGT")

print(result)
```

输出：

```text
0.5
```

于是你还可以：

```python
if result > 0.6:
    print("High GC")
```

或者：

```python
all_gc.append(result)
```

或者：

```python
mean_gc = ...
```

这才是科研程序真正需要的。

---

### 4.2 `return` 会结束当前函数

#### 函数执行到 `return` 时，会立刻结束，并把结果返回。

例如：

```python
def classify_length(seq):
    if len(seq) >= 100:
        return "long"

    return "short"
```

我们不一定要写：

```python
def classify_length(seq):
    if len(seq) >= 100:
        return "long"
    else:
        return "short"
```

两者都正确。

前者在很多简单场景下会更加干净。

---

### 4.3 一个 function 可以返回多个结果

#### 多个值写在 `return` 后面时，Python 会把它们作为一个 tuple 返回。

例如想同时得到：

`GC count` \
`GC content`

```python
def gc_stats(seq):
    gc_count = seq.count("G") + seq.count("C")
    gc_content = gc_count / len(seq)

    return gc_count, gc_content

result = gc_stats("ATGCGT")
print(result)
```

输出：

```text
(3, 0.5)
```

更常见的写法是直接 unpack：

```python
gc_count, gc_content = gc_stats("ATGCGT")
print(gc_count, gc_content)
```

输出：

```text
3 0.5
```

这就是为什么前面学习 tuple unpacking 并不是孤立语法。

---

## 8.5 Scope：函数里面的变量属于谁？

这一部分对 R 用户也非常值得注意。

### 5.1 Local variable：函数内部创建的变量

#### 在函数内部创建的变量通常属于该函数的 local scope。

```python
def gc_content(seq):
    gc_count = seq.count("G") + seq.count("C")
    gc = gc_count / len(seq)

    return gc
```

这里：

`seq` \
`gc_count` \
`gc`

都是函数内部使用的名字。

调用：

```python
result = gc_content("ATGCGT")
```

之后：

`result`

存在。

但你不能指望在函数外面直接：

`gc_count`

因为：

`gc_count`

只在函数内部定义。

可以先把它理解成：

```python
outside

result
   ↑
   │ return
   │
┌───────────────┐
│ function      │
│               │
│ seq           │
│ gc_count      │
│ gc            │
└───────────────┘
```

函数内部拥有自己的工作空间。

---

### 5.2 为什么我们通常不依赖 global variable？

看看这种写法：

```python
seq = "ATGCGT"

def gc_content():
    gc = seq.count("G") + seq.count("C")
    return gc / len(seq)
```

它确实可能运行。

但是这个 function 偷偷依赖外面的`seq`

所以：

`gc_content()`

从调用本身完全看不出它在处理什么数据。

如果以后：

`seq = "GGGGGG"`

函数的结果也跟着改变。

更清楚的设计是：

```python
def gc_content(seq):
    gc = seq.count("G") + seq.count("C")
    return gc / len(seq)

gc_content("ATGCGT")
```

输出：

```text
0.5
```

这样 function 的依赖非常明确：

```python
input
↓
parameter
↓
function
↓
return
```

对于科研代码尤其重要，因为它让代码：

更容易理解 \
更容易复用 \
更容易测试 \
更不容易产生隐藏状态

---

## 8.6 Function 与 mutable object：一个非常重要的联系

### 6.1 Function 可以修改传入的 mutable object

```python
def add_gene(genes):
    genes.append("TP53")

genes = ["EGFR", "KRAS"]

add_gene(genes)

print(genes)
```

输出：

```text
['EGFR', 'KRAS', 'TP53']
```

为什么？

不是 function 神奇地访问了外面的变量。

真正发生的是：

```python
genes ─────────────┐
                   ↓
          ["EGFR", "KRAS"]
                   ↑
                   │
function parameter ┘
```

函数收到的 parameter 也指向那个 list object。

然后：

```python
genes.append("TP53")
```

修改的是这个 mutable list 本身。

所以函数外面的那个对象也发生了变化。

这正是：

```python
name → object
+
mutable
+
reference
```

在 function 中的实际意义。

---

### 6.2 如果不希望修改原 list，就创建新对象

```python
def add_gene(genes, gene):
    new_genes = genes.copy()
    new_genes.append(gene)

    return new_genes

genes = ["EGFR", "KRAS"]

new_genes = add_gene(genes, "TP53")

print(genes)
print(new_genes)
```

输出：

```text
['EGFR', 'KRAS']
['EGFR', 'KRAS', 'TP53']
```

所以以后设计 function 时要有一个意识：

>**这个 function 是返回一个新的对象，还是修改传进来的原对象？**

这不是语法问题，而是函数设计问题。

---

#### 一个实用补充：避免 mutable default argument

Default arguments 很方便，但下面这种写法最好不要养成习惯：

```python
def add_read(read, reads=[]):
    reads.append(read)
    return reads
```

因为这个默认 list 可能在多次调用之间被重复使用，产生非常反直觉的结果。

如果需要这样的逻辑，更安全的写法通常是：

```python
def add_read(read, reads=None):
    if reads is None:
        reads = []

    reads.append(read)
    return reads
```

目前不需要深入背机制，只需要记住：

```python
default argument

int / float / str / bool / None
→ 一般很自然

[] / {} / set()
→ 不要直接拿来当默认值
```

---

## 8.7 Error handling：让科研函数遇到坏数据时明确失败

新版课程把异常处理放入 第 8 章；原始课程设计也特别强调，科研脚本中应该主动处理错误，例如空序列应明确抛出 `ValueError`。

这里先掌握两个层次：

```python
发现输入不合法
→ raise

调用可能失败的代码
→ try / except
```

---

### 7.1 `raise`：主动告诉调用者“输入有问题”

#### `raise` 用来主动产生一个 exception，而不是让函数悄悄给出错误结果。

我们原来的 GC function：

```python
def gc_content(seq):
    gc = seq.count("G") + seq.count("C")
    return gc / len(seq)
```

```python
如果`seq = ""`
```

```python
gc_content(seq)
```

输出：

```text
0.5
```

最终会发生除以 0。

更好的函数应该主动检查：

```python
def gc_content(seq):
    if len(seq) == 0:
        raise ValueError("Sequence is empty")

    gc = seq.count("G") + seq.count("C")
    return gc / len(seq)

gc_content("")
```

报错：

```text
ValueError: Sequence is empty  (第 3 行)
```

现在会明确告诉你：

```python
ValueError: Sequence is empty
```

这比程序在其他地方产生一个莫名其妙的错误好得多。

---

#### 再进一步检查 DNA sequence

```python
def gc_content(seq):
    seq = seq.upper()

    if len(seq) == 0:
        raise ValueError("Sequence is empty")

    valid_bases = {"A", "T", "C", "G"}

    if not set(seq) <= valid_bases:
        raise ValueError("Sequence contains invalid bases")

    gc = seq.count("G") + seq.count("C")
    return gc / len(seq)

gc_content("")
```

报错：

```text
ValueError: Sequence is empty  (第 5 行)
```

```python
gc_content("N")
```

报错：

```text
ValueError: Sequence contains invalid bases  (第 10 行)
```

---

### 7.2 `try / except`：决定出现错误后怎么办

#### `try / except` 用来尝试执行一段可能失败的代码，并决定 exception 出现后如何处理。

```python
try:
    gc = gc_content("")
except ValueError:
    print("Cannot calculate GC content")
```

输出：

```text
Cannot calculate GC content
```

逻辑是：

```python
try
↓
尝试运行

成功
→ 正常继续

出现 ValueError
→ 进入 except
```

也可以获得错误信息：

```python
try:
    gc = gc_content("")
except ValueError as e:
    print(e)
```

输出：

```text
Sequence is empty
```

---

#### `raise` 和 `try/except` 谁放在哪里？

这是一个很重要的设计思维。

函数内部：

```python
def gc_content(seq):
    if len(seq) == 0:
        raise ValueError("Sequence is empty")
```

意思是：
>**我这个 function 知道什么输入是不合法的。**

调用函数的地方：

```python
try:
    gc = gc_content(seq)
except ValueError as e:
    print(e)
```

意思是：
>**我决定遇到这个错误以后程序该怎么办。**

所以二者不是竞争关系，而是：

```python
function
↓
发现错误
↓
raise

caller
↓
接收到错误
↓
try / except
↓
决定处理方式
```

## 8.8 把前六章的代码真正封装成 Functions

现在我们不再只是学 function 语法，而是把之前的 sequence algorithms 收回来。

### 8.1 Reverse complement

我们之前已经会：

```python
seq = "ATGCGT"

complement = {
    "A": "T",
    "T": "A",
    "G": "C",
    "C": "G",
}

revcomp = ""

for base in seq[::-1]:
    revcomp += complement[base]

revcomp
```

输出：

```text
'ACGCAT'
```

现在：

**`reverse_complement()` 接收 DNA sequence，返回它的 reverse complement。**

```python
def reverse_complement(seq):

    complement = {
        "A": "T",
        "T": "A",
        "G": "C",
        "C": "G",
    }

    revcomp = ""

    for base in seq[::-1]:
        revcomp += complement[base]

    return revcomp

reverse_complement("ATTGCC")
```

输出：

```text
'GGCAAT'
```

---

### 8.2 k-mer generation

第 6 章：

```python
for i in range(len(seq) - k + 1):
    kmer = seq[i:i+k]
```

```python
[
    seq[i:i+k]
    for i in range(len(seq) - k +1)
]
```

输出：

```text
['ATG', 'TGC', 'GCG', 'CGT']
```

```python
def kmer_generate(seq, k):
    res = [
        seq[i:i+k]
        for i in range(len(seq) - k + 1)
    ]

    return res

kmer_generate("ATTCG",3)
```

输出：

```text
['ATT', 'TTC', 'TCG']
```

---

### 8.3 Motif search

```python
def find_motif(seq, motif):

    res = []

    for i in range(len(seq) - len(motif) + 1):
        if seq[i:i+len(motif)] == motif:
            res.append(i+1)

    return(res)

find_motif(
    "GATATATGCATATACTT",
    "ATAT"
)
```

输出：

```text
[2, 4, 10]
```

```python
def find_motif(seq, motif):

    res = [
        i+1
        for i in range(len(seq) - len(motif) + 1)
        if seq[i:i+len(motif)] == motif

    ]

    return(res)

find_motif(
    "GATATATGCATATACTT",
    "ATAT"
)
```

输出：

```text
[2, 4, 10]
```

现在函数本身表达得非常清楚：

```python
function:
    find_motif

input:
    seq
    motif

output:
    positions
```

---

## 8.9 Function composition：让小函数彼此组合

这是 function 真正开始强大的地方。

假设：

```python
def gc_content(seq):
    if len(seq) == 0:
        raise ValueError("Sequence is empty")

    gc = seq.count("G") + seq.count("C")
    return gc / len(seq)

def classify_gc(seq, threshold=0.5):
    gc = gc_content(seq)

    if gc >= threshold:
        return "high GC"

    return "low GC"
```

注意：

```python
classify_gc()
```

报错：

```text
TypeError: classify_gc() missing 1 required positional argument: 'seq'  (第 1 行)
```

内部调用：

```python
gc_content()
```

报错：

```text
TypeError: gc_content() missing 1 required positional argument: 'seq'  (第 1 行)
```

于是我们开始形成：

```python
small function
     ↓
small function
     ↓
larger workflow
```

这对于后面的：

```python
read FASTA
↓
clean sequence
↓
generate k-mers
↓
count k-mers
↓
build graph
```

非常重要。

最终你很可能会有类似：

```python
seqs = read_fasta(path)

for seq_id, seq in seqs.items():
    kmers = generate_kmers(seq, k)
    ...
```

到这里，function 就开始成为组织 genomics workflow 的基本单元。

---

## 8.10 一个科研函数应该尽量做到什么？

刚开始不用追求复杂的软件工程规范，但可以先养成几个习惯。

### 一个 function 最好有一个明确任务

例如：

```python
gc_content(seq)
```

输出：

```text
0.5
```

很明确：

>算 GC content。

```python
generate_kmers(seq, k)
```

输出：

```text
['ATG', 'TGC', 'GCG', 'CGT']
```

很明确：

>产生 k-mers

```python
find_motif(seq, motif)
```

很明确：

>找 motif。

而如果一个函数叫：

```python
process_everything()
```

里面同时：

```python
读取文件
清洗序列
计算 GC
生成 k-mer
画图
保存结果
```

以后很难复用，也很难 debug。

### Input 和 output 尽量明确

好的函数调用：

```python
kmers = generate_kmers(seq, k)
```

相比之下：

```python
generate_kmers()
```

报错：

```text
TypeError: generate_kmers() missing 2 required positional arguments: 'seq' and 'k'  (第 1 行)
```

然后偷偷从很多 global variables 中获取数据，就很难知道发生了什么。

---

### 计算函数通常优先 `return`，而不是 `print`

例如：

```python
def sequence_length(seq):
    return len(seq)
```

比：

```python
def sequence_length(seq):
    print(len(seq))
```

更可复用。

因为返回结果之后：

```python
length = sequence_length(seq)
```

输出：

```text
6
```

你想：

```python
print
filter
store
compare
write to file
```

都可以。

---

## 练习

这次练习我建议真正自己写，因为 function 非常需要通过“封装旧代码”建立感觉。

### 练习 1｜最基础的 function

写:

`def count_base(seq, base):` \
&nbsp;&nbsp;&nbsp;&nbsp; `...`

例如:

`count_base("ATGCGT", "G")`

应该返回：2

要求：

· 使用两个 parameters：`seq`、`base` \
· 使用 `return` \
· 不要在 function 内部 `print()` 结果

然后回答：

seq / base 是 parameter 还是 argument？

"ATGCGT" / "G" 又是什么？

```python
def count_base(seq, base):
    return seq.count(base)

count_base("ATGCGT", "G")
```

输出：

```text
2
```

seq和base是parameter，"ATGCGT" / "G"是argument

### 练习 2｜GC content

写：

`def gc_content(seq, percentage=False):` \
&nbsp;&nbsp;&nbsp;&nbsp;...


要求：`gc_content("ATGCGT")`，返回：0.5


而：`gc_content("ATGCGT", percentage=True)`，返回：50.0


并且：`gc_content("")`，应该：`raise ValueError(...)`

```python
def gc_content(seq, percentage=False):

    if len(seq) == 0:
        raise ValueError("Sequence is empty")

    valid_bases = {"A", "T", "C", "G"}

    if not set(seq) <= valid_bases:
        raise ValueError("Sequence contains invalid bases")

    gc = seq.count("G") + seq.count("C")
    gc_content = gc / len(seq)

    if percentage:
        return gc_content * 100

    return gc_content

print(gc_content("ATGCA",False))
print(gc_content("ATGCA",True))
```

输出：

```text
0.4
40.0
```

---

### 练习 3｜k-mer function

把 第 7 章 的：

`[` \
&nbsp;&nbsp;&nbsp;&nbsp;`seq[i:i + k]` \
&nbsp;&nbsp;&nbsp;&nbsp;`for i in range(len(seq) - k + 1)` \
`]`

包装成：

`def generate_kmers(seq, k):` \
&nbsp;&nbsp;&nbsp;&nbsp;`...`


给定：

`seq = "CAATCCAAC"` \
`k = 5`


自己预测：

应该返回多少个 k-mer？


然后运行检查。

进一步思考：

> 如果 `k > len(seq)`，你希望 function 返回 `[]`，还是主动 `raise ValueError`？

这里暂时没有唯一答案。

重要的是开始意识到：

>**函数不仅要决定怎么算，还要决定什么输入属于合法输入。**

```python
def generate_kmers(seq, k):

    if k > len(seq):
        raise ValueError("kmer cannot be longer than sequence length")
    kmer = [
        seq[i:i+k]
        for i in range(len(seq) - k + 1)
    ]

    return kmer

generate_kmers("CAATCCAAC",5)
```

输出：

```text
['CAATC', 'AATCC', 'ATCCA', 'TCCAA', 'CCAAC']
```

---

### 练习 4｜Motif function

写：

`def find_motif(seq, motif):` \
&nbsp;&nbsp;&nbsp;&nbsp;`...`

给定：

`seq = "GATATATGCATATACTT"` \
`motif = "ATAT"`

要求返回：`[2, 4, 10]`

注意：`return positions`

而不是：`逐个 print position`

```python
def find_motif(seq, motif):
    positions = [
        i + 1
        for i in range(len(seq) - len(motif) + 1)
        if seq[i:i+len(motif)] == motif
    ]

    return positions

find_motif(seq = "GATATATGCATATACTT", motif = "ATAT")
```

输出：

```text
[2, 4, 10]
```

---

### 练习 5｜理解 mutable + function

先不要运行：

```python
def add_read(reads, read):
    reads.append(read)

reads = ["ATGC", "GGAA"]

add_read(reads, "CCGT")
```

回答最终：`reads` 是什么？

然后解释：

>为什么 function 内部没有 `return reads`，外面的 `reads` 仍然发生了变化？

这一题实际上同时考：

function\
+\
reference\
+\
mutable

```python
print(reads)
```

输出：

```text
['ATGC', 'GGAA', 'CCGT']
```

```text
reads = ["ATGC", "GGAA","CCGT"]
```

Function 可以修改传入的 mutable object

---

### 练习 6｜return 还是 print？

比较：

```python
def f1(seq):
    print(len(seq))
```

和：

```python
def f2(seq):
    return len(seq)
```

然后：

```python
x = f1("ATGC")
y = f2("ATGC")
```

输出：

```text
4
```

不运行，判断：

屏幕上会显示什么？

x 是什么？

y 是什么？

`x=f1("ATGC")`显示4，`y=f2("ATGC")`无任何显示。

x是none，y是4

---

# 第 9 章　文件与路径：让 Python 处理真实数据

## 9.1 `open()` 与 `with`：Python 怎样访问文件

### 1.1 从一个最简单的文本文件开始

假设当前目录中有：sequence.txt

内容是：ATGCGTACGT

Python 可以：

```python
with open("sequence.txt", "r") as f:
    sequence = f.read()
```

现在：

```python
sequence
```

输出：

```text
'ATGCGTACGT\n'
```

可能得到：

```python
'ATGCGTACGT\n'
```

这里第一次出现几个新东西：

```python
"sequence.txt"  → 文件路径

"r"             → read mode

open(...)       → 打开文件

f               → file object

f.read()        → 读取文件内容
```

其中真正需要建立的概念是：

>`open()` 并不是“把文件变成字符串”。

而是首先创建一个 **file object**，通过这个对象和磁盘上的文件交互。

可以想成：

```python
sequence.txt
     ↑
     │
     f
file object
```

然后：

```python
f.read()
```

才把其中的数据读取出来。

---

### 1.2 为什么总是推荐 `with open(...) as f`

你当然可以写：

```python
f = open("sequence.txt", "r")

sequence = f.read()

f.close()
```

但是更推荐：

```python
with open("sequence.txt", "r") as f:
    sequence = f.read()
```

原因是：

>**离开 `with` 代码块后，Python 会自动关闭文件。**

也就是说：

```python
with open(...) as f:
    ...
```

负责：打开文件→使用文件→自动关闭。

这叫 **context manager**。

现在不需要深入研究它的实现机制。

对于你目前来说，直接形成习惯：

```python
with open(...) as f:
    ...
```

就很好。

尤其科研代码中，一个脚本可能会处理成千上万个文件，忘记关闭文件并不是一个值得保留的习惯。

---

### 1.3 `"r"、"w"、"a"`：你准备怎样使用文件？

最常见的三个 mode：

```python
r → read
w → write
a → append
```

#### 读取

```python
with open("sequence.txt", "r") as f:
    ...
```

实际上 `"r"` 是默认值，所以：

```python
with open("sequence.txt") as f:
    ...
```

也可以。

但初期写出来有助于理解。

---

#### 写入

```python
with open("output.txt", "w") as f:
    ...
```

非常重要：

>`"w"` 如果发现文件已经存在，会覆盖原文件。

例如原来`output.txt`里面有 1000 行结果。

执行：

```python
with open("output.txt", "w") as f:
    f.write("hello")
```

原来的内容就没有了。

科研分析里一定要对这一点有意识。

---

#### 追加

```python
with open("log.txt", "a") as f:
    ...
```

表示：保留旧内容 + 把新内容加到最后。

不过数据分析结果是否适合用 `"a"`，取决于任务本身，不应该为了“不覆盖”就全部使用 append。

---

## 9.2 读取文件：整个读取，还是逐行处理？

这是 genomics 中非常重要的区别。

假设`sequences.txt`内容：

```python
ATGCGT
GGCAAT
TTAACC
```

有几种读取方式。

### 2.1 `read()`：整个文件一次读进来

```python
with open("sequences.txt", "r") as f:
    text = f.read()
```

得到类似：

```python
'ATGCGT\nGGCAAT\nTTAACC\n'
```

注意：`\n` 代表 newline。

也就是说磁盘中看起来是：

`ATGCGT` \
`GGCAAT` \
`TTAACC`

Python string 实际可以理解成：

`ATGCGT\nGGCAAT\nTTAACC\n`

这就是为什么：

```python
text.split("\n")
```

输出：

```text
['ATGCGT', 'GGCAAT', 'TTAACC', '']
```

可以把它拆开。

---

#### 'read()' 适合什么？

如果文件很小：几KB，几MB，整个读入内存通常没有问题。

但你的研究以后很可能面对：

5 GB FASTA \
30 GB FASTQ \
100 GB sequencing data

这时候`f.read()`的思路就值得警惕。 因为它意味着：

>**把整个文件内容一次加载到内存。**

---

### `2.2 for line in f`：逐行处理

对大文件，更重要的是：

```python
with open("sequence.txt", "r") as f:
    for line in f:
        print(line)
```

输出：

```text
ATGCGTACGT
```

这里的思维完全不同：

```python
文件
 ↓
读取第 1 行 → 处理
 ↓
读取第 2 行 → 处理
 ↓
读取第 3 行 → 处理
 ↓
...
```

而不是：

```python
整个文件
   ↓
全部进入内存
   ↓
再处理
```

这其实是你以后处理 FASTA / FASTQ 时最重要的编程习惯之一。

对于 genomics：

>**能逐条处理，就不要默认把整个大文件读进内存。**

---

### 2.3 `readline()` 和 `readlines()`

你也会在别人代码里看到：

```python
f.readline()
```

它读取一行。

例如：

```python
with open("sequences.txt") as f:
    first_line = f.readline()
```

而：

```python
f.readlines()
```

会把所有行读取成一个 list：

```python
[
    "ATGCGT\n",
    "GGCAAT\n",
    "TTAACC\n"
]
```

输出：

```text
['ATGCGT\n', 'GGCAAT\n', 'TTAACC\n']
```

所以可以简单理解：

```python
read()
→ 整个文件 → 一个 string

readline()
→ 一次一行 → 一个 string

readlines()
→ 所有行 → 一个 list

for line in f
→ 一行一行迭代
```

对于你后面的大型 genomics 文件，我最希望你习惯的是：

```python
for line in f:
```

而不是：

```python
f.readlines()
```

因为后者仍然会一次把所有行放进内存。

---

## 9.3 文本解析：`strip()` 和 `split()` 才是真正的主角

打开文件只是第一步。

真正的数据处理往往发生在：

```python
raw text
↓
parse
↓
structured data
```

这个过程中。

---

### 3.1 为什么经常看到 `line.strip()`

假设文件：

```python
ATGCGT
GGCAAT
TTAACC
```

执行：

```python
with open("sequences.txt") as f:
    for line in f:
        print(repr(line))
```

输出：

```text
'ATGCGT\n'
'GGCAAT\n'
'TTAACC\n'
```

每一行后面有：`\n`。因此，经常写：

```python
line = line.strip()
```

```python
with open("sequences.txt") as f:
    for line in f:
        line = line.strip()
        print(repr(line))
```

输出：

```text
'ATGCGT'
'GGCAAT'
'TTAACC'
```

前面 第 3 章 已经认识过 `strip()`。

现在终于看到它为什么在真实文件处理中如此常见。

一个非常典型的模式就是：

```python
with open("sequences.txt") as f:
    for line in f:
        line = line.strip()

        if line == "":
            continue

        print(line)
```

输出：

```text
ATGCGT
GGCAAT
TTAACC
```

意思是：

```python
逐行读取
↓
去掉换行等首尾空白
↓
跳过空行
↓
处理真正的数据
```

---

### 3.2 `split()`：把一行文本拆成字段

真实文件通常不是：

```python
ATGCGT
```

这么简单。

比如一个 tab-separated 文件：

seq1    ATGCGT \
seq2    GGCAAT \
seq3    TTAACC

这里实际上是：

seq1\tATGCGT \
seq2\tGGCAAT \
seq3\tTTAACC

\t 表示 tab。

逐行读取：

```python
with open("sequences.tsv") as f:
    for line in f:
        line = line.strip()

        seq_id, seq = line.split("\t")

        print(seq_id, seq)
```

输出：

```text
seq1 ATGCGT
seq2 GGCAAT
seq3 TTAACC
```

对于：

```python
seq1    ATGCGT
```

执行：

```python
line.split("\t")
```

输出：

```text
['seq3', 'TTAACC']
```

得到：

```python
["seq1", "ATGCGT"]
```

输出：

```text
['seq1', 'ATGCGT']
```

然后利用 第 4 章 学过的 unpacking：

```python
seq_id, seq = line.split("\t")
```

于是：

```python
seq_id → "seq1"
seq    → "ATGCGT"
```

到这里你应该会发现：

>前面那些看起来零散的 Python 基础，现在开始真正组合起来了。

```python
string
+
split
+
list
+
unpacking
+
for
+
function
+
file IO
```

---

### 3.3 文件中的数字首先也是 string

这是 R 用户尤其值得注意的一点。

假设文件：

```python
seq1    ATGCGT    6
seq2    GGCAAT    6
```

读取：

```python
seq_id, seq, length = line.strip().split("\t")
```

此时length不是6：这个integer，而是："6"。也就是`type(length)`得到`str`。

如果后面需要数学计算：

`length = int(length)`

这正好回到 第 2 章：

文件本身只保存文本 \
↓ \
Python 读取成 str \
↓ \
根据数据含义做类型转换

以后读：

VCF \
BED \
GFF

时你会不断遇到这个过程。

---

## 9.4 写文件：分析结果怎样保存下来？

读取：`f.read()` \
写入：`f.write()`

例如：

```python
with open("output.txt", "w") as f:
    f.write("ATGCGT")
```

文件就会包含：

```python
ATGCGT
```

---

### 4.1 `write()`不会自动加换行

假设：

```python
with open("output.txt", "w") as f:
    f.write("seq1")
    f.write("seq2")
```

结果是：

```python
seq1seq2
```

如果需要换行：

```python
with open("output.txt", "w") as f:
    f.write("seq1\n")
    f.write("seq2\n")
```

得到：

```python
seq1
seq2
```

这一点非常简单，但也是文件输出最常见的小错误之一。

---

### 4.2 输出 tab-separated table

例如：

```python
seq_id = "seq1"
seq = "ATGCGT"
length = len(seq)
```

可以写：

```python
with open("output.tsv", "w") as f:
    f.write(f"{seq_id}\t{seq}\t{length}\n")
```

结果：

```python
seq1    ATGCGT    6
```

这里第一次真正把前面学过的：

```python
f-string
+
\t
+
\n
+
write
```

连接起来。

---

### 4.3`print(..., file=f)` 也可以写文件

Python 还有一种非常方便的写法：

```python
with open("output.txt", "w") as f:
    print("seq1", file=f)
    print("seq2", file=f)
```

得到：

```python
seq1
seq2
```

因为 `print()` 默认自动换行。

甚至：

```python
with open("output.tsv", "w") as f:
    print(seq_id, seq, length, sep="\t", file=f)
```

也可以生成 tab-separated 行。

所以：

```python
f.write(...)
```

和：

```python
print(..., file=f)
```

都很常见。

初期你可以这样理解：

```python
write
→ 对具体写入的字符串控制更直接

print(..., file=f)
→ 输出人类可读的文本非常方便
```

---

## 9.5 `pathlib`：不要靠字符串拼文件路径

到目前为止我们一直写：

```python
"sequence.txt"
```

输出：

```text
'sequence.txt'
```

但真实项目可能是：

```python
project/
├── data/
│   ├── raw/
│   │   └── reads.fastq
│   └── genome.fa
├── results/
└── scripts/
```

过去常见的写法可能是：

```python
filename = "reads.fastq"

path = "data/raw" + filename
```

现代 Python 更推荐：

```python
from pathlib import Path
```

然后：

```python
path = Path("data") / "raw" / "reads.fastq"

print(path)
```

输出：

```text
data\raw\reads.fastq
```

这也是这节课非常值得养成的习惯。

---

### 5.1 `Path` 表示一个路径

```python
from pathlib import Path

path = Path("data/genome.fa")

type(path)
```

输出：

```text
<class 'pathlib.WindowsPath'>
```

现在 `path` 不是普通 string。

它表示：

>**文件系统中的一个路径。**

可以：

```python
path.name
```

输出：

```text
'genome.fa'
```

```python
path.stem
```

输出：

```text
'genome'
```

```python
path.suffix
```

输出：

```text
'.fa'
```

```python
path.parent
```

输出：

```text
WindowsPath('data')
```

非常适合科研脚本。

---

### 5.2 `/` 在 `Path` 中表示拼接路径

这是第一次看到`/`不是除法。

例如：

```python
data_dir = Path("data")

path = data_dir / "genome.fa"

print(path)
```

输出：

```text
data\genome.fa
```

如果：

```python
sample = "sample01"
```

可以：

```python
path = Path("results") / f"{sample}.txt"

path
```

输出：

```text
WindowsPath('results/sample01.txt')
```

以后批量处理几十个 sample 时非常自然。

---

### 5.3 判断文件是否存在

```python
path.exists()
```

输出：

```text
False
```

返回`True`或`False`。

判断它是否是文件:

```python
path.is_file()
```

输出：

```text
False
```

判断是否为目录。

```python
from pathlib import Path

path = Path("data/genome.fa")

if not path.exists():
    raise FileNotFoundError(f"File not found: {path}")
```

---

### 5.4 当前工作目录：一个非常重要的概念

运行：

```python
Path.cwd()
```

输出：

```text
WindowsPath('D:/project/rosalind/_bookbuild/runtime')
```

可以查看：

```python
current working directory
```

也就是：

>Python 当前把哪里当作“当前位置”。

假设：

```python
Path.cwd()
```

输出：

```text
WindowsPath('D:/project/rosalind/_bookbuild/runtime')
```

是：

```python
/home/user/project
```

那么：

```python
Path("data/genome.fa")
```

输出：

```text
WindowsPath('data/genome.fa')
```

实际指向：

```python
/home/user/project/data/genome.fa
```

所以 relative path：

```python
data/genome.fa
```

本质上依赖：

```python
current working directory
```

这也是为什么初学 Python 时经常会遇到：

```python
FileNotFoundError
```

明明“文件就在那个文件夹里”。

问题往往不是文件不存在，而是：

>**Python 当前工作的目录不是你以为的目录。**

遇到这种情况，第一件事应该是：

```python
from pathlib import Path

print(Path.cwd())
```

输出：

```text
<当前目录>
```

确认自己究竟在哪里。

这个习惯以后非常有用。

---

## 9.6 把前七章全部串起来：写一个真正的 sequence 文件处理程序

现在假设：

```python
sequences.tsv
```

内容：

```python
seq1	ATGCGT
seq2	GGCCAATT
seq3	ATATAT
```

我们的目标是：

1. 逐行读取

2. 得到 sequence ID 和 sequence

3. 计算 length

4. 计算 GC content

5. 保存到结果文件

先复用 第 8 章：

```python
def gc_content(seq):
    if len(seq) == 0:
        raise ValueError("Sequence is empty")

        gc = seq.count("G") + seq.count("C")
```

然后：

```python
from pathlib import Path


def analyze_sequences(input_path, output_path):
    input_path = Path(input_path)
    output_path = Path(output_path)

    with open(input_path, "r") as infile, open(output_path, "w") as outfile:

        outfile.write("seq_id\tlength\tgc_content\n")

        for line in infile:
            line = line.strip()

            if line == "":
                continue

            seq_id, seq = line.split("\t")

            length = len(seq)
            gc = gc_content(seq)

            outfile.write(
                f"{seq_id}\t{length}\t{gc}\n"
            )
```

调用：

```python
analyze_sequences(
    "sequences.tsv",
    "sequence_summary.tsv"
)
```

得到：

```python
seq_id    length    gc_content
seq1      6         0.5
seq2      8         0.5
seq3      6         0.0
```

这段代码值得认真看，因为它已经不是“Python 语法练习”了。

它拥有一个真正科研脚本的雏形：

```python
input file
    ↓
read
    ↓
parse
    ↓
function
    ↓
analysis
    ↓
output file
```

而且几乎所有东西你都已经学过。

---

#### 这里实际上串起了前七章

**String**

```python
line.strip()
line.split("\t")
```

输出：

```text
['seq3', 'TTAACC']
```

**Tuple unpacking**

```python
seq_id, seq = ...
```

**Condition**

```python
if line == "":
    continue
```

**Loop**

```python
for line in infile:
```

**Function**

```python
gc_content(seq)
```

**Exception**

```python
raise ValueError(...)
```

**f-string**

```python
f"{seq_id}\t{length}\t{gc}\n"
```

**File IO**

```python
with open(...)
```

**Path**

```python
Path(...)
```

这就是为什么前几课一直强调：

>不需要孤立地背方法。

真正重要的是知道这些工具什么时候组合起来。

---

#### 一个更健壮的 parser

科研文件不一定永远完美。

比如：

```python
seq1	ATGCGT
seq2	GGCCAATT
bad_line
seq3	ATATAT
```

如果直接：

```python
seq_id, seq = line.split("\t")
```

处理`bad_line`时就会报错。

我们现在已经有能力主动给出更清楚的信息：

```python
def read_sequences(path):
    sequences = {}

    with open(path) as f:
        for line_number, line in enumerate(f, start=1):
            line = line.strip()

            if line == "":
                continue

            fields = line.split("\t")

            if len(fields) != 2:
                raise ValueError(
                    f"Invalid format at line {line_number}"
                )

            seq_id, seq = fields

            sequences[seq_id] = seq

    return sequences
```

这里有一个很值得注意的新组合：

```python
for line_number, line in enumerate(f, start=1):
```

第 6 章 的 enumerate() 现在不再是在 list 上做练习，而是在真正的文件上发挥作用。

如果第 37 行坏掉：

```python
ValueError: Invalid format at line 37
```

显然比：

```python
ValueError: not enough values to unpack
```

更适合科研程序。

因为你马上知道应该去检查输入文件的哪一行。

---

#### R → Python 的几个对应关系

你可以暂时这样建立迁移关系：

| R               | Python                             |
| --------------- | ---------------------------------- |
| `readLines()`   | `f.read()` / `for line in f`       |
| `writeLines()`  | `f.write()` / `print(..., file=f)` |
| `strsplit()`    | `.split()`                         |
| `trimws()`      | `.strip()`                         |
| `file.exists()` | `Path.exists()`                    |
| `getwd()`       | `Path.cwd()`                       |
| `file.path()`   | `Path(...) / ...`                  |

但有一个区别很重要。

R 用户很容易直接想到：

```python
read.delim()
read.table()
readr::read_tsv()
```

然后整个文件变成 data frame。

Python 后面当然也有：

```python
pandas.read_csv()
```

但我们现在**故意先不使用 Pandas。**

因为对于：

```python
FASTA
FASTQ
VCF
GFF
SAM
```

理解：

```python
文件
→ line
→ field
→ parsing
```

本身就是很重要的能力。

尤其你后面需要写 genome assembly 和 sequence-processing code，这种思维比“会调用 `read_csv()`”重要得多。

---

#### 关于 genomics 大文件，现在先建立一个原则

假设`reads.fastq`有40GB。不要默认：

```python
text = f.read()
lines = f.readlines()
```

更应该想到：

```python
with open(path) as f:
    for line in f:
        ...
```

也就是`data streaming`的思维。

下一章我们就会进一步把它升级为：

```python
def read_fasta(path):
    ...
    yield ...
```

也就是：

```python
file iteration
+
parser
+
generator
```

从而可以做到：

```python
for seq_id, seq in read_fasta("genome.fa"):
    ...
```

即使文件非常大，也不必一次全部加载到内存。

不过 **generator 是 第 10–12 章** 的内容，这一章先把：

```python
path
open
file object
line
strip
split
write
```

真正掌握好。

---

## 练习

### 练习 1｜预测 `read()` 的结果

假设文件：`seq.txt`

内容：

`ATGCGT` \
`GGCAAT`

代码：

```python
with open("seq.txt") as f:
    x = f.read()

print(repr(x))
```

输出：

```text
'ATGCGTACGT'
```

假设文件最后也有一个正常换行符。

问：

`x` 是什么？\
`type(x)` 是什么？ \
`len(x)` 是多少？

x是：`ATGCGT\nGGCAAT\n`。`type(x)`是`str`，`len(x)`是14。


---

### 练习 2｜逐行读取并过滤空行

假设：`read.txt`。

内容：

ATGCGT \
\
GGCAAT \
ATNNGC \
\
TTAACC

要求读取所有非空行，并且过滤掉含 "N" 的 sequence。

最后得到：

```python
[
    "ATGCGT",
    "GGCAAT",
    "TTAACC"
]
```

输出：

```text
['ATGCGT', 'GGCAAT', 'TTAACC']
```

```python
def read_reads(infile):

    sequences = []

    with open(infile, "r") as f:
        for line in f:
            read = line.strip()

            if read == "":
                continue

            if "N" in read:
                continue

            sequences.append(read)

    return sequences

read_reads("reads.txt")
```

输出：

```text
['read1\tACGTACGT', 'read2\tTTTTGGGG']
```

```python
reads = []

with open("reads.txt") as f:
    for line in f:
        read = line.strip()

        if read == "":
            continue

        if "N" in read:
            continue

        reads.append(read)
```

```python
reads = []

with open("reads.txt") as f:
    for line in f:
        read = line.strip()

        if read != "" and "N" not in read:
            reads.append(read)
```

两种都可以。

第一种对复杂数据清洗通常更容易读。

---

### 练习 3｜用 Path 构建 sample 路径

给定：`sample = "sample01"`

希望建立：`project/data/sample01/reads.fastq`

要求使用 `pathlib`

然后分别得到：

`文件名` \
`suffix` \
`parent directory`

```python
sample = "sample01"

from pathlib import Path

file = (
    Path("project") / "data" / sample / "reads.fastq"
)

print(file.name)
print(file.suffix)
print(file.parent)
```

输出：

```text
reads.fastq
.fastq
project\data\sample01
```

---

### 练习 4｜解析一个 TSV 文件

假设：`sequences.tsv`

内容：

```python
seq1	ATGCGT
seq2	GGGAAA
seq3	ATATGC
```

写：`def read_sequences(path):`

要求返回：

```python
{
    "seq1": "ATGCGT",
    "seq2": "GGGAAA",
    "seq3": "ATATGC"
}
```

输出：

```text
{'seq1': 'ATGCGT', 'seq2': 'GGGAAA', 'seq3': 'ATATGC'}
```

```python
def read_sequences(path):

    sequences  = {}

    with open(path, "r") as f:
        for line in f:
            line = line.strip()

            if line == "":
                continue

            seq_id, seq  = line.split("\t")

            sequences[seq_id] = seq

    return sequences

read_sequences("sequences.tsv")
```

输出：

```text
{'seq1': 'ATGCGT', 'seq2': 'GGCAAT', 'seq3': 'TTAACC'}
```

---

### 练习 5｜给 parser 加上错误检查

继续使用：`read_sequences()`

现在要求：

1. 忽略空行

2. 每一行必须恰好有两个 tab-separated fields

3. sequence 只能包含：
>`A C G T N`

4. 如果格式错误，要告诉你是哪一行

```python
def read_sequences(path):
    sequences  = {}

    valid_bases = set("ATCGN")

    with open(path, "r") as f:
        for line_number, line in enumerate(f, start=1):
            line = line.strip()

            if line == "":
                continue

            fields = line.split("\t")

            if len(fields) != 2:
                raise ValueError(f"Invalid format at {line_number}")

            seq_id, seq = fields

            if not set(seq) <= valid_bases:
                raise ValueError(f"Invalid sequence at {line_number}")

            sequences[seq_id] = seq

    return sequences

read_sequences("sequences.tsv")
```

输出：

```text
{'seq1': 'ATGCGT', 'seq2': 'GGCAAT', 'seq3': 'TTAACC'}
```

---

### 练习 6｜综合题：生成 sequence summary

这是本章最值得完整写一遍的题。

输入：`sequences.tsv`

```python
seq1	ATGCGT
seq2	GGGAAA
seq3	ATATGC
seq4	CCCGGG
```

写：`def summarize_sequences(input_path, output_path):`

生成`summary.tsv`

要求内容：

```python
seq_id	length	gc_content
seq1	6	0.5
seq2	6	0.5
seq3	6	0.3333333333333333
seq4	6	1.0
```

要求复用：`gc_content()`

而不是在主函数中重新写一遍 GC 计算逻辑。

```python
from pathlib import Path

def gc_content(seq):
    if len(seq) == 0:
        raise ValueError("Sequence is empty")

    gc = seq.count("G") + seq.count("C")

    return gc / len(seq)


def summarize_sequences(input_path, output_path):
    input_path = Path(input_path)
    output_path = Path(output_path)

    if not input_path.exists():
        raise FileNotFoundError(f"Input file not found: {input_path}")

    with open(input_path,"r") as infile, open(output_path,"w") as outfile:

        outfile.write("seq_id\tlength\tgc_content\n")

        for line_number, line in enumerate(infile, start=1):

            line = line.strip()

            if line == "":
                continue

            fields = line.split("\t")

            if len(fields) != 2:
                raise ValueError(f"Invalid format at {line_number}")

            seq_id, seq = fields

            length = len(seq)
            gc = gc_content(seq)

            outfile.write(f"{seq_id}\t{length}\t{gc}\n")

summarize_sequences("sequences.tsv", "summary.tsv")


```

---

# 第 10 章　FASTA 解析与 generator：逐条处理大文件

## 10.1 FASTA 的真正结构：不要把它理解成“两行一组”

![图 2 FASTA 解析的状态机：header 开头，直到下一个 header；最后一个 record 要 flush](public/figures/fig02.svg)


先看最简单的 FASTA：

```text
>seq1
ATGCGT
>seq2
GGGAAA
```

直觉上可能会觉得：

```text
第 1 行 → header
第 2 行 → sequence

第 3 行 → header
第 4 行 → sequence
```

于是想写：

```python
header = ...
sequence = ...
```

甚至认为：

```text
FASTA = 每两行一个 record
```

这是一个非常危险的理解。

因为合法 FASTA 完全可能是：

```text
>seq1
ATGC
GTAC
GTAA
CCGG
>seq2
GGGA
AATT
```

这里：

```text
seq1
```

真正的 sequence 是：

```text
ATGCGTACGTAACCGG
```

也就是说 FASTA 的逻辑不是：

```text
header
sequence
header
sequence
```

而是：

```text
header
sequence line
sequence line
sequence line
...
下一个 header
```

所以真正的 record boundary 是：

> **遇到下一个以 ****`>`**** 开头的 header。**

---

### 1.1 FASTA record 的心智模型

例如：

```text
>seq1 some description
ATGCGT
AACCGG
TTAA
```

可以理解成：

```text
record
├── header
│   └── seq1 some description
└── sequence
    ├── ATGCGT
    ├── AACCGG
    └── TTAA
```

Parser 要做的是：

```text
"ATGCGT"
"AACCGG"
"TTAA"
```

组合成：

```python
"ATGCGTAACCGGTTAA"
```

输出：

```text
'ATGCGTAACCGGTTAA'
```

所以我们需要：

```text
当前 sequence ID
+
当前 sequence 的所有行
```

两个“状态”。

---

## 10.2 第一个 FASTA parser：先返回 dictionary

先暂时不考虑超大文件。

我们希望：

```text
sequences.fa
```

内容：

```text
>seq1
ATGCGT
AACCGG
>seq2
GGGAAA
>seq3
ATAT
GCGC
```

最后得到：

```python
{
    "seq1": "ATGCGTAACCGG",
    "seq2": "GGGAAA",
    "seq3": "ATATGCGC"
}
```

输出：

```text
{'seq1': 'ATGCGTAACCGG', 'seq2': 'GGGAAA', 'seq3': 'ATATGCGC'}
```

---

### 2.1 先观察每一行

```python
with open("sequences.fa") as f:
    for line in f:
        line = line.strip()
        print(repr(line))
```

输出：

```text
'>seq1'
'ATGCGTAACCGG'
'>seq2'
'GGGAAA'
'>seq3'
'ATATGCGC'
''
```

我们可以利用：

```python
line.startswith(">")
```

输出：

```text
False
```

判断当前是不是 header。

例如：

```python
if line.startswith(">"):
    ...
```

否则：

```python
else:
    ...
```

就是 sequence line。

---

## 10.3 Parser 为什么需要“记住当前状态”

假设现在程序读到：

```text
>seq1
```

我们需要记住：

```python
current_id = "seq1"
```

接下来看到：

```text
ATGCGT
```

不能立即结束 record，因为后面可能还有：

```text
AACCGG
```

所以还需要一个容器：

```python
sequence_parts = []
```

然后：

```python
sequence_parts.append("ATGCGT")
sequence_parts.append("AACCGG")
```

得到：

```python
[
    "ATGCGT",
    "AACCGG"
]
```

输出：

```text
['ATGCGT', 'AACCGG']
```

等到遇到：

```text
>seq2
```

我们终于知道：

> seq1 已经结束了。

于是：

```python
"".join(sequence_parts)
```

输出：

```text
'ATGCGTAACCGG'
```

得到：

```python
"ATGCGTAACCGG"
```

输出：

```text
'ATGCGTAACCGG'
```

然后保存：

```python
sequences[current_id] = "".join(sequence_parts)
```

再开始新的：

```python
current_id = "seq2"
sequence_parts = []
```

整个状态变化可以画成：

```text
>seq1
↓
current_id = "seq1"
sequence_parts = []

ATGCGT
↓
["ATGCGT"]

AACCGG
↓
["ATGCGT", "AACCGG"]

>seq2
↓
先保存 seq1
↓
current_id = "seq2"
sequence_parts = []
```

这就是 parser 的核心。

---

## 10.4 完整的 FASTA dictionary parser

```python
def read_fasta(path):
    sequences = {}

    currend_id = None
    sequences_parts = []

    with open(path) as f:
        for line in f:
            line = line.strip()

            if line == "":
                continue

            if line.startswith(">"):

                if current_id is not None:
                    sequences[current_id] = "".join(sequences_parts)

                currend_id = line[1:]
                sequences_parts = []

            else:
                sequences_parts.append(line)

    if current_id is not None:
        sequences[current_id] = "".join(sequences_parts)

    return sequences
```

这一段需要认真理解。

它第一次真正涉及：

> **parser state**

---

### 4.1 为什么是 `line[1:]`

如果：

```python
line = ">seq1"
```

那么：

```python
line[0]
```

输出：

```text
'>'
```

是：

```text
>
```

而：

```python
line[1:]
```

输出：

```text
'seq1'
```

就是：

```text
seq1
```

所以：

```python
current_id = line[1:]
```

把 `>` 去掉。

如果 header 是：

```text
>seq1 chromosome_1 gene_x
```

那么：

```python
line[1:]
```

输出：

```text
'seq1'
```

得到：

```text
seq1 chromosome_1 gene_x
```

现在我们暂时把整个 header 保存下来。

后面需要时，可以进一步拆：

```python
seq_id = line[1:].split()[0]
```

得到：

```text
seq1
```

---

## 10.5 一个非常容易漏掉的问题：最后一个 record

看看核心部分：

```python
if line.startswith(">"):

    if current_id is not None:
        sequences[current_id] = "".join(sequence_parts)

    current_id = line[1:]
    sequence_parts = []
```

你会发现：

> 当前 record 是在“遇到下一个 header”时才被保存的。

比如：

```text
>seq1
AAAA
>seq2
CCCC
>seq3
GGGG
```

当看到：

```text
>seq2
```

保存：

```text
seq1
```

看到：

```text
>seq3
```

保存：

```text
seq2
```

但是文件结束之后：

```text
seq3
```

后面没有新的 header。

所以如果我们不额外处理：

```python
if current_id is not None:
    sequences[current_id] = "".join(sequence_parts)
```

最后一个 sequence 就会消失。

这是 parser 中非常典型的：

> **end-of-file edge case**

以后写 parser 时应该经常问自己：

```text
“最后一个 record 是什么时候被处理的？”
```

---

## 10.6 为什么使用 list + `"".join()`，而不是不断 `+=`

我们现在用了：

```python
sequence_parts = []

sequence_parts.append(line)

sequence = "".join(sequence_parts)
```

你可能会问：

为什么不直接：

```python
sequence = ""
sequence += line
```

对于很小的 sequence：

```python
sequence += line
```

当然也能运行。

但 string 是：

> **immutable**

也就是说：

```python
sequence += line
```

本质上可能需要不断产生新的 string。

因此对于大量 sequence fragments，Python 中更典型的模式是：

```python
parts = []

parts.append(...)
parts.append(...)
parts.append(...)

result = "".join(parts)
```

类似：

```text
先收集 pieces
↓
一次 join
```

这个模式以后会反复出现。

---

## 10.7 给 FASTA parser 加验证

真实 parser 不应该默认输入永远正确。

例如错误文件：

```text
ATGCGT
>seq1
GGGAAA
```

sequence 出现在任何 header 之前。

或者：

```text
>
ATGCGT
```

header 是空的。

我们可以加强 parser：

```python
def read_fasta(path):
    sequences = {}

    current_id = None
    sequence_parts = []

    with open(path) as f:
        for line_number, line in enumerate(f, start=1):
            line = line.strip()

            if line == "":
                continue

            if line.startswith(">"):
                if current_id is not None:
                    sequences[current_id] = "".join(sequence_parts)

                current_id = line[1:].strip()

                if current_id == "":
                    raise ValueError(
                        f"Empty FASTA header at line {line_number}"
                    )

                sequence_parts = []

            else:
                if current_id is None:
                    raise ValueError(
                        f"Sequence before header at line {line_number}"
                    )

                sequence_parts.append(line)

    if current_id is not None:
        sequences[current_id] = "".join(sequence_parts)

    return sequences
```

这里 第 8 章 的：

```python
raise ValueError(...)
```

开始真正参与 parser 设计。

---

## 10.8 Dictionary parser 有什么问题？

我们的：

```python
read_fasta()
```

报错：

```text
TypeError: read_fasta() missing 1 required positional argument: 'path'  (第 1 行)
```

最终返回：

```python
{
    "seq1": "...",
    "seq2": "...",
    "seq3": "..."
}
```

输出：

```text
{'seq1': '...', 'seq2': '...', 'seq3': '...'}
```

对于一个：

```text
10 MB FASTA
```

可能完全没问题。

可是如果是：

```text
human genome FASTA
```

甚至更大的 metagenome assembly：

```text
20 GB
50 GB
100 GB
```

那么这个设计意味着：

```text
读取 seq1
↓
放进 dictionary

读取 seq2
↓
也放进 dictionary

读取 seq3
↓
继续放

...

整个 FASTA
↓
全部留在 memory
```

但假设我们的目的只是：

```text
计算每条 contig 的长度
```

其实没有必要把所有 sequence 同时留在内存。

我们真正希望：

```text
读到 contig1
↓
算长度
↓
完成

读到 contig2
↓
算长度
↓
完成
```

也就是：

> **一次产生一个 record。**

这就是 generator 的工作。

---

## 10.9 `yield`：第一次认识 generator

先不看 FASTA。

从一个非常小的例子开始。

普通 function：

```python
def get_numbers():
    return [1, 2, 3]
```

调用：

```python
numbers = get_numbers()
```

此时：

```python
numbers
```

输出：

```text
[1, 2, 3]
```

已经是：

```python
[1, 2, 3]
```

三个数字全部已经产生。

---

现在写：

```python
def generate_numbers():
    yield 1
    yield 2
    yield 3
```

调用：

```python
numbers = generate_numbers()
```

你可能以为：

```python
numbers
```

输出：

```text
<generator object generate_numbers at 0x0000028071E477F0>
```

会是：

```python
[1, 2, 3]
```

但实际上：

```python
type(numbers)
```

输出：

```text
<class 'generator'>
```

是：

```text
generator
```

真正使用：

```python
for number in numbers:
    print(number)
```

输出：

```text
1
2
3
```

才得到：

```text
1
2
3
```

---

## 10.10 `yield` 和 `return` 的关键区别

普通：

```python
return value
```

意味着：

```text
把 value 返回
↓
function 结束
```

而：

```python
yield value
```

意味着：

```text
产生一个 value
↓
暂停 function
↓
保留当前位置和状态
↓
下次继续
```

例如：

```python
def demo():
    print("A")
    yield 1

    print("B")
    yield 2

    print("C")
```

执行：

```python
g = demo()
```

此时甚至还没有打印：

```text
A
```

然后：

```python
next(g)
```

输出：

```text
A
1
```

输出：

```text
A
```

并得到：

```python
1
```

（示意，不运行）

程序暂停在：

```python
yield 1
```

第二次：

```python
next(g)
```

输出：

```text
B
2
```

从那里继续：

```text
B
```

然后产生：

```python
2
```

第三次：

```python
next(g)
```

报错：

```text
StopIteration:   (第 1 行)
```

继续：

```text
C
```

然后 generator 结束。

---

## 10.11 Generator 的真正心智模型

可以把普通 function 想成：

```text
function
↓
完成所有工作
↓
return 最终结果
```

而 generator：

```text
function
↓
做到一部分
↓
yield 一个结果
↓
暂停
          ↑
          │
调用者再次请求
          │
继续 ←─────
↓
yield 下一个结果
```

所以 generator 特别适合：

```text
很多数据
+
一次只需要一个
```

比如：

```text
FASTA records
FASTQ reads
VCF variants
SAM alignments
日志文件
大型 TSV
```

---

## 10.12 把 FASTA parser 改成 generator

现在我们不再返回：

```python
{
    "seq1": "...",
    "seq2": "...",
    ...
}
```

而希望：

```python
for seq_id, seq in read_fasta("genome.fa"):
    print(seq_id, len(seq))
```

每解析完一个 sequence，就：

```python
yield seq_id, seq
```

完整代码：

```python
def read_fasta(path):
    current_id = None
    sequence_parts = []

    with open(path) as f:
        for line_number, line in enumerate(f, start=1):
            line = line.strip()

            if line == "":
                continue

            if line.startswith(">"):
                if current_id is not None:
                    sequence = "".join(sequence_parts)

                    yield current_id, sequence

            current_id = line[1:].strip()

            if current_id == "":
                raise ValueError(f"Empty FASTA header at line {line_number}")

            sequence_parts = []

        else:
            if current_id is None:
                raise ValueError(f"Sequence before header at line {line_number}")

            sequence_parts.append(line)

    if current_id is not None:
        sequence = "".join(sequence_parts)

        yield current_id, sequence
```

这就是我们这一章最重要的一段代码。

---

## 10.13 Generator FASTA parser 究竟发生了什么？

假设：

```text
>seq1
AAAA
>seq2
CCCC
>seq3
GGGG
```

运行：

```python
for seq_id, seq in read_fasta("test.fa"):
    print(seq_id, seq)
```

输出：

```text
TGCGT 
GTTAACC 
```

程序大致经历：

```text
打开文件

读 >seq1
↓
记录 seq1

读 AAAA
↓
保存到 sequence_parts

读 >seq2
↓
seq1 已经完整
↓
yield ("seq1", "AAAA")
```

此时 parser：

> **暂停。**

调用者拿到：

```python
("seq1", "AAAA")
```

输出：

```text
('seq1', 'AAAA')
```

执行：

```python
print(...)
```

然后下一轮 `for` 再向 generator 请求 record。

Parser 从暂停位置继续：

```text
开始 seq2
↓
读 CCCC
↓
遇到 >seq3
↓
yield ("seq2", "CCCC")
```

如此继续。

所以内存中通常只需要保留：

```text
当前 record
```

而不是：

```text
所有 records
```

---

## 10.14 Streaming：为什么 generator 特别适合 genomics

假设一个 FASTA：

```text
50 GB
```

包含：

```text
2,000,000 contigs
```

如果：

```python
sequences = read_all_fasta(...)
```

返回 dictionary：

```text
50 GB 数据
↓
大量对象
↓
全部留在 RAM
```

可能根本不可行。

而 generator：

```python
for seq_id, seq in read_fasta(path):
    ...
```

则近似：

```text
磁盘
 ↓
当前 contig
 ↓
分析
 ↓
丢掉
 ↓
下一个 contig
```

这就是：

> **streaming**

要注意 generator 并不神奇地让 sequence 本身消失。

如果某一条 chromosome 本身：

```text
250 Mb
```

你仍然需要保存这一条 sequence 的内容。

但是你不再需要同时保存：

```text
所有 chromosome
```

这已经是巨大的差别。

---


## 10.15 一个真正实用的 FASTA streaming 分析

假设我们只想统计：

```text
sequence ID
length
GC content
```

完全不需要把整个 FASTA 保存成 dictionary。

可以：

```python
def gc_content(seq):
    if len(seq) == 0:
        raise ValueError("Sequence is empty")

    gc = seq.count("G") + seq.count("C")

    return gc / len(seq)

with open("summary.tsv", "w") as outfile:
    outfile.write("seq_id\tlength\tgc_content\n")

    for seq_id, seq in read_fasta("genome.fa"):
        length = len(seq)
        gc = gc_content(seq)

        outfile.write(f"{seq_id}\t{length}\t{gc}\n")
```

报错：

```text
ValueError: Sequence is empty  (第 3 行)
```

这里的数据流非常漂亮：

```text
genome.fa
   ↓
read_fasta()
   ↓
一个 sequence
   ↓
len / gc_content
   ↓
写 summary.tsv
   ↓
丢掉 sequence
   ↓
下一个
```

整个分析不需要：

```python
all_sequences = ...
```

这种变量。

这就是大型 sequencing workflow 非常重要的一种设计方式。

---

## 10.16 Generator 是 iterator，所以可以直接 `for`

第 6 章 我们已经用过：

```python
for x in something:
```

以前的：

```text
something
```

通常是：

```python
list
tuple
dict
string
file
```

现在 generator 也可以：

```python
for record in read_fasta(path):
    ...
```

因为 generator 是一种：

> **iterator**

你可以暂时这样建立关系：

```text
iterable
└── 可以被 for 遍历

iterator
└── 可以逐个产生下一个值

generator
└── 一种很方便的 iterator
```

现阶段不需要深入 Python iterator protocol。

只需要记住：

```python
yield
```

让 function 变成：

```text
generator function
```

调用它后得到：

```text
generator object
```

然后：

```python
for
```

会不断向它请求下一个结果。

---

## 10.17 Generator 只能走一次

这是一个很重要的特点。

```python
g = read_fasta("genome.fa")
```

第一次：

```python
for seq_id, seq in g:
    print(seq_id)
```

输出：

```text
TGCGTACGTAGCTAGCTAGCT
TTTGGGGCCCCAAAA
```

会遍历所有 sequence。

然后再：

```python
for seq_id, seq in g:
    print(seq_id)
```

通常什么都不会输出。

因为 generator 已经：

```text
exhausted
```

也就是已经走到结尾。

如果想重新读取：

```python
g = read_fasta("genome.fa")
```

重新创建一个 generator。

或者直接：

```python
for seq_id, seq in read_fasta("genome.fa"):
    ...
```

以后需要第二遍时再次：

```python
for seq_id, seq in read_fasta("genome.fa"):
    ...
```

---

## 10.18 不要随手 `list(generator)`，否则可能失去 streaming 优势

你当然可以：

```python
records = list(
    read_fasta("genome.fa")
)
```

得到：

```python
[
    ("seq1", "..."),
    ("seq2", "..."),
    ...
]
```

但是这意味着：

```text
generator
↓
所有 records
↓
list
↓
全部进入 memory
```

所以如果你写 generator 本来是为了处理：

```text
50 GB FASTA
```

然后马上：

```python
list(...)
```

那就基本把 streaming 的优势又取消了。

当然对于测试小文件：

```python
records = list(read_fasta("tiny.fa"))
```

非常方便。

关键不是：

```text
永远不能 list()
```

而是要知道：

> **你是在主动选择把所有结果 materialize 到 memory。**

---

---

# 第 11 章　FASTQ 与序列文件流水线

## 11.1 FASTQ：record boundary 又不一样了

![图 3 FASTQ 的四行结构与 quality 含义](public/figures/fig03.svg)


FASTA 的 record：

```text
>header
sequence...
```

FASTQ 的一个标准 record 通常是四行：

```text
@read1
ATGCGTAC
+
IIIIIIII
```

分别是：

```text
line 1 → header

line 2 → sequence

line 3 → +

line 4 → quality
```

连续 records：

```text
@read1
ATGCGT
+
IIIIII
@read2
GGCAAT
+
HHHHHH
```

所以 FASTQ parser 的逻辑和 FASTA 不完全相同。

FASTA：

```text
record 长度不固定
靠下一个 > 判断边界
```

FASTQ：

```text
通常一个 record = 4 行
```

因此它反而更适合用：

```python
readline()
```

一次读取四行。

---

## 11.2 一个最基础的 FASTQ parser

```python
def read_fastq(path):
    with open(path) as f:
        while True:
            header = f.readline()

            if header == "":
                break

            sequence = f.readline()
            plus = f.readline()
            quality = f.readline()

            header = header.strip()
            sequence = sequence.strip()
            plus = plus.strip()
            quality = quality.strip()

            yield header, sequence, quality
```

这里第一次在文件 parser 中真正使用：

```python
while True:
```

流程是：

```text
读 header
↓
如果 EOF → break
↓
读 sequence
↓
读 +
↓
读 quality
↓
yield 一个 read
↓
下一轮
```

---

## 11.3 为什么用 `header == ""` 判断 EOF，而不是 `strip() == ""`

这一点值得注意。

```python
f.readline()
```

在真正到达文件结尾时返回：

```python
""
```

输出：

```text
''
```

所以：

```python
if header == "":
    break
```

表示：

> 没有更多数据。

但如果文件中只是一个空行：

```python
"\n"
```

输出：

```text
'\n'
```

它并不等于：

```python
""
```

输出：

```text
''
```

这两个概念不同：

```text
"\n"
→ 文件里真的有一行，只是内容为空

""
→ EOF，没有任何字符可读
```

这也是为什么文件处理时：

```python
""
```

输出：

```text
''
```

具有特殊意义。

---

## 11.4 FASTQ parser 必须做验证

上面的 parser 太信任输入。

假设文件坏了：

```text
@read1
ATGCGT
+
```

quality 行没了。

我们的 parser 可能仍然产生一个奇怪的 record。

所以应该检查：

```python
def read_fastq(path):
    with open(path) as f:
        record_number = 0

        while True:
            header = f.readline()

            if header == "":
                break

            sequence = f.readline()
            plus = f.readline()
            quality = f.readline()

            recored_number += 1

            if(sequence == "" or plus == "" or quality == ""):
                raise ValueError(f"Incomplete FASTQ record {record_number}")


            header = header.strip()
            sequence = sequence.strip()
            plus = plus.strip()
            quality = quality.strip()

            if not header.startswith("@"):
                raise ValueError(F"Invalid FASTQ header in recored {record_number}")

            if not plus.startswith("+"):
                raise ValueError(F"Invalid FASTQ separator in recored {record_number}")

            if len(sequence) != len(quality):
                raise ValueError(f"Sequence/quality length mismatch in recored {record_number}")


            yield header, sequence, quality
```

现在 parser 已经相当像真正的数据工具了。

---

## 11.5 为什么 FASTQ 的 sequence 和 quality 长度必须相等？

例如：

```text
@read1
ATGCGA
+
IIIIII
```

sequence：

```text
A T G C G A
```

一共：

```text
6
```

quality：

```text
I I I I I I
```

也是：

```text
6
```

因为每一个 nucleotide 都对应一个 quality score。

所以：

```python
len(sequence) == len(quality)
```

应该成立。

如果：

```text
ATGCGA
```

对应：

```text
IIIII
```

只有 5 个 quality character，就说明 record 有问题。

因此：

```python
if len(sequence) != len(quality):
    raise ValueError(...)
```

是非常自然的 validation。

---

## 11.6 为什么这里 `yield header[1:], sequence, quality`

原始 header：

```text
@read1
```

和 FASTA 类似，我们往往不需要：

```text
@
```

所以：

```python
header[1:]
```

得到：

```text
read1
```

于是：

```python
for read_id, seq, qual in read_fastq("reads.fastq"):
    ...
```

非常自然。

---

## 11.7 FASTA 和 FASTQ parser 的差别

现在可以比较：

|               | FASTA                      | FASTQ                       |
| ------------- | -------------------------- | --------------------------- |
| header marker | `>`                        | `@`                         |
| sequence      | 可以跨多行                      | 常见格式中 record 内 sequence 为一行 |
| quality       | 没有                         | 有                           |
| record 边界     | 下一个 `>`                    | 四行 record                   |
| parser 关键状态   | 当前 header + sequence parts | 每次读取四行                      |
| 常见输出          | `(seq_id, seq)`            | `(read_id, seq, qual)`      |

所以：

> Parser 不是背一个固定模板。

真正重要的是：

```text
先理解文件格式
↓
找出 record boundary
↓
决定程序需要保存什么 state
↓
逐条产生 structured record
```

---

## 11.8 Parser 和 analysis 应该分开

一个非常值得现在建立的软件设计习惯是：

不要写：

```python
def read_fasta_and_calculate_gc_and_filter_and_write(...):
    ...
```

更推荐：

```python
def read_fasta(path):
    ...
```

只负责：

```text
FASTA
↓
Python records
```

然后：

```python
def gc_content(seq):
    ...
```

只负责：

```text
sequence
↓
GC content
```

最后主程序组合：

```python
for seq_id, seq in read_fasta(path):
    gc = gc_content(seq)
```

为什么？

因为同一个：

```python
read_fasta()
```

以后可以被不同任务复用。

比如：

```python
for seq_id, seq in read_fasta(path):
    print(seq_id, len(seq))
```

或者：

```python
for seq_id, seq in read_fasta(path):
    print(seq_id, gc_content(seq))
```

或者：

```python
for seq_id, seq in read_fasta(path):
    kmers = generate_kmers(seq, 31)
```

或者：

```python
for seq_id, seq in read_fasta(path):
    if len(seq) >= 1000:
        ...
```

Parser 不需要知道：

> “用户之后想对 sequence 做什么。”

它只负责：

```text
把格式解析正确。
```

这叫：

> **separation of concerns**

也是以后写科研软件非常重要的设计原则。

---

## 11.9 一个完整 pipeline：过滤短 contig 并写 FASTA

![图 4 generator 流水线：逐条产出，内存只占一条 record](public/figures/fig04.svg)


假设：

```text
assembly.fa
```

我们想保留：

```text
长度 >= 1000 bp
```

的 contig。

现在已经非常简单：

```python
def filter_fasta(input_path, output_path, min_length):
    with open(output_path, "w") as outfile:

        for seq_id, seq in read_fasta(input_path):

            if len(seq) < min_length:
                continue

            outfile.write(f">{seq_id}\n")

            outfile.write(f"{seq}\n")
```

调用：

```python
filter_fasta(
    "assembly.fa",
    "assembly.filtered.fa",
    1000
)
```

数据流：

```text
assembly.fa
↓
read_fasta
↓
一个 contig
↓
length filter
↓
写入 filtered.fa
↓
下一个 contig
```

注意这里甚至不需要：

```python
filtered_sequences = []
```

因为每一个通过过滤的 record 可以立即写入文件。

这就是：

```text
stream input
+
stream processing
+
stream output
```

---

## 11.10 FASTA sequence 输出时为什么有时要 wrap

我们刚才输出：

```python
outfile.write(f"{seq}\n")
```

于是 sequence 全部在一行。

例如：

```text
>chr1
ATGCGTACGTACGTACGTACGTACGT...
```

这在很多情况下是合法的。

但是很多 FASTA 文件会把 sequence 按：

```text
60 bp
80 bp
```

等长度换行。

例如：

```text
>seq1
ATGCGTACGT
AACCGGTTAA
GGCC...
```

现在我们已经有能力自己完成。

例如每 80 个字符：

```python
for i in range(0, len(seq), 80):
    outfile.write(
        seq[i:i + 80] + "\n"
    )
```

这里重新使用了：

```text
range
+
slicing
```

以前学到的内容又回来了。

---

## 11.11 写一个 `write_fasta_record()`

为了不让写 FASTA 的代码到处重复，可以单独封装：

```python
def write_fasta_record(outfile, seq_id, seq, width=80):
    outfile.write(f">{seq_id}\n")

    for i in range(0, len(seq), width):
        outfile.write(seq[i:i + width] + "\n")

```

然后过滤程序变成：

```python
def filter_fasta(input_path, output_path, min_length):
    with open(output_path, "w") as outfile:

        for seq_id, seq in read_fasta(input_path):

            if len(seq) < min_length:
                continue

            write_fasta_record(outfile, seq_id, seq)
```

结构明显更清楚：

```text
read_fasta
→ 负责读

filter_fasta
→ 负责决定留不留

write_fasta_record
→ 负责 FASTA 输出格式
```

---

## 11.12 不要默认 header 只有一个单词

真实 FASTA header 可能是：

```text
>NC_000001.11 Homo sapiens chromosome 1
```

如果：

```python
current_id = line[1:]
```

得到：

```text
NC_000001.11 Homo sapiens chromosome 1
```

如果只想要 identifier：

```python
current_id = line[1:].split()[0]
```

得到：

```text
NC_000001.11
```

这两个设计都可能是正确的。

关键是：

> **Parser 应该明确自己保留的是完整 header，还是第一个 identifier field。**

不要无意识地丢掉 metadata。

例如更清楚的设计可能是：

```python
header = line[1:].strip()
seq_id = header.split()[0]
```

然后决定：

```python
yield seq_id, seq
```

还是：

```python
yield header, seq
```

---

## 11.13 不要在 parser 里过度“清洗”数据

假设 FASTA sequence：

```text
atgcgt
```

你当然可以：

```python
sequence = sequence.upper()
```

但这属于一个设计决定。

Parser 是否应该：

```text
原样读取
```

还是：

```text
自动转 uppercase
```

没有永远唯一答案。

对于科研程序，更重要的是：

> **行为应该明确，而不是偷偷修改输入。**

例如：

```python
def read_fasta(path, uppercase=False):
    ...
```

然后：

```python
if uppercase:
    sequence = sequence.upper()
```

会比无条件修改更清楚。

现在不必立刻把 parser 设计得这么复杂，但需要开始有这种意识。

---

## 11.14 一个更完整的 FASTA generator

到目前为止，我们可以写成：

```python
from pathlib import Path

def read_fasta(path):
    path = Path(path)

    if not path.exists():
        raise FileNotFoundError(f"FASTA file no found: {path}")

    current_id = None
    sequence_parts = []

    with open(path, "r") as f:
        for line_number, line in enumerate(f, start=1):
            line = line.strip()

            if line == "":
                continue

            if line.startswith(">"):

                if current_id is not None:
                    sequence = "".join(sequence_parts)

                    yield current_id, sequence

                current_id = line[1:].strip()

                if current_id == "":
                    raise ValueError(f"Empty FASTA header at line {line_number}")

                sequence_parts = []

            else:
                if current_id is None:
                    raise ValueError(f"sequence before FASTA header at line {line_number}")

                sequence_parts.append(line)

    if current_id is not None:
        sequence = "".join(sequence_parts)

        yield current_id, sequence
```

调用

```python
for seq_id, seq in read_fasta("genome.fa"):
    print(seq_id, len(seq))
```

输出：

```text
chr1 22
chr2 16
```

这已经是一个真正有实用价值的 parser。

---

## 11.15 一个更完整的 FASTQ generator

```python
from pathlib import Path

def read_fastq(path):
    path = Path(path)

    if not path.exists():
        raise FileNotFoundError(f"FASTQ file no found: {path}")

    with open(path, "r") as f:
        record_number = 0

        while True:
            header = f.readline()

            if header == "":
                break

            sequence = f.readline()
            plus = f.readline()
            quality = f.readline()

            record_number += 1

            if(sequence == "" or plus == "" or quality == ""):
                raise ValueError(f"Incomplete FASTQ record {record_number}")

            header = header.strip()
            sequence = sequence.strip()
            plus = plus.strip()
            quality = quality.strip()

            if not header.startswith("@"):
                raise ValueError(f"Invalid FASTQ header in record {record_number}")

            if not plus.startswith("+"):
                raise ValueError(f"Invalid FASTQ separator in record {record_number}")

            read_id = header[1:]

            yield read_id, sequence, quality


```

```python
for read_id, seq, qual in read_fastq( "reads.fastq" ):
    print( read_id, len(seq) )
```

---

## 11.16 FASTQ quality 现在先当作 string

例如：

```text
IIIIII
```

目前：

```python
quality
```

只是：

```python
"IIIIII"
```

输出：

```text
'IIIIII'
```

我们暂时不解释：

```text
ASCII
Phred+33
quality score conversion
```

因为那会把这一章的重点从：

```text
parser + generator + streaming
```

带到 sequencing quality encoding。

现在只需要知道：

```text
每一个 quality character
↔
一个 nucleotide
```

所以：

```python
len(sequence) == len(quality)
```

是一个重要的格式检查。

---

## 11.17 `yield` 后面的值也可以是 tuple

我们写：

```python
yield seq_id, sequence
```

其实等价于产生：

```python
(seq_id, sequence)
```

所以：

```python
for record in read_fasta(path):
    print(record)
```

得到：

```text
('seq1', 'ATGC...')
('seq2', 'GGAA...')
```

然后：

```python
for seq_id, sequence in read_fasta(path):
```

只是再次使用：

> tuple unpacking

也就是说：

```text
yield
+
tuple
+
for
+
unpacking
```

又组合起来了。

---

## 11.18 `next()`：手动看看 generator 怎样工作

假设：

```python
g = read_fasta("tiny.fa")
```

可以：

```python
first = next(g)
```

得到：

```python
("seq1", "ATGCGT")
```

输出：

```text
('seq1', 'ATGCGT')
```

再：

```python
second = next(g)
```

报错：

```text
StopIteration:   (第 1 行)
```

得到：

```python
("seq2", "GGGAAA")
```

输出：

```text
('seq2', 'GGGAAA')
```

如果没有更多结果，再：

```python
next(g)
```

报错：

```text
StopIteration:   (第 1 行)
```

（示意，不运行）

会出现：

```text
StopIteration
```

通常你不需要自己处理它。

因为：

```python
for
```

已经自动帮你处理。

也就是说：

```python
for record in generator:
    ...
```

本质上不断做类似：

（示意，不运行）

```text
next
next
next
...
```

直到：

```text
StopIteration
```

---

## 11.19 Generator 让 pipeline 非常自然

有了：

```python
read_fasta()
```

报错：

```text
TypeError: read_fasta() missing 1 required positional argument: 'path'  (第 1 行)
```

之后，可以直接：

```python
for seq_id, seq in read_fasta("assembly.fa"):

    if len(seq) < 1000:
        continue

    gc = gc_content(gc)

    print(seq_id, len(seq), gc)
```

甚至可以把不同处理阶段继续拆开。

例如：

```python
def long_sequences(records, min_length):
    for seq_id, seq in records:
        if len(seq) >= min_length:
            yield seq_id, sqe
```

于是：

```python
records = read_fasta("assembly.fa")

records = long_sequences(
    records,
    min_length=1000
)

for seq_id, seq in records:
    print(seq_id)
```

数据像水一样流过：

```text
FASTA
↓
read_fasta
↓
long_sequences
↓
analysis
```

这种设计以后在：

```text
genomics
data engineering
command-line pipelines
```

里都会不断遇到。

---

## 11.20 Generator 并不意味着“代码一定更快”

需要纠正一个容易产生的误解：

```text
generator
≠
自动运行更快
```

它最大的优势通常是：

```text
memory efficiency
+
lazy evaluation
+
streaming
```

例如：

```python
list(range(100000000))
```

输出：

```text
[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 7…（截断）
…（截断）
```

需要把大量 integer 全部放进 memory。

而：

```python
range(100000000)
```

输出：

```text
range(0, 100000000)
```

本身不会生成一个装满一亿个 integer 的 list。

Generator 也类似：

```text
需要一个
↓
才产生一个
```

这叫：

> **lazy evaluation**

它可能改善整体 workflow，但重点不是“神奇加速”，而是：

> **不提前计算和储存所有结果。**

---

## 11.21 R → Python：generator 可以怎样理解？

R 里很多常见 workflow 更偏：

```text
读取完整 object
↓
vector / dataframe
↓
操作整个 object
```

Python generator 的思路更接近：

```text
建立一个数据流
↓
调用者需要下一个
↓
才产生下一个
```

所以不要强行寻找一个：

```text
R generator = Python generator
```

的一对一对应。

真正值得建立的新思维是：

```text
不是所有数据都必须先完整存在内存里，
然后程序才能开始分析。
```

这对 genomics 尤其重要。

---

---

# 第 12 章　阶段实战：FASTA summary 与练习

## 12.1 本章综合程序：FASTA summary

现在把 第 2–12 章 串起来。

目标：

```text
input:
assembly.fa

output:
assembly_summary.tsv
```

输出：

```text
seq_id    length    gc_content
contig1   18342     0.4832
contig2   9271      0.5011
...
```

代码：

```python
from pathlib import Path

def gc_content(seq):
    if len(seq) == 0:
        raise ValueError("Sequence is Empty")

    gc = seq.count("C") + seq.count("G")

    return gc / len(seq)


def read_fasta(path):
    path = Path(path)

    if not path.exists():
        raise FileNotFoundError(f"FASTA file not found: {path}")

    current_id = None
    sequence_parts = []

    with open(path) as f:
        for line_number, line in enumerate(f, start=1):
            line = line.strip()

            if line == "":
                continue

            if line.startswith(">"):
                if current_id is not None:
                    yield current_id, "".join(sequence_parts)

                current_id = line[1:].strip()

                if current_id == "":
                    raise ValueError(f"Empty FASTA header at line {line_number}")

                sequence_parts = []

            else:
                if current_id is None:
                    raise ValueError(f"Sequence before header at line {line_number}")

                sequence_parts.append(line)

    if current_id is not None:
        yield(current_id, "".join(sequence_parts))

def summarize_fasta(input_path, output_path):
    with open(output_path, "w") as outfile:

        outfile.write("seq_id\tlength\tgc_content\n")

        for seq_id, seq in read_fasta(input_path):
            outfile.write(
                f"{seq_id}\t"
                f"{len(seq)}\t"
                f"{gc_content(seq)}\n"
            )
```

```python
summarize_fasta( "genome.fa", "genome_summary.tsv" )
```

这段程序已经非常接近一个小型真实 bioinformatics tool。

---


## 12.2 这里串起了前九章

### String

```python
line.strip()
line.startswith(">")
"".join(...)
```

### List

```python
sequence_parts = []
sequence_parts.append(line)
```

### Tuple

```python
yield seq_id, seq
```

### Unpacking

```python
for seq_id, seq in read_fasta(...):
```

### Condition

```python
if line.startswith(">"):
```

### Loop

```python
for line in f:
```

和：

```python
while True:
```

### `continue` / `break`

```python
continue
break
```

### Function

```python
gc_content()
read_fasta()
summarize_fasta()
```

报错：

```text
TypeError: gc_content() missing 1 required positional argument: 'seq'  (第 1 行)
```

### Exception

```python
raise ValueError(...)
raise FileNotFoundError(...)
```

### File IO

```python
with open(...)
```

### Path

```python
Path(...)
```

### Generator

```python
yield
```

这已经不是孤立语法了。

它们开始形成：

```text
真实数据处理程序
```

---


## 12.3 本章的 8 个心智模型

### ① Parser 的核心不是 `split()`

第 9 章 的 TSV：

```text
一行 = 一个 record
```

所以：

```python
split()
```

就够了。

但 FASTA 告诉我们：

```text
record 可以跨很多行
```

真正的 parser 必须：

```text
识别 record boundary
+
保存 state
+
组装完整 record
```

---

### ② FASTA 绝对不要默认“两行一个 record”

错误模型：

```text
header
sequence
header
sequence
```

正确模型：

```text
header
sequence line
sequence line
...
next header
```

sequence 的结束由：

```text
下一个 >
```

决定。

---

### ③ 最后一个 record 必须单独考虑

当 record 通过：

```text
遇到下一个 header
```

才结束时，一定要问：

```text
文件最后一个 record 怎么办？
```

所以经常会出现：

```python
if current_id is not None:
    yield ...
```

放在 loop 之后。

---

### ④ `yield` 不等于 `return`

```python
return
```

是：

```text
返回
+
结束 function
```

而：

```python
yield
```

是：

```text
产生一个结果
+
暂停
+
以后继续
```

---

### ⑤ Generator 的核心是 lazy + streaming

不是：

```text
先把所有结果算出来
```

而是：

```text
需要一个
↓
产生一个
```

这对 genomics 大文件尤其重要。

---

### ⑥ `list(generator)` 会把结果重新全部放进 memory

```python
list(read_fasta(...))
```

不是错误。

但必须知道它意味着：

```text
streaming
↓
materialize everything
```

所以大型数据中要有意识地决定是否这么做。

---

### ⑦ Parser 和 analysis 分开

推荐：

```python
read_fasta()
gc_content()
filter_fasta()
```

报错：

```text
TypeError: read_fasta() missing 1 required positional argument: 'path'  (第 1 行)
```

而不是一个巨大的：

```python
read_and_parse_and_filter_and_calculate_and_write()
```

这样不同组件可以自由组合。

---

### ⑧ FASTA 与 FASTQ 的 parser 逻辑来自文件格式本身

FASTA：

```text
寻找下一个 >
```

FASTQ：

```text
读取四行 record
```

所以写 parser 的第一步永远应该是：

```text
先理解文件 specification
```

而不是先开始写 Python。

---


## 12.4 阶段小结：跨过第二道门

前面的课程可以大致分成：

```text
第 2–6 章
Python 基本数据结构与控制流
```

然后：

```text
第 7–8 章
Function
scope
exception
程序组织
```

接着：

```text
第 9 章
disk ↔ Python
文件与路径
```

而现在：

```text
第 10–12 章
真实 bioinformatics record
+
parser
+
generator
+
streaming
```

此时你已经可以自己写：

```text
FASTA parser
FASTQ parser
sequence filter
sequence summary
large-file streaming workflow
```

而完全没有使用：

```python
Biopython
pandas
```

这不是因为这些 library 不好。

恰恰相反，后面应该使用它们。

但现在自己写过 parser 之后，再看到：

```python
SeqIO.parse(...)
```

你会知道它在替你解决什么问题，而不是把 library 当成一个黑箱。

---

下一章可以自然进入：

```text
第 14 章
Module / import / package
+
把自己的 bioinformatics functions
从一个越来越长的脚本中拆出去
```

也就是把现在已经有的：

```python
gc_content()
generate_kmers()
read_fasta()
read_fastq()
write_fasta_record()
```

报错：

```text
TypeError: gc_content() missing 1 required positional argument: 'seq'  (第 1 行)
```

从：

```text
一个 notebook / 一个巨大 .py
```

逐渐组织成：

```text
functions.py
parsers.py
analysis.py
main.py
```

并真正理解：

```python
import
from ... import ...
__name__
if __name__ == "__main__":
```

为什么科研 Python 项目几乎一定会走到这一步。

## 练习


---

### 练习 1｜预测 FASTA parser 的输出

文件：

```text
test.fa
```

内容：

```text
>seq1
ATGC
GTAA
>seq2
CCGG
```

执行：

```python
for seq_id, seq in read_fasta("test.fa"):
    print(seq_id, seq, len(seq))
```

输出：

```text
seq1 ATGCGT 6
seq2 GGTTAACC 8
```

问输出是什么？

#### 答案

第一个 record：

```text
ATGC
GTAA
```

需要拼接成：

```text
ATGCGTAA
```

长度：

```text
8
```

第二个：

```text
CCGG
```

长度：

```text
4
```

因此：

```text
seq1 ATGCGTAA 8
seq2 CCGG 4
```

这里最重要的是：

> FASTA 的换行通常不是 sequence 本身的一部分。

---

### 练习 2｜找出 parser bug

下面 parser 有问题：

```python
def read_fasta(path):
    current_id = None
    parts = []

    with open(path) as f:
        for line in f:
            line = line.strip()

            if line.startswith(">"):
                if current_id is not None:
                    yield current_id, "".join(parts)

                current_id = line[1:]
                parts = []

            else:
                parts.append(line)
```

对于：

```text
>seq1
AAAA
>seq2
CCCC
```

它只会产生：

```text
seq1
```

为什么？

应该怎样修改？

#### 答案

因为 record 是在：

```text
遇到下一个 header
```

时才：

```python
yield
```

所以：

```text
seq1
```

在遇到：

```text
>seq2
```

时会被产生。

但是：

```text
seq2
```

后面没有第三个 header。

文件直接结束了。

因此需要在 loop 之后：

```python
if current_id is not None:
    yield current_id, "".join(parts)
```

完整修复：

```python
def read_fasta(path):
    current_id = None
    parts = []

    with open(path) as f:
        for line in f:
            line = line.strip()

            if line.startswith(">"):
                if current_id is not None:
                    yield current_id, "".join(parts)

                current_id = line[1:]
                parts = []

            else:
                parts.append(line)

    if current_id is not None:
        yield current_id, "".join(parts)
```

这是 parser 中非常典型的：

```text
last-record problem
```

（示意，不运行）

---

### 练习 3｜只打印长度超过 1000 bp 的 contig

假设已经有：

```python
read_fasta()
```

报错：

```text
TypeError: read_fasta() missing 1 required positional argument: 'path'  (第 1 行)
```

要求：

```text
读取 assembly.fa
只输出 length >= 1000 的 sequence ID 和 length
```

不要把所有 sequence 放入 list。

```python
for seq_id, seq in read_fasta("assembly.fa"):
    if len(seq) > 1000:
        print(seq_id, len(seq))
```

---

### 练习 4｜计算 FASTA 中 sequence 的数量

要求写：

```python
def count_sequences(path):
    ...
```

利用：

```python
read_fasta()
```

报错：

```text
TypeError: read_fasta() missing 1 required positional argument: 'path'  (第 1 行)
```

不要再重新解析一次 FASTA 格式。

### 答案

```python
def count_sequences(path):
    count = 0

    for seq_id, seq in read_fasta(path):
        count += 1

    return count
```

调用：

```python
n = count_sequences("genome.fa")
```

也可以：

```python
def count_sequences(path):
    return sum(
        1
        for _ in read_fasta(path)
    )
```

不过第二种涉及 generator expression。

现在能看懂即可，不要求优先这样写。

第一种更适合当前阶段。

---

### 练习 5｜找到最长 contig

要求：

```python
def longest_sequence(path):
    ...
```

返回：

```python
(seq_id, sequence)
```

输出：

```text
('seq2', '>SEQ1>SEQ1>SEQ1')
```

例如：

```text
>seq1
AAAA
>seq2
CCCCCCCC
>seq3
GGG
```

返回：

```python
("seq2", "CCCCCCCC")
```

输出：

```text
('seq2', 'CCCCCCCC')
```

不能把整个文件先变成 dictionary。

### 答案

```python
def longest_sequence(path):
    longest_id = None
    longest_seq = ""

    for seq_id, seq in read_fasta(path):

        if len(seq) > len(longest_seq):
            longest_id = seq_id
            longest_seq = seq

    if longest_id is None:
        raise ValueError(
            "FASTA file contains no sequences"
        )

    return longest_id, longest_seq
```

这里虽然整个 FASTA 可以很大，但程序只保留：

```text
当前 sequence
+
目前发现的最长 sequence
```

而不是所有 sequence。

这就是 streaming algorithm 的一个典型例子。

---

### 练习 6｜写一个 FASTA filter

要求：

```python
def filter_fasta(
    input_path,
    output_path,
    min_length
):
    ...
```

只保留：

```text
len(seq) >= min_length
```

的 sequence。

输出要求 sequence 每行最多：

```text
60 bp
```

#### 答案

```python
def filter_fasta(input_path, output_path, min_length, width = 60):
    with open(output_path, "w") as outfile:
        for seq_id, seq in read_fasta(input_path):
            if len(seq) >= min_length:

                outfile.write(f">{seq_id}\n")

                for i in range(0, len(seq), width):
                    outfile.write(seq[i:i + width] + "\n")

```

```python
def write_fasta_record(outfile, seq_id, seq, width=60):
    outfile.write(f">{seq_id}\n")

    for i in range(0, len(seq), width):
        outfile.write(seq[i:i + width] + "\n")

def filter_fasta(input_path, output_path, min_length):
    with open(output_path, "w") as outfile:

        for seq_id, seq in read_fasta(input_path):
            if len(seq) < min_length:
                continue

            write_fasta_record(outfile,seq_id,seq)
```

### 练习 7｜判断下面代码是否仍然是 streaming

代码 1：

```python
for seq_id, seq in read_fasta(
    "genome.fa"
):
    print(seq_id)
```

输出：

```text
chr1
chr2
```

代码 2：

```python
records = list(
    read_fasta("genome.fa")
)

for seq_id, seq in records:
    print(seq_id)
```

输出：

```text
chr1
chr2
```

哪一个保持了 generator 的主要 memory 优势？

#### 答案

代码 1：

```python
for seq_id, seq in read_fasta(...):
```

保持 streaming。

大致：

```text
产生一个
↓
处理一个
↓
继续下一个
```

代码 2：

```python
records = list(read_fasta(...))
```

会首先把 generator 中的所有结果收集成：

```python
list
```

因此：

```text
所有 sequence
↓
同时进入 memory
```

所以对于大型 FASTA：

```python
list(read_fasta(...))
```

通常会失去 generator 最重要的 memory advantage。

但对于小测试文件：

```python
list(...)
```

仍然非常方便。

---

### 练习 8｜FASTQ parser

假设：

```text
reads.fastq
```

内容：

```text
@read1
ATGCGT
+
IIIIII
@read2
GGCA
+
HHHH
```

要求：

```python
for read_id, seq, qual in read_fastq(...):
    ...
```

依次产生：

```python
("read1", "ATGCGT", "IIIIII")

("read2", "GGCA", "HHHH")
```

输出：

```text
('read2', 'GGCA', 'HHHH')
```

并检查：

```text
header 以 @ 开头
第三行以 + 开头
sequence 与 quality 长度一致
```

```python
def read_fastq(path):
    path = Path(path)

    with open(path) as f:
        record_number = 0

        while True:
            header = f.readline()

            if header == "":
                break

            sequence = f.readline()
            plus = f.readline()
            quality = f.readline()

            record_number += 1

            if (sequence == "" or plus == "" or quality == ""):
                raise ValueError(f"Incomplete FASTQ record {record_number}")

            header = header.strip()
            sequence = sequence.strip()
            plus = plus.strip()
            quality = quality.strip()

            if not header.startswith("@"):
                raise ValueError(f"Invalid header in FASTQ record {record_number}")

            if not plus.startswith("+"):
                raise ValueError(f"Invalid separator in FASTQ record {record_number}")

            if len(sequence) != len(quality):
                raise ValueError(f"Sequence/quality length mismatch in FASTQ record {record_number}")

            yield (header[1:], sequence, quality)
```

```python
for read_id, seq, qual in read_fastq("reads.fastq"):
    print(read_id, seq, qual)
```

### 练习 9｜综合题：统计 FASTQ reads

写：

```python
def summarize_fastq(
    input_path,
    output_path
):
    ...
```

输入：

```text
@read1
ATGCGT
+
IIIIII
@read2
GGGG
+
HHHH
@read3
ATATAT
+
JJJJJJ
```

输出：

```text
read_id	length	gc_content
read1	6	0.5
read2	4	1.0
read3	6	0.0
```

要求：

```text
复用 read_fastq()
复用 gc_content()
逐条读取
不要把全部 reads 放入 list
```

```python
def summarize_fasta(input_path, output_path):
    with open(output_path, "w") as outfile:
        outfile.write(f"read_id\tlength\tgc_content\n")

        for read_id, seq, qual in read_fastq(input_path):
            length = len(seq)
            gc = gc_content(seq)

            outfile.write(f"{read_id}\t{length}\t{gc}\n")
```

### 练习 10｜本章最重要的思考题

下面两种程序设计：

#### 设计 1

```python
sequences = read_all_fasta("assembly.fa")

for seq_id, seq in sequences.items():
    ...
```

#### 设计 2

```python
for seq_id, seq in read_fasta(
    "assembly.fa"
):
    ...
```

什么时候设计 1 可能更合适？

什么时候设计 2 更合适？

#### 答案

如果：

```text
文件很小
+
后续需要反复随机访问 sequence
```

例如：

```python
sequences["seq37"]
```

或者同一批 sequences 要被重复使用很多次，那么 dictionary：

```python
{
    seq_id: sequence
}
```

输出：

```text
{'chr2': '>SEQ1>SEQ1>SEQ1'}
```

可能非常方便。

因为数据已经全部存在 memory。

---

如果：

```text
文件很大
+
通常每条 sequence 只处理一次
```

例如：

```text
计算长度
计算 GC
过滤
统计
写新文件
```

那么 generator：

```python
for seq_id, seq in read_fasta(...):
```

通常更适合。

所以并不是：

```text
generator 永远比 dictionary 好
```

真正的判断标准是：

```text
数据规模
+
访问方式
+
后续任务
+
内存需求
```

这其实已经开始进入：

> **程序设计与算法选择**

而不仅仅是 Python syntax。

---

---

# 第 13 章　正则表达式：从 FASTA header 到 GFF 属性

第 12 章结束时，你已经能逐行读 FASTA，并让解析器（parser）正确分块；但分块只是第一步，真实文件里的字段还挤在同一行里。`>chr1 description [gene=TP53] [length=19149]`、注释文件里的 `ID=gene1;Name=TP53`、变异文件里的 `DP=42;AF=0.5`，都在要求你从一行文本中按形状取出若干字段。本章把正则表达式（regular expression，regex）当作一把“按模式取字段”的刀：它用模式（pattern）描述“文本长什么样”，而不是描述“从第几个字符切”。

## 13.1 为什么需要正则：`split()` 处理不了的真实 header

FASTA 头（FASTA header）以 `>` 开头，第一段通常是序列 ID，后面可以跟自由描述和若干 `[key=value]` 标签。真实数据里常见的三种形态是：

```text
>chr1 description [gene=TP53] [length=19149]
>sp|P04637|P53_HUMAN Cellular tumor antigen p53 OS=Homo sapiens OX=9606 GN=TP53 PE=1 SV=4
@A00123:45:HXXXXX:1:1101:1234:5678 1:N:0:ATCACG
```

第三行是 FASTQ 头（FASTQ header）：空格前是仪器、测序批次（run）、流动槽（flowcell）与坐标，空格后是这条测序读段（read）的编号、过滤标记（flag）和样本索引（index）。如果只会 `split()`，你会得到这样的结果：

```python
headers = [
    ">chr1 description [gene=TP53] [length=19149]",
    ">sp|P04637|P53_HUMAN Cellular tumor antigen p53 OS=Homo sapiens OX=9606 GN=TP53 PE=1 SV=4",
]

for header in headers:
    parts = header.split(" ")
    print(len(parts), parts[:4])
```

```text
4 ['>chr1', 'description', '[gene=TP53]', '[length=19149]']
11 ['>sp|P04637|P53_HUMAN', 'Cellular', 'tumor', 'antigen']
```

第一行碰巧能拆；第二行有 11 段，因为描述文字本身含空格，而 `OS=Homo sapiens` 也被空格切开。你可以用 `header.split("|")[1]`、`header.split("OS=")[1].split("OX=")[0]` 这样的链式拆分临时取字段，但它默认了 `OS=`、`OX=`、`GN=` 的出现顺序，也默认字段值里不会再出现 `OX=`。通用特征格式第 3 版（General Feature Format version 3，GFF3）的属性（attributes）是 `key=value;key=value`，变异调用格式（Variant Call Format，VCF）的 INFO 字段（INFO field）同样用分号，但允许只有 key、没有 value 的标记（flag）。分隔符、顺序、可选字段全都不一致，`split()` 到这里就不够了。

## 13.2 `re` 的入口：search、match、fullmatch、findall、finditer

很多教程说 `re` 有“四个入口”，因为常把 `search` 与 `match` 当成同一类；但 `fullmatch` 的行为必须单独记，所以这里按五个函数拆开。先看它们对同一个 FASTA 头的反应。本章代码块默认按小节顺序连续执行，`import re` 只在小节第一次出现；单独复制某一块时，记得补上它依赖的变量。

```python
import re

header = ">chr1 description [gene=TP53] [length=19149]"

print(re.search(r"gene=(\w+)", header).group(0))
print(re.match(r">(\S+)", header).group(1))
print(re.match(r"(\S+)", header))
print(re.fullmatch(r">(\S+)", header))
```

```text
gene=TP53
chr1
None
None
```

- `search`：扫描整串，返回第一个匹配的 `Match`；找不到返回 `None`。
- `match`：只在位置 0 尝试，返回前缀匹配，不要求吃到结尾。
- `fullmatch`：要求从位置 0 到结尾整串都匹配。
- `findall`：返回所有匹配；有一个括号时返回字符串列表，有多个括号时返回元组列表。
- `finditer`：返回 `Match` 迭代器，能同时拿到位置、分组和原文。

`match` 和 `fullmatch` 的差别常常决定“校验”能否成功：`>chr1` 被 `match` 接受，但被 `fullmatch(r">(\S+)", ...)` 拒绝，因为后面还有描述。`findall()` 与 `finditer()` 的差别则是信息量：

```python
print(re.findall(r"\[(\w+)=([^\]]+)\]", header))

for m in re.finditer(r"\[(\w+)=([^\]]+)\]", header):
    print(m.span(), m.group(1), m.group(2))
```

```text
[('gene', 'TP53'), ('length', '19149')]
(18, 29) gene TP53
(30, 44) length 19149
```

如果你习惯 R：`grepl()` 更接近“能不能找到”的布尔判断，`regexpr()`、`gregexpr()` 对应 `search()`、`finditer()`；`sub()`、`gsub()` 对应 `re.sub()`，`strsplit()` 对应 `re.split()`。关键差别是 Python 的 `search()` 返回 `Match` 对象或 `None`，不会自动给你 `TRUE`、`FALSE`，要自己写 `bool(...)` 或判断 `is None`。

## 13.3 元字符与字符类：从 `.` 到 `[^N]`

元字符（metacharacter）是在模式里有特殊含义的字符，例如 `.`、`^`、`$`、`\`。字符类（character class）用方括号列出“这里只允许出现一个什么字符”。先看核酸序列：

```python
import re

seq = "ACGTNNACGT"

print(re.findall(r"[ACGT]", seq))
print(re.findall(r"[^ACGT]", seq))
print(bool(re.fullmatch(r"[ACGT]+", seq)))
print(bool(re.fullmatch(r"[ACGTN]+", seq)))
```

```text
['A', 'C', 'G', 'T', 'A', 'C', 'G', 'T']
['N', 'N']
False
True
```

方括号里的 `^` 表示取反：`[^ACGT]` 是“任何不是 A、C、G、T 的字符”，所以能抓到两个 `N`。但 `N` 是合法的模糊碱基，真正判断“序列是否只含 ACGT”时，`[ACGT]+` 会把含 `N` 的序列判为非法；同理，`[^N]` 会匹配所有非 `N` 的字符，适合先排除模糊碱基。

`\d`、`\w`、`\s` 是三个常用简写：一个数字、一个单词字符（字母、数字、下划线）、一个空白字符。它们也可以放进字符类，例如 `[\dA-F]`。

```python
line = "chr1\t11869\t14409"

print(re.findall(r"\d+", line))
print(re.findall(r"\w+", line))
print(re.split(r"\s+", line))
```

```text
['1', '11869', '14409']
['chr1', '11869', '14409']
['chr1', '11869', '14409']
```

注意第一行结果里的 `'1'`：`\d+` 不会管这个数字是不是完整字段，它从 `chr1` 里也能抓出 `1`。`.` 默认匹配除换行符以外的任意一个字符，所以 `A.C` 能匹配 `AGC`，不能匹配 `A\nC`；要匹配字面量点号，必须写 `\.`。

Python 3 的 `\w` 默认按 Unicode 解释，中文也算 `\w`，这一点 13.12 会详细说。写模式时请习惯加 `r` 前缀，得到原始字符串（raw string），否则 Python 字符串会先处理一遍反斜杠；这个反斜杠动作叫转义（escape）。

## 13.4 量词与贪婪：`*`、`+`、`?`、`{m,n}`

量词（quantifier）写在某个模式的后面，表示重复次数：`*` 是 0 次或多次，`+` 是 1 次或多次，`?` 是 0 或 1 次，`{m,n}` 是 m 到 n 次。最容易出错的是“贪婪”（greedy）：量词默认尽可能多吞。

```python
import re

header = ">chr1 description [gene=TP53] [length=19149]"

print(re.search(r"\[gene=.*\]", header).group())
print(re.search(r"\[gene=.*?\]", header).group())
```

```text
[gene=TP53] [length=19149]
[gene=TP53]
```

`.*` 先吞到行尾，再回溯寻找最后一个 `]`，于是把两个标签都包进去；`.*?` 是“非贪婪”（non-greedy，lazy），每吞一个字符就检查一次后面能不能匹配 `]`，因此停在第一个 `]`。`?` 放在另一个量词后面时表示懒惰，单独使用时表示“可有可无”。

```python
print(re.findall(r"A+", "AAAACGTAA"))
print(re.fullmatch(r"chr\d+(_alt)?", "chr17").group())
print(re.findall(r"N{2,5}", "ACGTNNNNNNACGTN"))
print(re.search(r"A{5,}$", "ACGTAAAAAA").group())
```

```text
['AAAA', 'AA']
chr17
['NNNNN']
AAAAAA
```

`N{2,5}` 面对连续 6 个 `N` 时先取 5 个，剩下 1 个不够下限，于是只返回一个 `NNNNN`。`A{5,}` 表示至少 5 个，配合 `$` 可以找 poly-A 尾巴。

序列比对格式（Sequence Alignment/Map，SAM）的 CIGAR 字符串是量词与分组的经典组合：

```python
cigar = "10M2I5M3D8M"

print(re.findall(r"(\d+)([MIDNSHP=X])", cigar))
```

```text
[('10', 'M'), ('2', 'I'), ('5', 'M'), ('3', 'D'), ('8', 'M')]
```

每个操作都是一个“数字 + 操作符”，`findall` 把两对括号变成元组。要计算参考序列和读段各消耗多少碱基，用 `finditer` 逐个处理会比 `findall` 更清楚。

## 13.5 分组与捕获：`(...)`、命名分组、`groupdict()`

分组（grouping）用圆括号把一段模式包起来；默认这个组还会捕获（capture）匹配到的文本，所以叫捕获组（capturing group）。`group(0)` 是整段匹配，`group(1)` 是第一个括号，`group("gene")` 则要配合命名分组（named group）`(?P<name>...)`。

```python
import re

header = ">chr1 description [gene=TP53] [length=19149]"
m = re.search(r"\[gene=(?P<gene>[^\]]+)\]", header)

print(m.group(0))
print(m.group("gene"))
print(m.groupdict())
```

```text
[gene=TP53]
TP53
{'gene': 'TP53'}
```

把同一个模式用在多个标签上，`groupdict()` 会一次给你字段名和值：

```python
TAG = re.compile(r"\[(?P<key>\w+)=(?P<value>[^\]]+)\]")

for m in TAG.finditer(header):
    print(m.groupdict())

print(TAG.findall(header))
```

```text
{'key': 'gene', 'value': 'TP53'}
{'key': 'length', 'value': '19149'}
[('gene', 'TP53'), ('length', '19149')]
```

注意最后一行：`findall()` 即使遇到命名分组，两个分组也只会合成元组，不会自动返回字典；要字典就自己 `dict(zip(...))`，或者用 `finditer()` 加 `groupdict()`。如果只有一个捕获组，`findall()` 返回的是字符串列表。

如果括号只是为了把 `gene|length` 组合在一起、并不想捕获，可以用非捕获组 `(?:...)`：

```python
print(re.findall(r"(?:gene|length)=([\w.]+)", header))
```

```text
['TP53', '19149']
```

这里只有一个捕获组，所以 `findall()` 返回字符串列表，而不是元组列表。分组的选择会直接改变返回结构，这是读别人代码时最容易看漏的细节。

## 13.6 锚点与边界：`^`、`$`、`\b`

锚点（anchor）不消费字符，只声明位置：`^` 是行首，`$` 是行尾，`\b` 是单词边界（word boundary）。`fullmatch` 自带“整串锚定”，但在 `search`、`findall` 里必须自己写锚点。

```python
import re

print(bool(re.search(r"^>", ">chr1 description")))
print(bool(re.fullmatch(r"chr(?:[0-9]{1,2}|X|Y|MT)", "chr17")))
print(bool(re.fullmatch(r"chr(?:[0-9]{1,2}|X|Y|MT)", "chr17_alt")))
```

```text
True
True
False
```

浏览器可扩展数据格式（Browser Extensible Data，BED）的染色体列常用 `chr17` 这类写法，`fullmatch` 能拦住 `chr17_alt`、`chrUn_KI270442v1` 等不在你白名单里的名字。注意 UCSC 写 `chrM`，GRCh38 写 `MT`，命名并不统一，正则只能表达你选择的规则，不能替你决定规则。

`\b` 只在“单词字符”和“非单词字符”之间成立。下划线算单词字符，所以 `TP53` 在 `TP53BP1` 里没有结尾边界：

```python
text = "gene=TP53;TP53BP1"

print(re.findall(r"\bTP53\b", text))
print(bool(re.search(r"TP53$", "gene=TP53\n")))
print(bool(re.search(r"TP53\Z", "gene=TP53\n")))
```

```text
['TP53']
True
False
```

`$` 默认还能匹配“结尾换行之前”的位置，所以 `gene=TP53\n` 也算命中；`\Z` 只认真正的字符串末尾。读文件时如果保留了 `\n`，这两种写法会给出不同结果。另一个常用选项标志（flag）是 `re.MULTILINE`，它让 `^`、`$` 按每一行生效；对多行 FASTA 字符串，`re.findall(r"^>(\S+)", fasta, flags=re.MULTILINE)` 会返回 `['chr1', 'chr2']`。

## 13.7 `re.sub()` 与 `re.split()`：清洗和切分

`re.sub()` 按模式替换，`re.split()` 按模式切分。它们最适合处理“分隔符长度不固定”或“需要顺手清洗”的文本。

```python
import re

raw = ">chr1   description    [gene=TP53]  [length=19149]"

print(re.sub(r"\s+", " ", raw))
print(re.sub(r"^>(\S+)\s+.*$", r">\1", raw))
```

```text
>chr1 description [gene=TP53] [length=19149]
>chr1
```

第二条把 FASTA 头截成“只要序列 ID”。替换串里的 `\1` 是反向引用（backreference），代表第一个捕获组；要写 `r">\1"` 这种原始字符串，否则反斜杠会被 Python 先解释。

`re.sub()` 还能做有生物学含义的清洗。例如把软屏蔽（soft-masked）的小写碱基改成 `N`：

```python
seq = "ACGTacgtACGT"

print(re.sub(r"[acgt]", "N", seq))
print(re.sub(r"[acgt]", lambda m: m.group().upper(), seq))

attrs = "ID=gene1; Name=TP53; Note=deletion"
print(re.split(r";\s*", attrs))
print([p for p in re.split(r";\s*", "ID=gene1;Name=TP53;") if p])
```

```text
ACGTNNNNACGT
ACGTACGTACGT
['ID=gene1', 'Name=TP53', 'Note=deletion']
['ID=gene1', 'Name=TP53']
```

第三条用 `;\s*` 同时吃掉分号后的空格。GFF3 属性末尾经常带一个分号，`re.split()` 会产出一个空字符串，所以最后要过滤空串。对于 BED 这种列间空格数量不固定的文本，`re.split(r"\s+", "chr17   7676153 7676268 TP53    0   -")` 会得到 `['chr17', '7676153', '7676268', 'TP53', '0', '-']`；但 GFF3、VCF 是严格的制表符分隔，应该优先 `line.split("\t")`，不要为了“看起来更通用”而用 `\s+`。这一点 13.13 还会展开。

## 13.8 编译与性能：`re.compile`、重复使用

性能方面，`re.compile()` 把模式字符串编译（compile）成 `Pattern` 对象。Python 内部有模块级缓存（module-level cache），常见的 CPython 实现大约缓存 512 个模式，所以短脚本里重复写 `re.search(r"...", ...)` 通常也不会反复编译。但只要你明确要重复使用，`compile` 仍然更清楚，也避免缓存被别的模式挤掉。解析十万行 GFF3 时，把 `compile` 放在循环外，比在循环里反复写模式更稳。

```python
import re

GENE_TAG = re.compile(r"\[gene=(?P<gene>[^\]]+)\]")

headers = [
    ">chr1 description [gene=TP53] [length=19149]",
    ">chr2 description [length=5000] [gene=BRCA1]",
]

print([GENE_TAG.search(h).group("gene") for h in headers])
```

```text
['TP53', 'BRCA1']
```

编译后的对象直接有 `.search()`、`.match()`、`.fullmatch()`、`.findall()`、`.finditer()`、`.sub()`、`.split()`，用法与模块级函数相同。标志（flag）要在编译时一次给全，例如 `re.IGNORECASE` 可以做大小写不敏感匹配；`re.VERBOSE` 则让复杂模式可以分行写：

```python
FASTA_TAG = re.compile(
    r"""
    \[
        (?P<key>[A-Za-z_]+)
        =
        (?P<value>[^\]]+)
    \]
    """,
    re.VERBOSE,
)

print(FASTA_TAG.findall(">chr1 [gene=TP53] [length=19149]"))
```

```text
[('gene', 'TP53'), ('length', '19149')]
```

`re.VERBOSE` 会忽略模式里的空白和 `#` 注释，让复杂的 GFF3、CIGAR 模式可以分行写。代价是：真要匹配空格时，必须写 `\ `、`[ ]` 或 `\s`，不能直接敲一个空格。

## 13.9 实战 1：解析 `>chr1 description [gene=TP53] [length=19149]`

这个 FASTA 头可以拆成三层：`>` 加序列 ID、自由描述、若干 `[key=value]` 标签。稳妥的做法是先用一个模式切出前两层，再用 `finditer` 扫描标签，不让标签顺序绑死整个正则。

```python
import re

HEADER = re.compile(r">(?P<seqid>\S+)(?:\s+(?P<description>.*))?")
TAG = re.compile(r"\[(?P<key>[A-Za-z_][A-Za-z0-9_.-]*)=(?P<value>[^\]]*)\]")

def parse_fasta_header(line):
    m = HEADER.fullmatch(line.rstrip("\r\n"))
    if m is None:
        raise ValueError(f"不是 FASTA header：{line!r}")

    description = m.group("description") or ""
    tags = {
        t.group("key"): t.group("value")
        for t in TAG.finditer(description)
    }

    text = TAG.sub("", description).strip()
    text = re.sub(r"\s{2,}", " ", text)

    return {"seqid": m.group("seqid"), "description": text, **tags}

headers = [
    ">chr1 description [gene=TP53] [length=19149]",
    ">chr2 description [length=5000] [gene=BRCA1]",
    ">chr3",
]
for header in headers:
    print(parse_fasta_header(header))
```

```text
{'seqid': 'chr1', 'description': 'description', 'gene': 'TP53', 'length': '19149'}
{'seqid': 'chr2', 'description': 'description', 'length': '5000', 'gene': 'BRCA1'}
{'seqid': 'chr3', 'description': ''}
```

`HEADER.fullmatch()` 负责验证“`>` 后至少有一个非空白字符”，并把其余部分放进 `description`；`TAG.finditer()` 负责找标签，所以 `gene` 和 `length` 谁先谁后都能正确进字典。`TAG.sub("", ...)` 再把标签从描述里删掉，得到纯文本描述。

反面教材是把标签顺序写死：如果把 `gene` 与 `length` 的顺序焊死在一条 `fullmatch` 模式里，`>chr2 description [length=5000] [gene=BRCA1]` 就会整条失败；如果描述部分写成 `.*?`，它甚至可能悄悄吞掉标签，让你得到 `gene` 为 `None` 却毫无报错的字典。真实注释文件里标签顺序、标签有无、标签重复都不受你控制，所以“扫描标签”比“写死顺序”稳健得多。

## 13.10 实战 2：GFF3 `ID=gene1;Name=TP53;Note=...` 的稳健解析

GFF3 第 9 列是属性（attributes）：`key=value` 用分号连接，值里的 `;`、`=`、`%`、`&`、`,`、制表符、换行必须写成百分号编码（percent-encoding）。解析顺序必须是“先按分号切，再解码”，否则 `%3B` 解码成 `;` 后会破坏字段边界。

```python
import re
from urllib.parse import unquote

ATTR = re.compile(r"(?P<key>[A-Za-z_][A-Za-z0-9_.:-]*)=(?P<value>.*)")

def parse_gff_attributes(field):
    attrs = {}
    for part in field.split(";"):
        part = part.strip()
        if not part:
            continue

        m = ATTR.fullmatch(part)
        if m is None:
            continue

        attrs[m.group("key")] = unquote(m.group("value"))
    return attrs

gff_line = (
    "chr1\tHAVANA\tgene\t11869\t14409\t.\t+\t.\t"
    "ID=ENSG00000223972.5;gene_id=ENSG00000223972.5;"
    "gene_type=lncRNA;gene_name=DDX11L1;level=2;"
    "hgnc_id=HGNC:37102;Note=Deletion%3Bframeshift"
)
attrs = parse_gff_attributes(gff_line.split("\t")[8])
print(attrs)
```

```text
{'ID': 'ENSG00000223972.5', 'gene_id': 'ENSG00000223972.5', 'gene_type': 'lncRNA', 'gene_name': 'DDX11L1', 'level': '2', 'hgnc_id': 'HGNC:37102', 'Note': 'Deletion;frameshift'}
```

这个函数有几个刻意的设计。第一，`key` 必须符合标识符形状，`broken_field` 这种没有等号的片段会被 `fullmatch` 拒绝，而不是被当成 key。第二，`value` 用 `.*`，值里出现第二个等号也不会被截断。第三，`unquote()` 放在切分之后，`Note` 里的 `%3B` 才会变成普通分号。同样的函数处理 `ID=gene1;Name=TP53;Note=...` 时，`Name` 会原样进入字典。例如输入 `ID=gene1;broken;Note=Gene=TP53` 会得到 `{'ID': 'gene1', 'Note': 'Gene=TP53'}`，没有等号的 `broken` 被跳过，值里的第二个等号保留。

不推荐用 `re.split(r"[;=]", field)` 把 key 和 value 一起切出来：`Note=Gene=TP53` 会被切成三段，值里的等号直接丢失。也不要在解码之后再按分号切，`%3B` 会变成新的分隔符。如果文件本身不合规、值里写了裸分号，任何解析器都无法可靠还原边界，只能报错或交给上游修数据。

## 13.11 实战 3：从 VCF INFO 字段提取 `DP=...;AF=...`

VCF 第 8 列是 INFO：`key=value` 用分号连接，也允许 `SOMATIC` 这种只有 key 的标记（flag）。`DP` 是测序深度（depth of coverage，DP），`AF` 是等位基因频率（allele frequency，AF）。最危险的错误是拿 `AF=` 直接搜索，因为 `MAF=` 里也含有 `AF=`。

```python
import re

vcf_line = "chr17\t7676154\t.\tG\tA\t100\tPASS\tDP=42;AF=0.5;AC=1;AN=2;MQ=60.0;SOMATIC"
info = vcf_line.split("\t")[7]

ITEM = re.compile(r"(?:^|;)(?P<key>[A-Za-z0-9_.]+)(?:=(?P<value>[^;]*))?")
print({m.group("key"): m.group("value") for m in ITEM.finditer(info)})
```

```text
{'DP': '42', 'AF': '0.5', 'AC': '1', 'AN': '2', 'MQ': '60.0', 'SOMATIC': None}
```

`(?:^|;)` 保证 key 要么在开头，要么紧跟在分号后面；标记（flag）没有 `=`，`value` 就是 `None`。如果只取 `DP` 和 `AF`，可以写更窄的模式：

```python
DP = re.compile(r"(?:^|;)DP=(?P<dp>\d+)(?:;|$)")
AF = re.compile(r"(?:^|;)AF=(?P<af>[^;]+)(?:;|$)")

print(DP.search(info).group("dp"))
print(AF.search(info).group("af"))
print(re.search(r"AF=([0-9.]+)", "MAF=0.01;AF=0.5").group(1))
print(AF.search("MAF=0.01;AF=0.5").group("af"))
```

```text
42
0.5
0.01
0.5
```

第三行是错误示范：未加边界的 `AF=` 从 `MAF=0.01` 里抓出了 `0.01`；第四行加了 `(?:^|;)`，才稳定返回真正的 `AF`。同样的前缀陷阱还有 `AC` 与 `SAC`、`AF` 与 `MAF`。取到字符串后还要转类型：`int(dp)`、`float(af)`；多等位基因位点的 `AF` 可能是 `0.5,0.3`，这时先 `[^;]+` 取整段，再 `split(",")`。真实 VCF 里 `DP`、`AF` 可能缺失，生产代码要先判断 `search()` 是否返回 `None`。

## 13.12 常见陷阱：贪婪匹配、转义、中文与编码、`match` 不是 `search`

先复习贪婪匹配：`.*` 会吞到本行最后一个可能位置再回溯，`.*?` 才会停在最近边界。解析 `Note=(.*)` 时，它会把后面的 `;` 属性全吃进来；写成 `Note=([^;]*)` 或 `Note=(.*?)(?=;|$)` 才安全。

第一个坑是转义。`\b` 在正则里是单词边界，但在普通 Python 字符串里是退格符：

```python
import re

bad = "\bTP53\b"
print(repr(bad))
print(re.search(bad, "gene=TP53"))
print(re.search(r"\bTP53\b", "gene=TP53").group())
```

```text
'\x08TP53\x08'
None
TP53
```

所以模式一律写原始字符串。`"\d"`、`"\s"` 虽然没有变成控制字符，但在新版 Python 里会触发无效转义的警告；`r"\d"` 才是你想要的。要匹配一个字面量反斜杠，写 `r"\\"`；要把用户输入拼进模式，先 `re.escape()`。

第二个坑是中文和全角标点。Python 3 的 `\w` 默认包含汉字：

```python
print(re.findall(r"\w+", "样本A1 样本B2"))
print(re.findall(r"\w+", "样本A1 样本B2", flags=re.ASCII))

attrs = "ID=gene1；Name=TP53"
print(re.split(r";", attrs))
print(re.split(r"[;；]", attrs))
```

```text
['样本A1', '样本B2']
['A1', 'B2']
['ID=gene1；Name=TP53']
['ID=gene1', 'Name=TP53']
```

中文样本名被 `\w+` 整段匹配不一定是坏事，但如果你只想匹配 ASCII 字母数字，就必须写 `[A-Za-z0-9_]+` 或加 `re.ASCII`。全角分号 `；` 不是 ASCII 分号 `;`，从中文文档里复制来的 GFF 属性用 `split(";")` 只会得到一整段。读取文件时固定 `encoding="utf-8"`，不要用系统默认编码去赌。

第三个坑是 `match` 不是 `search`，以及选择分支的优先级：

```python
gff_line = "chr1\tHAVANA\tgene\t11869\t14409\t.\t+\t.\tID=gene1"

print(re.match(r"ID=([^;]+)", gff_line))
print(re.search(r"ID=([^;]+)", gff_line).group(1))
print(bool(re.search(r"^chr1|chr2$", "chr12")))
print(bool(re.fullmatch(r"chr1|chr2", "chr12")))
```

```text
None
gene1
True
False
```

`match` 从第 0 个字符开始，GFF 行以 `chr1` 开头，所以 `ID=` 永远匹配不到。最后两行说明选择分支的优先级：`^chr1|chr2$` 等价于 `(^chr1)|(chr2$)`，`chr12` 能命中前半段；要校验完整染色体名，必须写 `^(?:chr1|chr2)$` 并配合 `fullmatch`。

还有一个性能坑是嵌套量词，例如 `(.*)+`、`(A+)+B`。面对不匹配的长文本，正则引擎会尝试大量回溯（backtracking），耗时可能指数增长。基因组文件通常行不长，但在拼接注释、整段 FASTA 上使用这类模式仍然危险；能拆成两次简单匹配，就不要写一个复杂的嵌套模式。

## 13.13 什么时候不该用正则：FASTA 与 FASTQ 仍应逐行解析

正则擅长“在一个字段内部按形状取值”，不擅长“理解文件结构”。FASTA 的序列可以折行，FASTQ 是四行一条记录，GFF3 是九列制表符，VCF 是固定八列再加 FORMAT 与样本列。用一个大正则去吞整个文件，会把内存、错误定位和换行处理全部变复杂。

```python
import re

text = """>chr1 description
ACGTACGT
ACGTACGT
>chr2
GGCCAATT
"""

records = {}
seqid = None

for line in text.splitlines():
    if line.startswith(">"):
        m = re.match(r">(\S+)", line)
        seqid = m.group(1)
        records[seqid] = []
    else:
        records[seqid].append(line.strip())

records = {k: "".join(v) for k, v in records.items()}
print(records)
```

```text
{'chr1': 'ACGTACGTACGTACGT', 'chr2': 'GGCCAATT'}
```

这里正则只负责“从 FASTA 头里取 ID”，记录边界、折行拼接、空行处理仍由逐行循环负责。FASTQ 更不应该用正则整体解析：它依赖“四行一组”，并且质量行可能包含 `@`、`+` 等看起来像分隔符的字符。正确做法是逐行读，每四行校验一次结构，正则最多用来检查 header 或数一数质量字符。

同样，GFF3 和 VCF 应该先 `split("\t")` 拿到列，再对第 9 列或第 8 列使用本章的字段正则；SAM 应该先按制表符切出 11 个必选字段，再用正则处理 CIGAR、`NM:i:` 这类可选标签。真正生产级的解析可以交给 Biopython、pysam 等库；但你要知道它们内部同样遵循“先结构、后字段”的顺序。正则不是解析器的替代品，它只是解析器手里的一把镊子。

## 13.14 本章小结

- 先问“这是固定列还是自由文本”：固定列用 `split()`，自由文本才用正则。
- `search` 扫全串，`match` 只从开头试，`fullmatch` 要求整串；校验字段时优先 `fullmatch`。
- 字符类 `[ACGT]`、`[^N]` 比一长串 `A|C|G|T` 清楚，`.` 默认不匹配换行。
- 贪婪量词先尽量多吞，`.*?` 才会停在最近的边界；CIGAR、GFF 标签都常靠它。
- 命名分组 `(?P<name>...)` 加 `groupdict()` 让代码自解释；`findall` 有多个分组时返回元组。
- `^`、`$`、`\b` 是位置断言；`$` 可能停在结尾换行之前，`\Z` 才是绝对末尾。
- 重复使用的模式用 `re.compile()`；需要跨行可读性时打开 `re.VERBOSE`。
- 解析 FASTA header、GFF3 属性、VCF INFO 时，先切结构再扫字段，别把标签顺序写死。
- FASTA、FASTQ、GFF3、VCF、SAM 的整体结构交给逐行循环与 `split("\t")`，正则只处理字段。

正则的威力来自“描述形状”，它的危险也来自“只描述形状”。下一章你会把本章的解析函数收进模块，开始写可复用的科研代码。

## 练习

### 练习 1｜解析 UniProt 风格的 FASTA header

给定：

```text
>sp|P04637|P53_HUMAN Cellular tumor antigen p53 OS=Homo sapiens OX=9606 GN=TP53 PE=1 SV=4
```

要求用一个正则取出数据库名、登录号（accession）、条目名（entry name），再用标签扫描取出 `OS`、`OX`、`GN`、`PE`、`SV`。提示：`OS` 的值本身含空格，不能简单用 `split()`。

<details class="answer"><summary>参考答案</summary>

```python
import re

header = ">sp|P04637|P53_HUMAN Cellular tumor antigen p53 OS=Homo sapiens OX=9606 GN=TP53 PE=1 SV=4"
HEAD = re.compile(r"^>(?P<db>sp|tr)\|(?P<acc>[A-Z0-9]+)\|(?P<entry>[A-Za-z0-9_]+)\s+(?P<desc>.*)$")
TAG = re.compile(r"(?P<key>OS|OX|GN|PE|SV)=(?P<value>.*?)(?=\s+(?:OS|OX|GN|PE|SV)=|$)")

m = HEAD.fullmatch(header)
print(m.group("db"), m.group("acc"), m.group("entry"))
print({t.group("key"): t.group("value") for t in TAG.finditer(m.group("desc"))})
```

```text
sp P04637 P53_HUMAN
{'OS': 'Homo sapiens', 'OX': '9606', 'GN': 'TP53', 'PE': '1', 'SV': '4'}
```

`HEAD` 负责固定前缀和 entry name；`TAG` 用 `(?P<value>.*?)` 加先行断言（lookahead）`(?=\s+(?:OS|OX|GN|PE|SV)=|$)`，表示“值一直取到下一个标签之前或字符串结尾”，所以 `OS` 可以包含空格。`(?=...)` 只检查后面是什么，不消费字符，因此下一个标签仍会被 `finditer` 找到。

</details>

### 练习 2｜同时解析新旧两代 Illumina FASTQ header

给定两个 header：

```text
@A00123:45:HXXXXX:1:1101:1234:5678 1:N:0:ATCACG
@HWUSI-EAS100R:6:73:941:1973#0/1
```

写两个模式，分别用命名分组解析，并让 `read` 只接受 1 或 2；输出 `groupdict()`。

<details class="answer"><summary>参考答案</summary>

```python
import re

NEW = re.compile(
    r"^@(?P<instrument>[^:]+):(?P<run>\d+):(?P<flowcell>[^:]+):"
    r"(?P<lane>\d+):(?P<tile>\d+):(?P<x>\d+):(?P<y>\d+)"
    r"\s+(?P<read>[12]):(?P<filter>[YN]):(?P<control>\d+):(?P<index>[ACGTN+]+)$"
)
OLD = re.compile(
    r"^@(?P<instrument>[^:]+):(?P<lane>\d+):(?P<tile>\d+):"
    r"(?P<x>\d+):(?P<y>\d+)#(?P<index>[^/]+)/(?P<read>[12])$"
)
for header in [
    "@A00123:45:HXXXXX:1:1101:1234:5678 1:N:0:ATCACG",
    "@HWUSI-EAS100R:6:73:941:1973#0/1",
]:
    m = NEW.fullmatch(header) or OLD.fullmatch(header)
    print(m.groupdict())
```

```text
{'instrument': 'A00123', 'run': '45', 'flowcell': 'HXXXXX', 'lane': '1', 'tile': '1101', 'x': '1234', 'y': '5678', 'read': '1', 'filter': 'N', 'control': '0', 'index': 'ATCACG'}
{'instrument': 'HWUSI-EAS100R', 'lane': '6', 'tile': '73', 'x': '941', 'y': '1973', 'index': '0', 'read': '1'}
```

新格式用空格分成坐标段与 read 段，旧格式用 `#index/read` 结尾；两者都用 `[12]` 把 read 限定为 1 或 2，并用 `fullmatch` 拒绝多余尾巴。`index` 允许 `+`，是为了兼容双 index；如果某个实验室用 `0` 表示无 index，就要把字符类改成 `[ACGTN+0]+`。

</details>

### 练习 3｜从 CIGAR 计算参考与读段长度

给定 CIGAR：

```text
5S10M2I5M3D8M2H
```

用正则拆成“长度 + 操作符”，再分别计算这条比对在参考序列和读段上各消耗多少碱基。说明哪些操作只算参考、只算读段、两边都算、两边都不算。

<details class="answer"><summary>参考答案</summary>

```python
import re

cigar = "5S10M2I5M3D8M2H"
ops = [(int(n), op) for n, op in re.findall(r"(\d+)([MIDNSHP=X])", cigar)]
print(ops)
ref_ops = set("MDN=X")
query_ops = set("MIS=X")
ref_len = sum(n for n, op in ops if op in ref_ops)
query_len = sum(n for n, op in ops if op in query_ops)
print(ref_len, query_len)
```

```text
[(5, 'S'), (10, 'M'), (2, 'I'), (5, 'M'), (3, 'D'), (8, 'M'), (2, 'H')]
26 30
```

`M`、`=`、`X` 同时消耗参考和读段；`I` 只消耗读段；`D`、`N` 只消耗参考；`S` 只消耗读段（软裁剪的碱基仍在测序读段里）；`H` 是硬裁剪，两端碱基根本不在读段中，所以两边都不算；`P` 是填充，也不消耗。参考长度是 `10 + 5 + 3 + 8 = 26`，读段长度是 `5 + 10 + 2 + 5 + 8 = 30`。

</details>

### 练习 4｜写一个不会被 `MAF` 骗到的 INFO 提取器

给定：

```text
MAF=0.01;DP=42;AF=0.5,0.3;SOMATIC
```

写函数 `get_info(info, key)`，要求：只匹配完整的 key；`DP` 和 `AF` 返回值字符串；标记（flag）返回 `True`；key 不存在返回 `None`。然后用它取出 `DP` 的整数和 `AF` 的浮点数列表。

<details class="answer"><summary>参考答案</summary>

```python
import re

def get_info(info, key):
    pattern = rf"(?:^|;){re.escape(key)}(?:=(?P<value>[^;]*))?(?:;|$)"
    m = re.search(pattern, info)
    if m is None:
        return None
    value = m.group("value")
    return True if value is None else value

info = "MAF=0.01;DP=42;AF=0.5,0.3;SOMATIC"
for key in ["DP", "MAF", "AF", "SOMATIC", "AD"]:
    print(key, get_info(info, key))

print(int(get_info(info, "DP")))
print([float(x) for x in get_info(info, "AF").split(",")])
```

```text
DP 42
MAF 0.01
AF 0.5,0.3
SOMATIC True
AD None
42
[0.5, 0.3]
```

关键是两端的 `(?:^|;)` 与 `(?:;|$)`：它们保证 `AF` 前面不是其他字母，所以不会从 `MAF` 里截出 `AF`。`re.escape(key)` 让带 `.`、`+` 的 key 也按字面量匹配。`value` 用 `[^;]*` 而不是 `\d+` 或 `[0-9.]+`，是为了兼容 `AF` 的逗号列表；类型转换和列表拆分留给调用方。

</details>

### 练习 5｜从 SAM 行取出 FLAG 并解释 99

给定 SAM 行：

```text
SRR001666.1	99	chr1	100	60	10M	=	200	110	ACGTACGTAC	IIIIIIIIII	NM:i:0
```

用正则取出 QNAME 与 FLAG，然后用位运算判断：是否 paired、是否 proper pair、是否 unmapped、是否 reverse、mate 是否 reverse、是 read1 还是 read2。再说明 FLAG 为 147 时这些位分别是什么。

<details class="answer"><summary>参考答案</summary>

```python
import re

sam_line = "SRR001666.1\t99\tchr1\t100\t60\t10M\t=\t200\t110\tACGTACGTAC\tIIIIIIIIII\tNM:i:0"
HEAD = re.compile(r"^(?P<qname>[^\t]+)\t(?P<flag>\d+)\t(?P<rname>[^\t]+)\t(?P<pos>\d+)")

m = HEAD.match(sam_line)
flag = int(m.group("flag"))
print(m.group("qname"), flag)

print("paired", bool(flag & 0x1))
print("proper_pair", bool(flag & 0x2))
print("unmapped", bool(flag & 0x4))
print("reverse", bool(flag & 0x10))
print("mate_reverse", bool(flag & 0x20))
print("read1", bool(flag & 0x40))
print("read2", bool(flag & 0x80))
```

```text
SRR001666.1 99
paired True
proper_pair True
unmapped False
reverse False
mate_reverse True
read1 True
read2 False
```

SAM 标志位（SAM flag）是一个位掩码：`99 = 64 + 32 + 2 + 1`，所以它是 paired、proper pair、read1，且 mate 在反向链，自身没有 reverse。`147 = 128 + 16 + 2 + 1`，对应 paired、proper pair、read2、自身 reverse、mate 为 forward；这是双端测序中一对典型的方向相反的读段。注意 `HEAD` 只取行首的必选字段，SAM 的可选标签（如 `NM:i:0`）应该交给逐字段解析或单独的正则。

</details>

---

# 第 14 章　模块、包与 collections：把脚本组织成科研代码

## 14.1 Module 与 `import`：一个 `.py` 文件就可以成为可复用代码

Python 中最值得先建立的模型是：

```text
一个 .py 文件
≈
一个 module
```

例如我们创建：

```text
sequence.py
```

内容：

```python
def gc_content(seq):
    if len(seq) == 0:
        raise ValueError("Sequence is empty")

    gc = seq.count("G") + seq.count("C")

    return gc / len(seq)


def generate_kmers(seq, k):
    if k <= 0:
        raise ValueError("k must be positive")

    return [
        seq[i:i + k]
        for i in range(len(seq) - k + 1)
    ]
```

这个文件：

```text
sequence.py
```

现在就是一个 module。

另一个文件：

```text
main.py
```

可以：

```python
import sequence
```

然后：

```python
seq = "ATGCGT"

gc = sequence.gc_content(seq)

print(gc)
```

输出：

```text
0.5
```

这里最值得理解的不是语法本身，而是：

```text
sequence
    ↓
module namespace
    ↓
gc_content
```

所以：

```python
sequence.gc_content
```

输出：

```text
<function gc_content>
```

的意思可以理解成：

> 去 `sequence` 这个 module 的 namespace 中找到 `gc_content`。

这对 R 用户可以粗略类比：

```r
package::function
```

例如：

```r
dplyr::filter
```

虽然 Python module 和 R package 机制并不完全相同，但：

```text
namespace.function
```

这种思路是相似的。

---

我们还可以写：

```python
from sequence import gc_content
```

这样以后直接：

```python
gc_content(seq)
```

输出：

```text
0.5
```

就可以。

也可以一次导入多个：

```python
from sequence import (
    gc_content,
    generate_kmers
)
```

所以常见的三种形式是：

```python
import sequence
```

然后：

```python
sequence.gc_content(seq)
```

输出：

```text
0.5
```

或者：

```python
from sequence import gc_content
```

然后：

```python
gc_content(seq)
```

输出：

```text
0.5
```

以及 alias：

```python
import numpy as np
import pandas as pd
```

这里：

```python
np
pd
```

输出：

```text
<module 'pandas'>
```

只是 module 的另一个名字。

---

## 14.2 import 的写法选择、来源与执行时机

**什么时候用哪一种？**

没有绝对规则。

如果：

```python
import sequence
```

那么看到：

```python
sequence.gc_content(seq)
```

输出：


（示意，不运行）
```text
0.5
```

你立刻知道：

```text
gc_content 来自 sequence module
```

namespace 很清楚。

而：

```python
from sequence import gc_content
```

写起来更短：

```python
gc_content(seq)
```

输出：

```text
0.5
```

对于少数非常常用的 function，也很自然。

你以后会看到两种风格大量共存。

不过不推荐：

```python
from sequence import *
```

因为这会把 module 中大量名字直接放进当前 namespace。

如果同时：

```python
from module_a import *
from module_b import *
```

两个 module 都有：

```python
filter()
```

报错：

```text
TypeError: filter expected 2 arguments, got 0  (第 1 行)
```

你很快就不知道：

```python
filter()
```

报错：

```text
TypeError: filter expected 2 arguments, got 0  (第 1 行)
```

到底来自谁。

所以科研代码里一个很好的原则是：

> **让名称的来源尽量清楚。**

---

Python 中你会接触三类 import：

```text
Python standard library
↓
pathlib
collections
math
statistics

第三方 package
↓
numpy
pandas
torch
Bio

自己的 module / package
↓
sequence
parsers
bioseq
```

例如：

```python
from pathlib import Path
from collections import Counter

import numpy as np

from bioseq.parsers import read_fasta
```

这三行虽然都使用：

```python
import
```

但来源不同。

还有一个非常实用的习惯：

> **不要给自己的文件起和常见 library 一样的名字。**

例如尽量不要创建：

```text
collections.py
random.py
pathlib.py
numpy.py
pandas.py
```

假如你自己的项目里有：

```text
collections.py
```

然后：

```python
from collections import Counter
```

Python 有可能优先找到你自己的：

```text
collections.py
```

而不是你想要的标准库。

这类：

```text
module shadowing
```

是科研代码里非常让人困惑的一种 bug。

---

还有一个重要事实：

> **`import` 一个 module 时，Python 会执行这个 module 顶层的代码。**

例如：

```text
sequence.py
```

如果写：

```python
print("Loading sequence module")


def gc_content(seq):
    ...
```

第一次：

```python
import sequence
```

时：

```text
Loading sequence module
```

就会被打印出来。

Function 的定义会建立，但 function body 不会自动执行：

```python
def gc_content(seq):
    ...
```

只有以后：

```python
gc_content(seq)
```

输出：

```text
0.5
```

才真正运行 body。

通常同一个 Python process 中，一个 module 第一次 import 后会被缓存，因此再次：

```python
import sequence
```

一般不会把整个 module 顶层代码重新执行一遍。

这也引出下面一个非常重要的问题：

> 如果 `.py` 文件既想被 `import`，又想自己直接运行，怎么办？

---

## 14.3 `__name__` 与 `main()`：区分“被导入”和“作为程序运行”

假设我们创建：

```text
summary.py
```

里面写：

```python
from bioseq.parsers import read_fasta


def count_sequences(path):
    count = 0

    for seq_id, seq in read_fasta(path):
        count += 1

    return count


print(
    count_sequences("assembly.fa")
)
```

输出：

```text
3
```

如果执行：

```bash
python summary.py
```

没有问题。

但是另一个文件如果只是想：

```python
from summary import count_sequences
```

输出：

```text
3
```

会发生什么？

Python import `summary.py` 时，也会执行：

```python
print(
    count_sequences("assembly.fa")
)
```

输出：

```text
3
```

也就是说：

> **我只是想借用一个 function，却意外启动了整个分析。**

这是我们不希望看到的。

所以 Python 项目中非常常见：

```python
def main():
    ...
```

然后：

```python
if __name__ == "__main__":
    main()
```

完整结构：

```python
from bioseq.parsers import read_fasta


def count_sequences(path):
    count = 0

    for seq_id, seq in read_fasta(path):
        count += 1

    return count


def main():
    n = count_sequences("assembly.fa")

    print(n)


if __name__ == "__main__":
    main()
```

输出：

```text
3
```

这里第一次遇到：

```python
__name__
```

输出：

```text
'__main__'
```

它是 Python 自动提供的一个变量。

如果：

```bash
python summary.py
```

直接运行这个文件，那么：

```python
__name__
```

输出：

```text
'__main__'
```

的值是：

```python
"__main__"
```

输出：

```text
'__main__'
```

所以：

```python
if __name__ == "__main__":
```

成立：

```text
True
```

于是：

```python
main()
```

输出：

```text
3
```

运行。

---

但是如果：

```python
import summary
```

那么这个 module 中：

```python
__name__
```

输出：

```text
'__main__'
```

通常是：

```text
summary
```

而不是：

```text
__main__
```

所以：

```python
if __name__ == "__main__":
    main()
```

输出：

```text
3
```

不会执行。

可以画成：

```text
python summary.py
        ↓
__name__ = "__main__"
        ↓
main() 执行
```

而：

```text
import summary
        ↓
__name__ = "summary"
        ↓
定义 function
        ↓
不执行 main()
```

这就是：

```python
if __name__ == "__main__":
```

真正解决的问题。

不是：

> “Python 必须这么写。”

而是：

> **让一个文件既可以作为 reusable module，又可以作为 standalone script。**

---

以后科研脚本很推荐：

```python
def function_a():
    ...


def function_b():
    ...


def main():
    ...


if __name__ == "__main__":
    main()
```

这样：

```text
function
↓
可被其他程序复用

main
↓
描述这个脚本真正要执行的 workflow
```

例如：

```python
def summarize_fasta(input_path, output_path):
    ...


def main():
    summarize_fasta(
        "assembly.fa",
        "summary.tsv"
    )


if __name__ == "__main__":
    main()
```

以后我们学习 command-line arguments 后，`main()` 中还会进一步变成：

```text
读取命令行参数
↓
调用 function
↓
完成 workflow
```

所以现在先建立这个结构非常有价值。

---

## 14.4 Package：把多个 module 组织成一个项目

一个 module：

```text
sequence.py
```

可以放几个 function。

但随着项目增长，我们可能有：

```text
sequence.py
parsers.py
counts.py
```

这时候可以把它们放进一个目录：

```text
bioseq/
```

形成：

```text
bioseq/
├── __init__.py
├── sequence.py
├── parsers.py
└── counts.py
```

这就是我们目前最需要理解的：

> **package = 一组相关 module 组成的可导入代码结构。**

为了初学阶段保持结构明确，我们使用：

```text
__init__.py
```

它可以暂时是一个完全空的文件：

```python
```

于是整个项目可以变成：

```text
bioseq_project/
│
├── bioseq/
│   ├── __init__.py
│   ├── sequence.py
│   ├── parsers.py
│   └── counts.py
│
└── main.py
```

现在：

```text
sequence.py
```

放 sequence operations：

```python
def gc_content(seq):
    if len(seq) == 0:
        raise ValueError("Sequence is empty")

    gc = seq.count("G") + seq.count("C")

    return gc / len(seq)


def generate_kmers(seq, k):
    if k <= 0:
        raise ValueError("k must be positive")

    return [
        seq[i:i + k]
        for i in range(len(seq) - k + 1)
    ]
```

而：

```text
parsers.py
```

放 第 10–12 章 的 parser：

```python
def read_fasta(path):
    current_id = None
    sequence_parts = []

    with open(path) as f:
        for line_number, line in enumerate(
            f,
            start=1
        ):
            line = line.strip()

            if line == "":
                continue

            if line.startswith(">"):
                if current_id is not None:
                    yield (
                        current_id,
                        "".join(sequence_parts)
                    )

                current_id = line[1:].strip()

                if current_id == "":
                    raise ValueError(
                        f"Empty FASTA header "
                        f"at line {line_number}"
                    )

                sequence_parts = []

            else:
                if current_id is None:
                    raise ValueError(
                        f"Sequence before header "
                        f"at line {line_number}"
                    )

                sequence_parts.append(line)

    if current_id is not None:
        yield (
            current_id,
            "".join(sequence_parts)
        )
```

然后 `main.py`：

```python
from bioseq.parsers import read_fasta
from bioseq.sequence import gc_content


def main():
    for seq_id, seq in read_fasta(
        "assembly.fa"
    ):
        print(
            seq_id,
            len(seq),
            gc_content(seq)
        )


if __name__ == "__main__":
    main()
```

输出：

```text
contig1 38 0.5
contig2 32 0.5
contig3 16 0.5
```

执行：

```bash
python main.py
```

整个关系是：

```text
main.py
│
├── import bioseq.parsers
│              ↓
│          read_fasta
│
└── import bioseq.sequence
               ↓
           gc_content
```

这时候代码的职责已经开始非常清楚：

```text
parsers.py
↓
负责 file format → Python records

sequence.py
↓
负责 sequence operations

main.py
↓
负责把不同 function 组织成实际 workflow
```

这正好延续 第 10–12 章 的：

```text
parser
和
analysis
分开
```

现在更进一步：

> **连代码文件本身也按照职责分开。**

---

这里要顺便区分几个经常混用的词。

```text
module
```

通常可以先理解为：

```text
一个可 import 的 .py 文件
```

例如：

```text
sequence.py
```

而：

```text
package
```

可以包含多个 module：

```text
bioseq/
├── sequence.py
├── parsers.py
└── counts.py
```

至于：

```text
library
```

更多是一个比较宽泛的说法，可能指一整套可供使用的代码。

另外以后你会看到：

```bash
pip install ...
```

所谓“Python package”有时又是在说：

> 可以安装的 distribution。

所以现实中：

```text
package
```

这个词有几种相关但不完全一样的语境。

现在不用进入：

```text
pyproject.toml
build
wheel
PyPI
```

这些 packaging 细节。

当前阶段只需要牢牢掌握：

```text
.py
↓
module

多个相关 module
↓
package

import
↓
复用它们
```

就够了。

---

## 14.5 `collections`：`Counter` 与 `defaultdict`

现在我们终于回到 Python 标准库。

这部分之所以放在 Module / Package 这一章，而不是单独再拆一课，是因为：

```python
from collections import Counter
```

本身就是一个很好的真实 `import` 例子。

更重要的是，这两个数据结构会直接服务于后面的：

```text
k-mer counting
graph
genome assembly
```

---

**先看 `Counter`。**

以前统计 nucleotide：

```python
seq = "ATGCGGGAAA"

counts = {}

for base in seq:
    if base not in counts:
        counts[base] = 0

    counts[base] += 1

print(counts)
```

输出：

```text
{'A': 4, 'T': 1, 'G': 4, 'C': 1}
```

最后得到类似：

```python
{
    "A": 4,
    "T": 1,
    "G": 4,
    "C": 1
}
```

输出：

```text
{'A': 4, 'T': 1, 'G': 4, 'C': 1}
```

现在可以：

```python
from collections import Counter

seq = "ATGCGGGAAA"

counts = Counter(seq)

print(counts)
```

输出：

```text
Counter({'A': 4, 'G': 4, 'T': 1, 'C': 1})
```

直接得到一个类似 dictionary 的对象：

```python
Counter({
    "A": 4,
    "G": 4,
    "T": 1,
    "C": 1
})
```

输出：

```text
Counter({'A': 4, 'G': 4, 'T': 1, 'C': 1})
```

可以像 dictionary 一样：

```python
counts["A"]
```

输出：

```text
4
```

得到：

```text
4
```

```python
counts["C"]
```

输出：

```text
1
```

得到：

```text
1
```

一个非常方便的特点是：

```python
counts["N"]
```

输出：

```text
0
```

即使：

```text
N
```

从未出现，也会得到：

```text
0
```

而普通 dictionary：

```python
d["N"]
```

如果不存在，通常会：

```text
KeyError
```

---

`Counter` 不只可以数字符。

它真正的定义更接近：

> **统计 iterable 中各种 hashable object 出现了多少次。**

所以：

```python
genes = [
    "TP53",
    "EGFR",
    "TP53",
    "KRAS",
    "TP53"
]

counts = Counter(genes)
```

得到：

```python
Counter({
    "TP53": 3,
    "EGFR": 1,
    "KRAS": 1
})
```

输出：

```text
Counter({'TP53': 3, 'EGFR': 1, 'KRAS': 1})
```

同样，它特别适合 k-mer。

以前：

```python
seq = "ATGCGT"
k = 3
kmers = [
    seq[i:i+k]
    for i in range(len(seq) - k + 1)
]
print(kmers)
```

输出：

```text
['ATG', 'TGC', 'GCG', 'CGT']
```

```python
Counter(kmers)
```

输出：

```text
Counter({'ATG': 1, 'TGC': 1, 'GCG': 1, 'CGT': 1})
```

得到：

```python
[
    "ATG",
    "TGC",
    "GCG",
    "CGT"
]
```

输出：

```text
['ATG', 'TGC', 'GCG', 'CGT']
```

然后：

```python
counts = Counter(kmers)
```

即可。

甚至可以直接：

```python
counts = Counter(
    seq[i:i + k]
    for i in range(len(seq) - k + 1)
)
```

这里：

```python
seq[i:i + k]
for i in ...
```

是一个：

```text
generator expression
```

和 第 7 章 的 list comprehension 很像：

```python
[
    seq[i:i + k]
    for i in ...
]
```

只是去掉：

```text
[ ]
```

以后我们会再次系统使用。

这里先理解数据流：

```text
不断产生一个 k-mer
↓
Counter 接收
↓
直接计数
```

于是可以写：

```python
def kmer_counts(seq, k):
    if k <= 0:
        raise ValueError("k must be positive")

    return Count(
        seq[i:i + k]
        for i in range(len(seq) -k +1)
    )
```

调用：

```python
counts = kmer_counts(
    "ATATAT",
    2
)

print(counts)
```

k-mers 是：

```text
AT
TA
AT
TA
AT
```

所以：

```python
Counter({
    "AT": 3,
    "TA": 2
})
```

输出：

```text
Counter({'AT': 3, 'TA': 2})
```

这已经非常接近 第 20 章 的核心任务了。

`Counter` 还有：

```python
counts.most_common()
```

输出：

```text
[('ATG', 1), ('TGC', 1), ('GCG', 1), ('CGT', 1)]
```

例如：

```python
counts.most_common(1)
```

输出：

```text
[('ATG', 1)]
```

可以找最常见的一个。

对于：

```python
Counter({
    "AT": 3,
    "TA": 2
})
```

输出：

```text
Counter({'AT': 3, 'TA': 2})
```

得到：

```python
[("AT", 3)]
```

输出：

```text
[('AT', 3)]
```

注意返回的是：

```text
list of tuples
```

所以：

```python
most_common = counts.most_common(1)

kmer, count = most_common[0]
```

又重新使用了 第 4 章 的 tuple unpacking。

---

## 14.6 `defaultdict`：邻接表、默认值与副作用

接下来是：

```python
defaultdict
```

它最适合解释 graph。

假设以后我们有 edges：

```python
edges = [
    ("A", "B"),
    ("A", "C"),
    ("B", "D"),
    ("A", "D")
]
```

希望建立 adjacency list：

```python
{
    "A": ["B", "C", "D"],
    "B": ["D"]
}
```

输出：

```text
{'A': ['B', 'C', 'D'], 'B': ['D']}
```

普通 dictionary 可以：

```python
graph = {}

for source, target in edges:

    if source not in graph:
        graph[source] = []

    graph[source].append(target)
```

这里不断出现：

```python
if source not in graph:
    graph[source] = []
```

原因是：

```python
graph[source].append(target)
```

要求：

```python
graph[source]
```

输出：

```text
['B', 'C', 'D', 'D']
```

必须先存在一个 list。

`defaultdict` 可以自动完成这一步：

```python
from collections import defaultdict

graph = defaultdict(list)

for source, target in edges:
    graph[source].append(target)
```

就结束了。

第一次遇到：

```python
graph["A"]
```

输出：

```text
['B', 'C', 'D']
```

如果 `"A"` 不存在，

`defaultdict(list)` 会自动为它创建：

```python
[]
```

于是：

```python
graph["A"].append("B")
```

自然成立。

后来再：

```python
graph["A"].append("C")
```

就继续加入原来的 list。

最终：

```python
graph["A"]
```

输出：

```text
['B', 'C', 'D', 'B', 'C']
```

得到：

```python
["B", "C", "D"]
```

输出：

```text
['B', 'C', 'D']
```

---

为什么是：

```python
defaultdict(list)
```

输出：

```text
defaultdict(<class 'list'>, {})
```

而不是：

```python
defaultdict([])
```

报错：

```text
TypeError: first argument must be callable or None  (第 1 行)
```

因为它需要的是：

```text
一个 function / callable
```

告诉 Python：

> 当缺少 key 时，请创建什么对象？

`list` 本身可以被调用：

```python
list()
```

输出：

```text
[]
```

得到：

```python
[]
```

所以：

```python
defaultdict(list)
```

输出：

```text
defaultdict(<class 'list'>, {})
```

意思是：

```text
missing key
↓
调用 list()
↓
得到 []
```

类似地：

```python
defaultdict(int)
```

输出：

```text
defaultdict(<class 'int'>, {})
```

缺少 key 时：

```python
int()
```

输出：

```text
0
```

产生：

```text
0
```

所以也能计数：

```python
counts = defaultdict(int)

for base in seq:
    counts[base] += 1
```

但是如果任务本身就是：

> “数每种对象出现多少次”

通常：

```python
Counter
```

输出：

```text
<class 'collections.Counter'>
```

表达意图更加直接。

---

`defaultdict` 有一个很值得知道的小细节。

假设：

```python
graph = defaultdict(list)
```

然后仅仅访问：

```python
graph["missing"]
```

输出：

```text
[]
```

Python 就可能创建：

```python
"missing": []
```

也就是说：

> **访问不存在的 key 本身就可能修改 dictionary。**

所以如果你只是想问：

```text
这个 key 有什么值？
如果没有就临时返回 []
但不要改变 dictionary
```

普通 dictionary 的：

```python
graph.get("missing", [])
```

输出：

```text
[]
```

有时更加合适。

因此：

```text
defaultdict
```

不是：

> “比 dict 高级，所以以后全部用它。”

而是：

> **当“缺失 key 应该自动拥有某种默认容器”恰好符合算法逻辑时，它特别自然。**

在 genome assembly 中这种情况非常多：

```python
graph[node].append(neighbor)
```

所以后面我们会反复见到它。

---

## 14.7 从巨大脚本到小型 bioinformatics project

现在把这一章真正落到科研代码。

假设我们希望写一个工具：

```text
读取 assembly FASTA
↓
对每条 contig 计算
length
GC content
最常见 3-mer
↓
输出 summary.tsv
```

如果全部放一个文件当然可以。

但现在我们把它拆成：

```text
assembly_project/
│
├── bioseq/
│   ├── __init__.py
│   ├── sequence.py
│   ├── parsers.py
│   └── counts.py
│
└── main.py
```

---

`bioseq/sequence.py`：

```python
def gc_content(seq):
    if len(seq) == 0:
        raise ValueError("Sequence is empty")

    gc = seq.count("G") + seq.count("C")

    return gc / len(seq)
```

---

`bioseq/counts.py`：

```python
from collections import Counter


def kmer_counts(seq, k):
    if k <= 0:
        raise ValueError(
            "k must be positive"
        )

    return Counter(
        seq[i:i + k]
        for i in range(
            len(seq) - k + 1
        )
    )
```

---

`bioseq/parsers.py`：

```python
def read_fasta(path):
    current_id = None
    sequence_parts = []

    with open(path) as f:
        for line_number, line in enumerate(
            f,
            start=1
        ):
            line = line.strip()

            if line == "":
                continue

            if line.startswith(">"):
                if current_id is not None:
                    yield (
                        current_id,
                        "".join(sequence_parts)
                    )

                current_id = line[1:].strip()

                if current_id == "":
                    raise ValueError(
                        f"Empty FASTA header "
                        f"at line {line_number}"
                    )

                sequence_parts = []

            else:
                if current_id is None:
                    raise ValueError(
                        f"Sequence before header "
                        f"at line {line_number}"
                    )

                sequence_parts.append(line)

    if current_id is not None:
        yield (
            current_id,
            "".join(sequence_parts)
        )
```

---

`main.py`：

```python
from bioseq.counts import kmer_counts
from bioseq.parsers import read_fasta
from bioseq.sequence import gc_content


def summarize_assembly(
    input_path,
    output_path
):
    with open(output_path, "w") as outfile:

        outfile.write(
            "seq_id\tlength\tgc_content\t"
            "top_3mer\tcount\n"
        )

        for seq_id, seq in read_fasta(
            input_path
        ):
            counts = kmer_counts(seq, 3)

            if counts:
                top_3mer, count = (
                    counts.most_common(1)[0]
                )
            else:
                top_3mer = ""
                count = 0

            outfile.write(
                f"{seq_id}\t"
                f"{len(seq)}\t"
                f"{gc_content(seq)}\t"
                f"{top_3mer}\t"
                f"{count}\n"
            )


def main():
    summarize_assembly(
        "assembly.fa",
        "assembly_summary.tsv"
    )


if __name__ == "__main__":
    main()
```

## 14.8 数据流、职责分离与模块粒度

现在执行：

```bash
python main.py
```

整个数据流是：

```text
main.py
↓
read_fasta()
        ↓
bioseq/parsers.py

每条 sequence
↓
gc_content()
        ↓
bioseq/sequence.py

每条 sequence
↓
kmer_counts()
        ↓
bioseq/counts.py
        ↓
Counter

结果
↓
summary.tsv
```

这已经形成了一个非常重要的科研编程结构：

```text
I/O / parser
和
algorithm
和
workflow
分离
```

以后你修改：

```python
read_fasta()
```

报错：

```text
TypeError: read_fasta() missing 1 required positional argument: 'path'  (第 1 行)
```

只需要改：

```text
parsers.py
```

以后扩展：

```python
reverse_complement()
```

可以放：

```text
sequence.py
```

以后添加：

```python
dinucleotide_counts()
```

或者：

```python
kmer_counts()
```

报错：

```text
TypeError: kmer_counts() missing 2 required positional arguments: 'seq' and 'k'  (第 1 行)
```

放：

```text
counts.py
```

而：

```text
main.py
```

只负责回答：

> **这一次分析到底想把哪些步骤组合起来？**

这其实就是从：

```text
会写 Python
```

开始走向：

```text
会设计 Python 程序
```

---

这里还有一个非常值得现在形成的判断标准。

不要因为学会 module，就把每个 function 都拆成一个文件：

```text
gc_content.py
reverse_complement.py
kmer.py
length.py
...
```

那会重新回到 第 3 章 那种：

> **颗粒度切得过碎。**

文件组织和课程标题一样，都应该按照：

```text
logical responsibility
```

来分。

例如：

```text
sequence.py
```

可以自然包含：

```python
gc_content()
reverse_complement()
transcribe()
translate()
```

报错：

```text
TypeError: gc_content() missing 1 required positional argument: 'seq'  (第 1 行)
```

因为这些都是：

```text
sequence operations
```

而：


（示意，不运行）
```text
parsers.py
```

可以放：

```python
read_fasta()
read_fastq()
```

报错：

```text
TypeError: read_fasta() missing 1 required positional argument: 'path'  (第 1 行)
```

因为它们都是：

```text
file format → records
```

所以不是：

```text
一个 function = 一个 module
```

而是：

> **一组逻辑上相关的 function = 一个合理的 module。**

这和我们现在控制 章节小标题颗粒度，其实是完全相同的程序设计思想。

---

到这里，第 14 章 最需要留下来的心智模型只有几条：

```text

（示意，不运行）
.py file
↓
module
```

```text
多个相关 module
↓
package
```

```text
import
↓
复用已有代码
+
建立 namespace
```

```text
if __name__ == "__main__":
↓
只在“直接运行文件”时执行 main()
```

```text
Counter
↓
“我要统计每种对象出现多少次”
```

```text
defaultdict(list)
↓
“每个新 key 默认应该拥有一个空 list”
↓
非常适合 adjacency list
```

以及整个科研项目最终逐渐变成：

```text
parser
+
algorithm
+
workflow
```

而不是：

```text
一个 3000 行的 analysis.py
```

这就是这一章真正的目标。

---

## 练习

下面继续全部给出答案。建议先遮住答案自己做一次。

### 练习 1｜判断下面各个名字分别是什么

项目：

```text
project/
│
├── sequence.py
└── main.py
```

`sequence.py`：

```python
def gc_content(seq):
    return (
        seq.count("G") + seq.count("C")
    ) / len(seq)
```

`main.py`：

```python
import sequence

seq = "ATGC"

print(
    sequence.gc_content(seq)
)
```

输出：

```text
0.5
```

问题：

1. `sequence.py` 是什么？
2. `sequence` 是什么？
3. `gc_content` 是什么？
4. 输出是什么？

**答案：**

`sequence.py` 是一个 Python 文件，同时可以作为：

```text
module
```

被导入。

执行：

```python
import sequence
```

之后：

```python
sequence
```

输出：

```text
<module 'sequence'>
```

是当前 namespace 中指向这个 module 的名字。

而：

```python
sequence.gc_content
```

输出：

```text
<function gc_content>
```

是 module 中定义的 function。

对于：

```text
ATGC
```

GC 数量：

```text
G = 1
C = 1
```

长度：

```text
4
```

所以：

```text
2 / 4 = 0.5
```

输出：

```text
0.5
```

---

### 练习 2｜`import module` 和 `from module import ...`

有：

```text
sequence.py
```

其中：

```python
def gc_content(seq):
    ...
```

下面两种代码：

代码 1：

```python
import sequence

gc_content("ATGC")
```

输出：

```text
0.5
```

代码 2：

```python
from sequence import gc_content

gc_content("ATGC")
```

输出：

```text
0.5
```

哪一个可以直接运行？为什么？

**答案：**

代码 2 可以直接：

```python
gc_content("ATGC")
```

输出：

```text
0.5
```

因为：

```python
from sequence import gc_content
```

直接把：

```text
gc_content
```

这个名字放入当前 namespace。

代码 1：

```python
import sequence
```

只把：

```text
sequence
```

这个 module name 放进当前 namespace。

因此应该写：

```python
sequence.gc_content("ATGC")
```

输出：

```text
0.5
```

而不是：

```python
gc_content("ATGC")
```

输出：

```text
0.5
```

所以：

```text
import sequence
↓
sequence.gc_content()

from sequence import gc_content
↓
gc_content()
```

---

### 练习 3｜预测 `__name__` 的行为

文件：

```text
analysis.py
```

内容：

```python
def main():
    print("Running analysis")


if __name__ == "__main__":
    main()
```

输出：

```text
Running analysis
```

问题：

如果执行：

```bash
python analysis.py
```

会输出什么？

如果另一个文件：

```python
import analysis
```

又会输出什么？

**答案：**

直接：

```bash
python analysis.py
```

时：

```python
__name__ == "__main__"
```

输出：

```text
True
```

为：

```python
True
```

因此调用：

```python
main()
```

输出：

```text
Running analysis
```

输出：

```text
Running analysis
```

但：

```python
import analysis
```

时：

```python
__name__
```

输出：

```text
'__main__'
```

是 module name：

```text
analysis
```

所以：

```python
if __name__ == "__main__":
```

为：

```python
False
```

不会执行：

```python
main()
```

输出：

```text
Running analysis
```

因此不会输出：

```text
Running analysis
```

这正是 `__name__` guard 的目的。

---

### 练习 4｜使用 `Counter` 统计 nucleotide

给定：

```python
seq = "AAACCGT"
```

要求使用：

```python
Counter
```

输出：

```text
<class 'collections.Counter'>
```

统计 nucleotide。

并回答：

```python
counts["A"]
counts["C"]
counts["G"]
counts["T"]
counts["N"]
```

输出：

```text
0
```

分别是什么。

```python
from collections import Counter

seq = "AAACCGT"

counts = Counter(seq)
print(counts)
print(counts["A"])
print(counts["C"])
print(counts["G"])
print(counts["T"])
print(counts["N"])
print(counts)
```

输出：

```text
Counter({'A': 3, 'C': 2, 'G': 1, 'T': 1})
3
2
1
1
0
Counter({'A': 3, 'C': 2, 'G': 1, 'T': 1})
```

---

### 练习 5｜使用 `Counter` 统计 k-mer

给定：

```python
seq = "ATATAT"
k = 2
```

要求写：

```python
def kmer_counts(seq, k):
    ...
```

返回所有 2-mer 的出现次数。

```python
from collections import Counter

seq = "ATATAT"
k = 2

def kmer_counts(seq, k):

    if k <= 0:
        raise ValueError("k must be positive")

    kmer = [
        seq[i:i+k]
        for i in range(len(seq) - k + 1)
    ]

    return Counter(kmer)

kmer_counts(seq, 2)
```

输出：

```text
Counter({'AT': 3, 'TA': 2})
```


这里有一个很漂亮的数据流：

```text
range
↓
slicing
↓
generator expression
↓
Counter
```

后面的 k-mer / assembly 算法会大量复用这种组合。

---

### 练习 6｜用 `defaultdict` 建立 adjacency list

给定 directed edges：

```python
edges = [
    ("A", "B"),
    ("A", "C"),
    ("B", "D"),
    ("A", "D"),
    ("D", "A")
]
```

要求得到类似：

```python
{
    "A": ["B", "C", "D"],
    "B": ["D"],
    "D": ["A"]
}
```

输出：

```text
{'A': ['B', 'C', 'D'], 'B': ['D'], 'D': ['A']}
```

使用：

```python
defaultdict
```

输出：

```text
<class 'collections.defaultdict'>
```

完成。

```python
from collections import defaultdict

edges = [
    ("A", "B"),
    ("A", "C"),
    ("B", "D"),
    ("A", "D"),
    ("D", "A")
]

graph = defaultdict(list)

for source, target in edges:
    graph[source].append(target)

print(graph)
```

输出：

```text
defaultdict(<class 'list'>, {'A': ['B', 'C', 'D'], 'B': ['D'], 'D': ['A']})
```

为什么不用先：

```python
if source not in graph:
    graph[source] = []
```

因为：

```python
defaultdict(list)
```

输出：

```text
defaultdict(<class 'list'>, {})
```

已经告诉 Python：

```text
如果 key 不存在
↓
调用 list()
↓
创建 []
```

所以：

```python
graph[source].append(target)
```

可以直接执行。

这正是以后构建：

```text
overlap graph
de Bruijn graph
```

时非常常见的模式。

---

### 练习 7｜综合题：把脚本拆成 module

原始代码全部写在：

```text
analysis.py
```

中：

```python
from collections import Counter


def gc_content(seq):
    gc = seq.count("G") + seq.count("C")
    return gc / len(seq)


def kmer_counts(seq, k):
    return Counter(
        seq[i:i + k]
        for i in range(len(seq) - k + 1)
    )


seq = "ATATGCGCATAT"

print(
    gc_content(seq)
)

print(
    kmer_counts(seq, 3)
)
```

输出：

```text
0.3333333333333333
Counter({'ATA': 2, 'TAT': 2, 'ATG': 1, 'TGC': 1, 'GCG': 1, 'CGC': 1, 'GCA': 1, 'CAT': 1})
```

要求重构为：

```text
project/
│
├── bioseq/
│   ├── __init__.py
│   ├── sequence.py
│   └── counts.py
│
└── main.py
```

并保证：

```bash
python main.py
```

可以运行。


**答案：**

`bioseq/__init__.py`：

```python
```

暂时为空即可。

`bioseq/sequence.py`：

```python
def gc_content(seq):
    if len(seq) == 0:
        raise ValueError(
            "Sequence is empty"
        )

    gc = (
        seq.count("G")
        + seq.count("C")
    )

    return gc / len(seq)
```

`bioseq/counts.py`：

```python
from collections import Counter


def kmer_counts(seq, k):
    if k <= 0:
        raise ValueError(
            "k must be positive"
        )

    return Counter(
        seq[i:i + k]
        for i in range(
            len(seq) - k + 1
        )
    )
```

`main.py`：

```python
from bioseq.counts import kmer_counts
from bioseq.sequence import gc_content


def main():
    seq = "ATATGCGCATAT"

    print(
        gc_content(seq)
    )

    print(
        kmer_counts(seq, 3)
    )


if __name__ == "__main__":
    main()
```

输出：

```text
0.3333333333333333
Counter({'ATA': 2, 'TAT': 2, 'ATG': 1, 'TGC': 1, 'GCG': 1, 'CGC': 1, 'GCA': 1, 'CAT': 1})
```

现在：

```text
sequence.py
↓
sequence algorithm

counts.py
↓
counting algorithm

main.py
↓
本次实际 workflow
```

职责被清楚分开。

而且以后任何其他脚本都可以：

```python
from bioseq.sequence import gc_content
```

不需要重新复制 function。

---

最后再看一下目前走过的路线：

```text
第 2 章
Python object / variable / type

第 3 章
String / sequence

第 4 章
List / Tuple / reference

第 5 章
Dictionary / Set

第 6 章
if / for / while

第 7 章
Pythonic iteration / comprehension

第 8 章
Function / scope / exception

第 9 章
File / pathlib / text parsing

第 10–12 章
FASTA / FASTQ
parser / generator / streaming

第 14 章
Module / package
import / namespace
__name__
Counter / defaultdict
科研代码组织
```

到这里：

> **Phase II「生物信息学编程基础」正式完成。**

前十课最重要的结果并不是你记住了多少 Python method，而是现在已经可以理解一条完整的数据处理链：

```text
磁盘上的 genomics file
↓
Path
↓
open
↓
parser
↓
generator
↓
Python record
↓
sequence function
↓
Counter / dictionary / list
↓
analysis
↓
output file
```

同时还能把这些代码组织为：

```text
package
├── parser
├── sequence algorithm
└── utilities

main.py
└── workflow
```

下一章开始进入第三阶段：

```text
第 16 章
NumPy
```

我们会第一次真正进入：

```text
ndarray
shape
dtype
indexing
slicing
vectorization
```

对你来说这一阶段会和 R 的经验重新强烈接轨。

但一个非常关键的区别也会马上出现：

```text
Python list
≠
NumPy ndarray
```

以及：

```text
为什么 x * 2
```

对于：

```python
x = [1, 2, 3]
```

和：

```python
x = np.array([1, 2, 3])
```

会产生完全不同的结果。

这会是从“Python 编程”进入“Python 科学计算”的真正分界点。

---

# 第 15 章　类与对象：从 SeqRecord 到自定义 Dataset

到第 14 章为止，你已经能用函数、模块和 collections 把一段生物信息学流程拆成可复用的部件。但只要流程稍微长一点，数据和操作它的函数就会分居两地：序列存在一个 dict 里，计算 GC 的函数在另一个地方，校验逻辑又散落在第三处。这一章把“数据 + 行为”收拢到一个新单位——类（class），并从最小的 SeqRecord 一路写到第 24 章 PyTorch Dataset 所需要的那两个接口。

## 15.1 为什么需要类：函数与全局变量的困境

先看一段能跑的 FASTA 解析代码。为了不依赖文件，这里把内容直接放进 list：

```python
fasta_lines = [">seq1 first sequence", "ATGCGT", ">seq2 second sequence", "GGGAAAT"]

records = []
current_id = ""
current_seq = ""

def begin_record(header):
    global current_id, current_seq
    current_id = header[1:].split()[0]
    current_seq = ""

def append_sequence(line):
    global current_seq
    current_seq += line.strip()

def finish_record():
    global current_seq
    records.append({"id": current_id, "seq": current_seq})
    current_seq = ""

for line in fasta_lines:
    if line.startswith(">"):
        if current_id:
            finish_record()
        begin_record(line)
    else:
        append_sequence(line)

if current_id:
    finish_record()

print(records)
```

输出：

```text
[{'id': 'seq1', 'seq': 'ATGCGT'}, {'id': 'seq2', 'seq': 'GGGAAAT'}]
```

这段代码可以运行，但组织方式会随着需求增长迅速失控：

- `finish_record()` 依赖 `current_id` 和 `current_seq` 当前的值，函数签名上看不出来。
- 连续调用两次 `finish_record()`，同一条记录会被重复加入 `records`。
- 同时解析两个文件，或在循环里交替处理两个样本时，这组全局变量会互相覆盖。
- 第二次解析前必须手动清空 `records`，否则上一次的结果会混进来。

这就是全局变量的典型代价：状态是共享的，依赖关系却是隐藏的。程序小的时候你记得住；程序一大，连自己都不敢确定某个函数被调用时，那些全局变量到底是什么值。

把记录表示成 tuple 也不理想。`record[0]` 是 id 还是 seq，只有写代码的人知道；字段顺序一变，所有按下标访问的地方都会悄悄出错。换成 dict 解决了字段名可读性，但行为仍留在外面：`gc_content(record["seq"])`、`validate(record)` 这些函数都必须知道 dict 里有哪些键，写错 `record["sqe"]` 要等运行时才报错。

我们真正想要的，是一个自己知道 id、seq、description，也知道怎么算 GC 的对象（object），于是调用可以写成 `record.gc_content()`。数据属于对象，操作也属于对象；创建时校验一次，之后每个操作都默认拿到的是合法数据。这种“把数据和操作绑定在一起，只暴露必要接口”的思路，就是封装（encapsulation）的起点。

## 15.2 第一个类：`__init__`、`self` 与属性

定义类使用 `class` 关键字。下面是最小的 `SeqRecord`：

```python
class SeqRecord:
    def __init__(self, seq_id, seq):
        self.id = seq_id
        self.seq = seq.upper()


record = SeqRecord("seq1", "atgcgt")
print(record.id, record.seq)

r2 = SeqRecord("seq2", "GGGAAAT")
record.id = "seq1_renamed"
print(record.id, r2.id)
```

输出：

```text
seq1 ATGCGT
seq1_renamed seq2
```

输出是 `seq1 ATGCGT` 和 `seq1_renamed seq2`。这里发生了四件事。

第一，`class SeqRecord:` 创建了一个新的类型对象，它是“模板”，本身还不是一条具体的记录。

第二，`SeqRecord("seq1", "atgcgt")` 创建了一个实例（instance），也叫对象；实例才是真正装着 `id` 和 `seq` 的东西。

第三，Python 自动调用 `__init__`，把新创建的实例作为第一个参数传进去，这个参数就是 `self`。所以 `self.id = seq_id` 的意思是：把参数 `seq_id` 保存到当前实例的 `id` 属性（attribute）上。

第四，`__init__` 不应该返回任何值，它的工作是初始化对象，不是创建对象。你可以把它理解成构造方法（constructor），更准确地说，它是初始化方法（initializer）。Python 不需要 `new` 关键字。

修改 `record.id` 不会影响 `r2.id`。每个实例都有自己独立的一份属性；类只规定“应该有哪些属性、初始化时怎么赋值”。习惯上，所有属性都应该在 `__init__` 里第一次出现。虽然在类外面写 `record.source = "demo.fa"` 也能动态加属性，但这会让对象结构变得不可预测。

`self` 只是第一个参数的惯用名字，不是 Python 的保留字；换成 `this` 语法也成立，但请不要这么做。全世界的 Python 程序员都用 `self`，换名字只会让代码更难读。重要的是理解：`self` 指向调用这个函数时使用的那个实例。

## 15.3 方法：`self` 到底指谁

定义在类里面的函数叫方法（method），通过实例调用的方法叫实例方法（instance method）。下面给 `SeqRecord` 加上两个方法：

```python
class SeqRecord:
    def __init__(self, seq_id, seq):
        self.id = seq_id
        self.seq = seq.upper()

    def length(self):
        return len(self.seq)

    def gc_content(self):
        if not self.seq:
            return 0.0
        gc = self.seq.count("G") + self.seq.count("C")
        return gc / len(self.seq)


r1 = SeqRecord("seq1", "ATGCGT")
r2 = SeqRecord("seq2", "GGGAAAT")

print(r1.length(), r2.length())
print(r1.gc_content())
print(r2.gc_content())
```

输出：

```text
6 7
0.5
0.42857142857142855
```

当 Python 执行 `r1.gc_content()` 时，它找到 `r1`，在类 `SeqRecord` 中找到 `gc_content`，把 `r1` 作为第一个参数传进去，然后执行函数体。因此 `r1.gc_content()` 和 `SeqRecord.gc_content(r1)` 完全等价。

在函数体里，`self` 就是 `r1`；调用 `r2.gc_content()` 时，`self` 就是 `r2`。同一个方法被不同实例调用，操作的是不同实例的数据。这也是方法能复用的原因：逻辑写一次，数据由 `self` 带进来。

`r1.gc_content` 本身也是一个对象，叫绑定方法（bound method）。它已经把 `r1` 绑定进去了；执行 `bound = r1.gc_content` 之后，`bound()` 就会运行，不需要再传 `self`。

如果定义时漏了 `self`，调用 `r1.gc_content()` 会得到类似 `TypeError: gc_content() takes 0 positional arguments but 1 was given` 的错误。因为 Python 仍然会把 `r1` 作为第一个参数传进去，而函数没有参数接住它。反过来，如果方法里忘了写 `self.seq` 而只写 `seq`，那只是访问了一个普通变量，通常会得到 `NameError`。

## 15.4 `__repr__` 与 `__str__`：让对象可打印

如果不定义任何字符串表示，`print(record)` 看到的是 `<__main__.SeqRecord object at 0x...>`。默认的 `__repr__` 只告诉你“这是哪个类的对象”以及“它在内存里的地址”。

`__repr__` 和 `__str__` 都是特殊方法（special method，也叫 dunder method，因为名字两边各有两个下划线）。它们不是让你直接调用的，而是 Python 在特定场合替你调用：

- `__repr__` 面向开发者，用于调试、日志、容器显示，目标是“尽量无歧义地表示这个对象”。
- `__str__` 面向使用者，用于 `print()`，目标是“读起来舒服”。

在交互式环境里直接输入变量名，或者把对象放进 list 再打印，Python 用的是 `__repr__`。`print(obj)` 和 f-string 默认用 `__str__`；如果没有定义 `__str__`，就退回 `__repr__`。

```python
class SeqRecord:
    def __init__(self, seq_id, seq):
        self.id = seq_id
        self.seq = seq.upper()

    def __repr__(self):
        preview = self.seq if len(self.seq) <= 12 else self.seq[:12] + "..."
        return f"SeqRecord(id={self.id!r}, seq={preview!r})"

    def __str__(self):
        return f"{self.id}（{len(self.seq)} bp）"


record = SeqRecord("seq1", "ATGCGT")

print(record)
print(repr(record))
print([record])
```

输出：

```text
seq1（6 bp）
SeqRecord(id='seq1', seq='ATGCGT')
[SeqRecord(id='seq1', seq='ATGCGT')]
```

输出：

```text
seq1（6 bp）
SeqRecord(id='seq1', seq='ATGCGT')
[SeqRecord(id='seq1', seq='ATGCGT')]
```

f-string 里的 `!r` 表示“对值调用 `repr()`”。`self.id!r` 会给字符串加上引号，这样在输出里就能一眼看出它是字符串。一个合格的 `__repr__` 应该让你在调试时不用猜；如果序列很长，不要整个打印，截断预览即可。`__str__` 可以更自由，不必是合法的 Python 表达式，只要对读者友好就行。

## 15.5 封装：把 FASTA record 做成 `SeqRecord` 类

现在把前面的东西收拢成一个真正可用的 `SeqRecord`。它要有 id、seq、description，要能计算 GC，还要在创建时把非法数据挡在门外。这一节写的是简化版；Biopython 的 `SeqRecord` 也是同样的思路，只是字段更多：

```python
class SeqRecord:
    def __init__(self, seq_id, seq, description=""):
        if not seq_id:
            raise ValueError("seq_id 不能为空")

        seq = seq.upper()
        valid = set("ACGTN")
        illegal = set(seq) - valid
        if illegal:
            raise ValueError(f"序列 {seq_id} 含有非法字符：{sorted(illegal)}")

        self.id = seq_id
        self.seq = seq
        self.description = description

    @property
    def length(self):
        return len(self.seq)

    def gc_content(self):
        if not self.seq:
            return 0.0
        gc = self.seq.count("G") + self.seq.count("C")
        return gc / len(self.seq)

    def __repr__(self):
        preview = self.seq if len(self.seq) <= 12 else self.seq[:12] + "..."
        return f"SeqRecord(id={self.id!r}, seq={preview!r})"

    def __str__(self):
        return f"{self.id}（{len(self.seq)} bp）"


record = SeqRecord("seq1", "ATGCGT", "first sequence")
print(record)
print(record.length)
print(record.gc_content())
```

输出：

```text
seq1（6 bp）
6
0.5
```

`__init__` 是对象生命的入口，也是做校验最合适的地方。这里的规则是：`seq_id` 不能为空；序列统一转成大写；序列只能包含 `A`、`C`、`G`、`T`、`N`。一旦检查通过，对象就处于合法状态。这种“对象始终满足的条件”叫不变量（invariant）。之后 `gc_content()`、`length` 等方法都可以假设 `self.seq` 是合法的，不需要每次重复检查。

非法输入会立刻报错，而不是带着坏数据跑完整个流程：`SeqRecord("seq2", "ATGCX")` 会抛出 `ValueError`，消息是 `序列 seq2 含有非法字符：['X']`。这就是封装的实际价值：不是把代码藏起来，而是把“什么样的数据才合法”集中到一个地方，并强迫所有创建对象的人经过这个入口。

注意 `length` 上面的 `@property`。它把方法变成了一个只读特性（property）：访问时写 `record.length`，不加括号；尝试赋值会报 `AttributeError`。`record.length` 不是存储的值，而是每次访问时临时计算的，所以序列变化后长度不会出现“忘了更新”的问题。

你仍然可以在类外面直接写 `record.seq = "XYZ"`，Python 不会阻止。它没有 C++ 或 Java 那种编译期强制访问控制。社区约定是：以单下划线开头的属性，例如 `self._seq`，表示“内部使用，请不要从外面依赖它”，但这只是约定，不是锁。封装的边界靠设计者的纪律，而不是语言的强制；对外暴露稳定的方法，内部实现才可以替换。

## 15.6 继承：`class FastaRecord(SeqRecord)`

`SeqRecord` 已经能表示一条序列记录。FASTA 记录除了 id、seq、description，还多了一个来源文件；它还希望能输出 `>seq1 first sequence` 这样的 header。把 `SeqRecord` 的代码复制一份当然可以，但以后给父类修 bug 时，复制出来的那份不会自动修好。

继承（inheritance）解决的正是这个问题。让 `FastaRecord` 继承 `SeqRecord`，它就自动拥有父类（parent class，也叫超类 superclass）的属性和方法；子类（subclass）只写自己新增或需要改变的部分。

```python
class FastaRecord(SeqRecord):
    def __init__(self, seq_id, seq, description="", source=""):
        super().__init__(seq_id, seq, description)
        self.source = source

    def header(self):
        if self.description:
            return f">{self.id} {self.description}"
        return f">{self.id}"

    def __repr__(self):
        return f"FastaRecord(id={self.id!r}, source={self.source!r})"


record = FastaRecord("seq1", "ATGCGT", "first sequence", source="demo.fa")

print(record.header())
print(record.gc_content())
print(record.length)
print(isinstance(record, FastaRecord), isinstance(record, SeqRecord))
print(issubclass(FastaRecord, SeqRecord))
```

输出：

```text
>seq1 first sequence
0.5
6
True True
True
```

`FastaRecord` 的 `__init__` 没有直接写 `self.id = ...`，而是调用 `super().__init__(seq_id, seq, description)`。`super()` 返回“当前类的下一个类”，在这里就是 `SeqRecord`：先让父类按照它自己的规则初始化 id、seq、description，包括那些校验逻辑，然后子类再补充 `source`。这样校验逻辑只存在于一处，子类不会绕过它。

如果忘记调用 `super().__init__()`，`self.id` 和 `self.seq` 就不会存在。之后调用继承来的 `gc_content()` 时，就会得到类似 `AttributeError: 'FastaRecord' object has no attribute 'seq'` 的错误。

`FastaRecord` 定义了自己的 `__repr__`，这叫重写（override）：方法名相同，子类的版本覆盖父类的版本。`gc_content()` 和 `length` 没有重写，所以直接继承。`isinstance(record, SeqRecord)` 为 `True`，因为 `FastaRecord` 是 `SeqRecord` 的子类；反过来，一个 `SeqRecord` 实例不是 `FastaRecord`。

继承表达的是“is-a”（是一种）关系：`FastaRecord` 是一种 `SeqRecord`。这个判断很重要。如果两个东西只是“有关系”，而不是“是一种”，就不应该用继承。下一节的 `Genome` 就是典型例子。

## 15.7 组合优于继承：`Genome` 里放多个 `SeqRecord`

一个基因组（genome）包含很多条序列记录。写 `class Genome(FastaRecord)` 是不合适的：`Genome` 不是“一条更长的 FASTA 记录”，它“拥有”许多条记录。继承表达 is-a（是一种），而这里需要的是 has-a（拥有）。

用组合（composition）：`Genome` 内部保存一个 `SeqRecord` 的 list，把具体工作委托（delegation）给这些记录。

```python
class Genome:
    def __init__(self, name):
        self.name = name
        self.records = []

    def add(self, record):
        self.records.append(record)

    def total_length(self):
        return sum(record.length for record in self.records)

    def gc_content(self):
        total = self.total_length()
        if total == 0:
            return 0.0
        gc = sum(
            record.seq.count("G") + record.seq.count("C")
            for record in self.records
        )
        return gc / total

    def longest(self):
        if not self.records:
            return None
        return max(self.records, key=lambda record: record.length)


genome = Genome("demo")
genome.add(SeqRecord("seq1", "ATGCGT"))
genome.add(SeqRecord("seq2", "GGGAAAT"))

print(genome.total_length())
print(genome.gc_content())
print(genome.longest().id)
```

输出：

```text
13
0.46153846153846156
seq2
```

`Genome` 不需要知道 `SeqRecord` 内部怎么存序列，它只使用 `record.length` 和 `record.seq` 这两个接口。`total_length()` 对每条记录取 `.length`，`gc_content()` 对每条记录的数字段做统计。这种“把请求转给内部对象”的方式就是委托。

组合通常比继承耦合更弱：`Genome` 里的元素可以是 `SeqRecord`，也可以是 `FastaRecord`，甚至是任何提供 `.length` 和 `.seq` 的对象；换一种记录实现时，只要接口不变，`Genome` 就不用改。只要对象有相同的方法，就能被同一段代码使用，这种思路叫多态（polymorphism）。Python 不要求这些对象来自同一个父类，这种更宽松的风格常被称为鸭子类型（duck typing）。

经验法则是：**优先组合，只有在明确的 is-a 关系下才继承。** 继承不是“代码复用”的万能工具，它是最强的一种耦合，父类的变化会直接传到子类。

## 15.8 特殊方法：`__len__`、`__getitem__`、`__iter__`

Python 的很多内置操作并不要求对象继承某个类，而是检查对象有没有实现对应的特殊方法：

- `len(obj)` 会调用 `obj.__len__()`。
- `obj[index]` 会调用 `obj.__getitem__(index)`。
- `for item in obj` 会调用 `obj.__iter__()`，拿不到时再尝试用 `__getitem__` 从 0 开始迭代。

下面把 `Genome` 升级成一个“像序列一样”的容器：

```python
class Genome:
    def __init__(self, name, records=None):
        self.name = name
        self.records = [] if records is None else list(records)

    def add(self, record):
        self.records.append(record)

    def total_length(self):
        return sum(record.length for record in self.records)

    def __len__(self):
        return len(self.records)

    def __getitem__(self, index):
        return self.records[index]

    def __iter__(self):
        return iter(self.records)


genome = Genome("demo")
genome.add(SeqRecord("seq1", "ATGCGT"))
genome.add(SeqRecord("seq2", "GGGAAAT"))

print(len(genome))
print(genome[0])
print(genome[-1])
print(genome[0:2])

for record in genome:
    print(record.id, record.gc_content())
```

输出：

```text
2
seq1（6 bp）
seq2（7 bp）
[SeqRecord(id='seq1', seq='ATGCGT'), SeqRecord(id='seq2', seq='GGGAAAT')]
seq1 0.5
seq2 0.42857142857142855
```

现在 `Genome` 可以像 list 一样取长度、按下标访问、切片、遍历，虽然它内部根本不是 list，只是一个普通的类。

`__len__` 必须返回一个非负整数，`len()` 会检查返回值；返回负数会抛 `ValueError`，返回非整数会抛 `TypeError`。`__getitem__` 接收的 `index` 可以是整数，也可以是 `slice` 对象；`genome[0:2]` 传入的是 `slice(0, 2, None)`。这里直接把参数交给 list，所以两种情况都自然支持。`__iter__` 返回一个迭代器（iterator），`iter(self.records)` 返回 list 的迭代器，每次 `next()` 给出下一条记录，直到抛出 `StopIteration`。

如果删掉 `__iter__`，`for record in genome` 仍然可能工作：Python 会退而调用 `genome[0]`、`genome[1]`……直到 `__getitem__` 抛出 `IndexError`。但显式实现 `__iter__` 更清楚，也更适合那些不能随机访问、只能顺序读取的容器。

这一组约定叫序列协议（sequence protocol）。实现了它，列表推导式会走 `__iter__`，`len()` 会走 `__len__`，`in` 会通过迭代逐个比较。你不需要为每种操作写一个专门的方法，只要遵守协议，Python 就能用统一的方式操作你的对象。这也是后面 Dataset 的关键：PyTorch 只需要你实现 `__len__` 和 `__getitem__`，就能按索引取样本、组成批次（batch）。

## 15.9 类属性 vs 实例属性；可变默认参数的坑

### 类属性和实例属性

定义在类里面、但在方法外面的属性叫类属性（class attribute）；通过 `self.xxx = ...` 在方法里创建的属性叫实例属性（instance attribute）。

```python
class SeqRecord:
    category = "sequence record"

    def __init__(self, seq_id, seq):
        self.id = seq_id
        self.seq = seq


r1 = SeqRecord("seq1", "ATGCGT")
r2 = SeqRecord("seq2", "GGGAAAT")

print(SeqRecord.category, r1.category, r2.category)

r1.category = "custom record"

print(r1.category)
print(r2.category, SeqRecord.category)
```

输出：

```text
sequence record sequence record sequence record
custom record
sequence record sequence record
```

输出依次是三个 `sequence record`、一个 `custom record`，以及两个 `sequence record`。访问 `r1.category` 时，Python 先找 `r1` 自己的实例属性，找不到再找类属性。`r1.category = ...` 不会修改类属性，而是在 `r1` 上新建了一个同名实例属性，把类属性遮住了；`r2` 和类本身都不受影响。类属性适合放所有实例共享的常量或默认值，**不要用类属性存每个实例各自的可变数据。**

### 可变类属性会被所有实例共享

下面是一个很容易写出的错误：

```python
class Genome:
    records = []


g1 = Genome()
g2 = Genome()
g1.records.append("seq1")
print(g2.records)
```

输出：

```text
['seq1']
```

`g2.records` 也会显示 `['seq1']`。因为 `records = []` 只在类创建时执行一次，`g1` 和 `g2` 都没有自己的 `records`，于是都通过类属性找到同一个 list，然后一起修改它。正确做法是在 `__init__` 中为每个实例创建独立的 list：

```python
class Genome:
    def __init__(self, name):
        self.name = name
        self.records = []

    def add(self, record):
        self.records.append(record)
```

### 可变默认参数是同一个坑

函数和方法的默认参数也有同样的问题：

```python
class Genome:
    def __init__(self, name, records=[]):
        self.name = name
        self.records = records


g1 = Genome("g1")
g1.records.append("seq1")
g2 = Genome("g2")
print(g2.records)
print(g1.records is g2.records)
```

输出：

```text
['seq1']
True
```

输出 `['seq1']` 和 `True`。原因不是 Python 在针对类，而是默认参数的值只在函数定义时求值一次。`records=[]` 里的 list 在 `def` 执行时就创建好了，之后每次调用只要没有传入 `records`，拿到的都是同一个 list。这被称为可变默认参数（mutable default argument）的陷阱。

修复方式是使用 `None` 作为哨兵，在函数体里创建新 list：

```python
class Genome:
    def __init__(self, name, records=None):
        self.name = name
        self.records = [] if records is None else list(records)
```

`list(records)` 还有一层好处：即使调用者传进来一个 list，`Genome` 也保存它的副本，之后调用者修改原 list 不会影响对象内部。同样的规则适用于 dict、set，以及任何可变对象。

## 15.10 dataclass 与类型注解

像 `SeqRecord` 这样以“存几个字段”为主的类，写 `__init__`、`__repr__`、`__eq__` 很啰嗦。Python 提供了数据类（dataclass）来减少这种重复。

先看类型注解（type annotation）：它写在变量或参数后面，用冒号标出期望的类型，`->` 标出返回值类型。

```python
def gc_content(seq: str) -> float:
    gc: int = seq.count("G") + seq.count("C")
    return gc / len(seq)
```

`seq: str` 表示“希望传入字符串”，`-> float` 表示“返回浮点数”，`gc: int` 表示“这个局部变量是整数”。注解首先是给人看的，也可以被 IDE 和类型检查工具读取；Python 在运行时默认不会因为它而拒绝错误类型。也就是说，注解不是强制校验。

```python
from dataclasses import dataclass, field


@dataclass
class SeqRecord:
    id: str
    seq: str
    description: str = ""
    tags: list[str] = field(default_factory=list)

    def __post_init__(self):
        self.seq = self.seq.upper()

    def gc_content(self) -> float:
        if not self.seq:
            return 0.0
        gc = self.seq.count("G") + self.seq.count("C")
        return gc / len(self.seq)


record = SeqRecord("seq1", "atgcgt", "first sequence")
same = SeqRecord("seq1", "ATGCGT", "first sequence")

print(record)
print(record.gc_content())
print(record == same)

record.tags.append("reviewed")
print(record.tags)
print(same.tags)
```

输出：

```text
SeqRecord(id='seq1', seq='ATGCGT', description='first sequence', tags=[])
0.5
True
['reviewed']
[]
```

`@dataclass` 是写在类上面的装饰器（decorator）。它在类创建后读取字段注解，自动生成 `__init__`（按字段顺序赋值）、`__repr__`（显示字段名和值）和 `__eq__`（按字段值比较）。所以 `record == same` 是 `True`，而手写类默认比较的是“是不是同一个对象”。`record.tags.append("reviewed")` 只影响 `record`，`same.tags` 仍是空 list，因为 `field(default_factory=list)` 为每个实例分别创建 list。

dataclass 的字段顺序有规则：有默认值的字段必须放在没有默认值的字段后面。`description: str = ""` 可以，因为它在 `id` 和 `seq` 之后；如果放到前面，Python 会报错。不能直接写 `tags: list[str] = []`，dataclass 会阻止这种做法，因为它和前面说的可变默认参数是同一个坑；`default_factory=list` 的意思是“每次创建实例时调用一次 `list()`”。

`__post_init__` 是 dataclass 提供的钩子：自动生成的 `__init__` 执行完之后会调用它，适合放归一化和轻量校验，比如把序列转成大写。更复杂的校验也可以写在这里，但 dataclass 的定位是数据容器，不要把全部业务逻辑都塞进去。

`list[str]` 这种写法需要 Python 3.9 或更高版本；更旧的环境要用 `from typing import List`，然后写 `List[str]`。本书默认使用较新的 Python 3。`frozen=True` 可以让实例不可变，`slots=True` 可以减少内存占用，这些等需要时再查文档即可。

## 15.11 从 `SeqRecord` 到 `Dataset`：实现 `__len__` 与 `__getitem__`

现在把整章的知识接到下一站：PyTorch 的数据集。在深度学习中，数据集（Dataset）通常是一个映射式数据集（map-style dataset）：它知道一共有多少个样本，也知道怎样按索引取出第 `i` 个样本。PyTorch 的 `torch.utils.data.Dataset` 是一个供子类继承的基类（base class），它约定的核心接口正是 `__len__` 和 `__getitem__`。

在第 24 章你会写 `class MyDataset(Dataset):`，但那时真正要填的内容，和下面这个纯 Python 类没有区别。先不引入 torch，写一个 k-mer 数据集：

```python
class KmerDataset:
    def __init__(self, sequences, labels, k=3):
        if len(sequences) != len(labels):
            raise ValueError("sequences 与 labels 的长度必须一致")
        self.sequences = list(sequences)
        self.labels = list(labels)
        self.k = k

    def __len__(self):
        return len(self.sequences)

    def __getitem__(self, index):
        seq = self.sequences[index]
        label = self.labels[index]
        kmers = [
            seq[i:i + self.k]
            for i in range(len(seq) - self.k + 1)
        ]
        return kmers, label


dataset = KmerDataset(
    ["ATGCGT", "GGGAAAT", "TTAC"],
    [1, 0, 1],
    k=3,
)

print(len(dataset))
print(dataset[0])

for kmers, label in dataset:
    print(label, kmers)
```

输出：

```text
3
(['ATG', 'TGC', 'GCG', 'CGT'], 1)
1 ['ATG', 'TGC', 'GCG', 'CGT']
0 ['GGG', 'GGA', 'GAA', 'AAA', 'AAT']
1 ['TTA', 'TAC']
```

`dataset[0]` 返回 `(['ATG', 'TGC', 'GCG', 'CGT'], 1)`，`len(dataset)` 返回 3。`for` 循环能工作，是因为 Python 在没有 `__iter__` 时，会用 `__getitem__(0)`、`__getitem__(1)`……一直取到 `IndexError` 为止。`Dataset` 通常不要求 `__iter__`，因为它只需要支持“按索引取一个样本”。

训练时，`DataLoader` 会用 `len(dataset)` 知道数据集大小，决定一个轮次（epoch）有多少个批次；生成索引序列并打乱或按顺序取；对每个索引调用 `dataset[index]`，把样本收集成批次；最后调用 collate 函数，把多个样本拼成张量（tensor）。所以它不需要你提前把全部数据读进内存，只需要你保证 `__len__` 返回正确的样本数，`__getitem__` 对 `0 <= index < len(dataset)` 返回一个样本，而且每个样本的结构一致。

一个常见的设计原则是：`__init__` 只做轻量工作，`__getitem__` 做按需加载和预处理。大数据集可以在 `__init__` 只保存文件路径和索引，在 `__getitem__` 再读取对应记录；序列编码可以在 `__getitem__` 把 DNA 字符串映射成整数或张量；数据增强可以让每次返回的样本略有不同。这样内存占用低，DataLoader 也可以并行调用 `__getitem__`。

以后在 PyTorch 中会看到这样的形状，只作为引子，现在不需要运行：

```text
from torch.utils.data import Dataset

class KmerDataset(Dataset):
    def __init__(self, sequences, labels, k=3):
        ...
    def __len__(self): ...
    def __getitem__(self, index): ...
```

除了多了一个 `Dataset` 父类，结构和你刚才写的纯 Python 类完全一样。`Dataset` 并没有替你实现这两个方法，它只是规定它们应该存在。你真正要理解的是协议，而不是记住 import 语句。任何实现了 `__len__` 和 `__getitem__` 的对象，都可以按同样的方式被索引、遍历和采样；这就是特殊方法的力量。

## 15.12 什么时候不该写类

学完类之后，很容易走向另一个极端：把每个函数都塞进类里，最后得到一堆只有静态方法的 `Utils` 类。这通常不是好设计。

如果只是读一个小文件、算几个统计量、打印结果，完全没必要定义类：

```python
def gc_content(seq):
    if not seq:
        return 0.0
    return (seq.count("G") + seq.count("C")) / len(seq)


record = {"id": "seq1", "seq": "ATGCGT"}
print(record["id"])
print(gc_content(record["seq"]))
```

输出：

```text
seq1
0.5
```

这段代码短、直接、容易读。为一个只用一次的数据结构写类，反而增加了跳转和样板代码。适合不写类的情况还有：

- **纯计算，没有状态**：写成函数，函数容易测试、组合和复用。
- **固定字段、没有复杂行为**：用 dataclass，或者直接用 dict；需要不可变时可以用命名元组（NamedTuple）。
- **只有一组配置**：用 dict 或 dataclass，不要写一个 `Config` 类再加一堆取值方法。
- **工具函数集合**：直接放在模块里，不要包一个 `Utils` 类；模块本身就是命名空间。
- **脚本（script）的临时中间结果**：dict 足够，等结构稳定了再抽象。

一个实用的经验法则是“三次法则”：同样的数据结构、同样的校验、同样的操作重复出现三次以上，再考虑把它收拢成类。第一次先写函数，第二次观察重复，第三次再抽象。提前抽象和永不抽象一样有害。

当下面这些条件同时出现时，类通常值得写：有一组数据需要在多个操作之间保持在一起；这些操作需要共享状态，或者需要维护不变量；需要控制创建过程，挡住非法输入；需要实现 Python 的协议，例如 `__len__`、`__getitem__`、`__iter__`；需要让调用方只依赖稳定接口，而不关心内部实现。`SeqRecord`、`Genome`、`KmerDataset` 都符合这些条件。

判断标准可以很简单：**如果这个类被删掉，代码会变得更难表达，那它就有存在的价值；如果只是把函数换了个地方放，那它大概不该存在。**

## 15.13 本章小结

这一章从“函数加全局变量”的困境出发，一路写到了 PyTorch Dataset 所需要的接口。把关键点收拢一下：

- 类（class）是创建对象的模板；实例（instance）是具体的对象。类定义属性和方法，实例保存自己的数据。
- `__init__` 在实例创建后自动调用，`self` 指向当前实例；实例属性在 `__init__` 中初始化。
- 方法是定义在类里的函数。`r1.gc_content()` 等价于 `SeqRecord.gc_content(r1)`；`self` 由 Python 自动传入。
- 封装把数据和操作放在一起，并在 `__init__` 等边界上校验，维护对象的不变量。
- 继承表达 is-a：`FastaRecord` 是一种 `SeqRecord`，用 `super().__init__` 复用父类初始化。
- 组合表达 has-a：`Genome` 拥有多条记录，把统计工作委托给记录本身。优先组合，除非确实是 is-a。
- `__len__`、`__getitem__`、`__iter__` 让对象像序列一样工作，这就是序列协议；`Dataset` 只需要前两个。
- 类属性由所有实例共享，实例属性各自独立；可变类属性和可变默认参数都会导致实例之间串数据。
- dataclass 用类型注解自动生成 `__init__`、`__repr__`、`__eq__`，适合以字段为主的数据容器。

下一章开始进入 NumPy，你会看到另一种组织数据的方式：把大量同类型的数值放进 ndarray，用向量化（vectorization）代替逐元素循环。但类并没有消失。到了第 24 章，你仍然要写 `class MyDataset(Dataset):`，实现 `__len__` 和 `__getitem__`；那时你会重新用到这一章的所有内容，只不过数据从 DNA 字符串变成了张量。

第 24 章还会出现 `class MyModel(nn.Module):`。它同样是在类里写 `__init__` 和 `forward`，同样通过 `self` 保存层和参数；这一章打下的基础可以直接迁移过去。

## 练习

### 练习 1｜把第 12 章的 parser 改造成类

第 12 章的 `read_fasta(lines)` 逐个读取 FASTA 行，产生 `(id, seq)` 形式的记录。请把它改造成 `FastaParser` 类，要求：

- `__init__(self, lines)` 保存输入，并把传入的行复制成 list；
- `parse()` 返回 `SeqRecord` 列表，并保留 header 中的 description；
- 解析结果缓存起来，第二次调用 `parse()` 不重复解析；
- `__len__` 返回解析出的记录数。

用本章 15.5 节的 `SeqRecord` 测试：解析两条记录，打印记录数、第一条的 id、description 和 GC 含量。

<details class="answer"><summary>参考答案</summary>

```python
class FastaParser:
    def __init__(self, lines):
        self.lines = list(lines)
        self._records = None

    def parse(self):
        if self._records is not None:
            return self._records

        records = []
        seq_id = None
        description = ""
        parts = []

        for line in self.lines:
            line = line.strip()
            if not line:
                continue
            if line.startswith(">"):
                if seq_id is not None:
                    records.append(SeqRecord(seq_id, "".join(parts), description))
                header = line[1:].split(maxsplit=1)
                seq_id = header[0]
                description = header[1] if len(header) > 1 else ""
                parts = []
            else:
                parts.append(line)

        if seq_id is not None:
            records.append(SeqRecord(seq_id, "".join(parts), description))

        self._records = records
        return self._records

    def __len__(self):
        return len(self.parse())


lines = [">seq1 first sequence", "ATGCGT", ">seq2 second sequence", "GGGAAAT"]

parser = FastaParser(lines)
print(len(parser))
print(parser.parse()[0].id)
print(parser.parse()[0].description)
print(parser.parse()[0].gc_content())
```

输出：

```text
2
seq1
first sequence
0.5
```

关键点：`list(lines)` 保证输入是列表，也避免调用者之后修改原列表影响解析；`_records` 初始为 `None`，表示“还没解析”，解析完成后保存结果，`__len__` 复用同一份缓存；header 用 `split(maxsplit=1)` 分成 id 和 description；`SeqRecord` 承担校验和 GC 计算，parser 只负责“把文本变成对象”。

</details>

### 练习 2｜写一个可迭代的序列容器

实现 `SeqCollection` 类，内部用一个 list 保存多条 `SeqRecord`，要求支持：

- `len(collection)`；
- `collection[0]`、`collection[-1]` 和 `collection[0:2]`；
- `for record in collection`；
- `add(record)` 添加记录；
- `filter_by_gc(threshold)` 返回一个新的 `SeqCollection`，只包含 GC 含量大于等于阈值的记录。

用三条记录测试，其中一条 GC 含量低于 0.5，打印过滤前后的 id 列表。

<details class="answer"><summary>参考答案</summary>

```python
class SeqCollection:
    def __init__(self, records=None):
        self.records = [] if records is None else list(records)

    def add(self, record):
        self.records.append(record)

    def __len__(self):
        return len(self.records)

    def __getitem__(self, index):
        return self.records[index]

    def __iter__(self):
        return iter(self.records)

    def filter_by_gc(self, threshold):
        selected = [record for record in self.records if record.gc_content() >= threshold]
        return SeqCollection(selected)


collection = SeqCollection([
    SeqRecord("seq1", "ATGCGT"),
    SeqRecord("seq2", "GGGAAAT"),
    SeqRecord("seq3", "AT"),
])

print(len(collection))
print(collection[0].id)
print([record.id for record in collection])

high_gc = collection.filter_by_gc(0.5)
print([record.id for record in high_gc])
```

输出：

```text
3
seq1
['seq1', 'seq2', 'seq3']
['seq1']
```

`collection[0:2]` 返回的是 list，不是 `SeqCollection`，因为 `__getitem__` 把 slice 直接交给了内部 list。如果希望切片也返回 `SeqCollection`，可以在 `__getitem__` 中判断 `isinstance(index, slice)` 再包一层。这个选择没有绝对对错，关键是想清楚调用者需要什么。

</details>

### 练习 3｜可变默认参数的 bug

下面的 `Experiment` 类有一个 bug：

```python
class Experiment:
    def __init__(self, name, samples=[]):
        self.name = name
        self.samples = samples

    def add_sample(self, sample):
        self.samples.append(sample)
```

依次执行 `e1 = Experiment("e1")`、`e1.add_sample("S1")`、`e2 = Experiment("e2")`、`print(e2.samples)`，问题如下：

- 输出是什么？为什么？
- 用 `@dataclass` 重写，要求 `samples` 默认为空列表，且每个实例的列表互相独立，同时保留 `add_sample()`。
- 如果把 `samples` 的默认值换成不可变的整数 `0`，还会出现同样的问题吗？

<details class="answer"><summary>参考答案</summary>

输出是 `['S1']`。`samples=[]` 只在 `def __init__` 执行时创建一次，之后所有没有传入 `samples` 的实例共享同一个 list。`e1.add_sample("S1")` 修改的是这个共享 list，所以 `e2.samples` 也看到了 `S1`。

用 `field(default_factory=list)` 重写：

```python
from dataclasses import dataclass, field


@dataclass
class Experiment:
    name: str
    samples: list[str] = field(default_factory=list)

    def add_sample(self, sample):
        self.samples.append(sample)


e1 = Experiment("e1")
e1.add_sample("S1")
e2 = Experiment("e2")

print(e1.samples)
print(e2.samples)
```

输出：

```text
['S1']
[]
```

输出 `['S1']` 和 `[]`。`default_factory=list` 会在每次创建实例时调用一次 `list()`，所以 `e1.samples` 和 `e2.samples` 是两个不同的列表。

如果把默认值换成整数 `0`，不会出现同样的问题。整数是不可变对象，即使所有实例共享它，也没有 `append()` 之类的方法能修改它。问题只出在可变默认值上，例如 list、dict、set，以及自定义的可变对象。

</details>

### 练习 4｜继承并增加编码区判断

本章的 `FastaRecord` 表示一条 FASTA 记录。请定义子类 `CodingRecord`，增加 `is_coding()` 方法，判断规则是：

- 序列以 `ATG` 开头；
- 序列长度是 3 的倍数；
- 序列以 `TAA`、`TAG` 或 `TGA` 结尾；
- 长度至少为 6。

再重写 `__str__`，输出形如 `gene1（9 bp，coding）` 或 `gene1（8 bp，non-coding）`。用 `ATGGCTTAA` 和 `ATGGCTTA` 各测试一次，并确认继承来的 `gc_content()` 仍然可用。

<details class="answer"><summary>参考答案</summary>

```python
class CodingRecord(FastaRecord):
    stop_codons = {"TAA", "TAG", "TGA"}

    def is_coding(self):
        if len(self.seq) < 6:
            return False
        if not self.seq.startswith("ATG"):
            return False
        if len(self.seq) % 3 != 0:
            return False
        return self.seq[-3:] in self.stop_codons

    def __str__(self):
        status = "coding" if self.is_coding() else "non-coding"
        return f"{self.id}（{len(self.seq)} bp，{status}）"


coding = CodingRecord("gene1", "ATGGCTTAA", source="demo.fa")
not_coding = CodingRecord("gene2", "ATGGCTTA", source="demo.fa")

print(coding.is_coding())
print(coding)
print(coding.gc_content())

print(not_coding.is_coding())
print(not_coding)
```

输出：

```text
True
gene1（9 bp，coding）
0.3333333333333333
False
gene2（8 bp，non-coding）
```

`gene1` 的长度是 9，满足所有条件；`gene2` 的长度是 8，不是 3 的倍数，因此不是 coding。`gc_content()` 没有在子类中重写，它从 `SeqRecord` 继承下来，仍然读取 `self.seq`，所以可以直接使用。`CodingRecord` 不需要写 `__init__`，它直接继承 `FastaRecord` 的初始化方法；如果以后要增加字段，再写 `__init__` 并调用 `super().__init__`。

</details>

### 练习 5｜写一个给未来 PyTorch 用的 Dataset

实现 `EncodedDataset` 类，把 DNA 序列编码成整数列表。要求：

- `__init__(self, sequences, labels, base_to_int=None)`：检查 `sequences` 和 `labels` 长度一致，不一致时抛出 `ValueError`；`base_to_int` 默认为 `A → 0、C → 1、G → 2、T → 3、N → 4`；
- `__len__` 返回样本数量；
- `__getitem__` 返回 `(encoded, label)`，其中 `encoded` 是整数列表，碱基要先转成大写再查表；
- 用 `len()`、`dataset[0]` 和 `for` 循环测试。

不需要导入 torch。写完后说明：如果以后把这个类改成 PyTorch 的 `Dataset` 子类，需要改哪一行。

<details class="answer"><summary>参考答案</summary>

```python
class EncodedDataset:
    def __init__(self, sequences, labels, base_to_int=None):
        if len(sequences) != len(labels):
            raise ValueError("sequences 与 labels 的长度必须一致")

        self.sequences = list(sequences)
        self.labels = list(labels)

        if base_to_int is None:
            base_to_int = {
                base: index
                for index, base in enumerate("ACGTN")
            }
        self.base_to_int = base_to_int

    def __len__(self):
        return len(self.sequences)

    def __getitem__(self, index):
        seq = self.sequences[index]
        label = self.labels[index]
        encoded = [self.base_to_int[base] for base in seq.upper()]
        return encoded, label


dataset = EncodedDataset(["ATGCGT", "GGGAAAT", "TTAC"], [1, 0, 1])

print(len(dataset))
print(dataset[0])

for encoded, label in dataset:
    print(label, encoded)
```

输出：

```text
3
([0, 3, 2, 1, 2, 3], 1)
1 [0, 3, 2, 1, 2, 3]
0 [2, 2, 2, 0, 0, 0, 3]
1 [3, 3, 0, 1]
```

`dataset[0]` 是 `([0, 3, 2, 1, 2, 3], 1)`：按 `A=0、C=1、G=2、T=3、N=4` 的映射，`ATGCGT` 对应 `0, 3, 2, 1, 2, 3`。

这个类已经满足 PyTorch `Dataset` 的接口。如果以后要改成 PyTorch 子类，只需要把类定义改成 `class EncodedDataset(Dataset):`，并在文件开头导入 `from torch.utils.data import Dataset`；`__len__` 和 `__getitem__` 的方法体不需要改动。这正是本章反复强调的重点：接口比继承更重要。

如果序列里出现未知字符，`self.base_to_int[base]` 会抛出 `KeyError`。在实际项目中，你可以选择显式校验并给出更友好的错误信息，或者用 `self.base_to_int.get(base, 4)` 把未知碱基统一映射到 `N` 的编码。

</details>

---

# 第 16 章　NumPy：从 Python list 进入科学计算

## 16.1 `ndarray`：NumPy 为什么需要自己的数据结构？

首先按照惯例：

```python
import numpy as np
```

这里：

```python
np
```

输出：

```text
<module 'numpy'>
```

只是：

```python
numpy
```

这个 module 的 alias。

这正好使用了 第 14 章 学过的：

```python
import ... as ...
```

以后几乎所有 NumPy 代码都使用：

```python
np
```

输出：

```text
<module 'numpy'>
```

---

### 从 list 创建 array

最简单：

```python
x = np.array([1, 2, 3, 4])
```

查看：

```python
x
```

输出：

```text
array([1, 2, 3, 4])
```

得到：

```python
array([1, 2, 3, 4])
```

类型：

```python
type(x)
```

输出：

```text
<class 'numpy.ndarray'>
```

得到：

```python
numpy.ndarray
```

`ndarray` 可以理解成：

```text
n-dimensional array
```

也就是：

> **N 维数组。**

一维：

```python
x = np.array([1, 2, 3])
```

二维：

```python
x = np.array([
    [1, 2, 3],
    [4, 5, 6]
])
```

三维、四维当然也可以。

以后到了 deep learning：

```text
sequence
↓
matrix
↓
tensor
```

这种多维思维会变得非常重要。

---

为什么不继续使用 Python list？

关键不只是：

```text
NumPy 更快
```

而是：

> **NumPy array 是专门为大量同类型 numerical data 和 multidimensional computation 设计的数据结构。**

例如：

```python
x = [1, 2, 3]
```

Python list 可以保存完全不同的对象：

```python
x = [
    "TP53",
    19149,
    0.52,
    True
]
```

这是合法的。

因为 list 本质上是：

> 通用 object container。

而 NumPy array 更强调：

```text
一块规则的数据
+
统一 dtype
+
明确 shape
+
高效数值运算
```

例如：

```python
x = np.array([
    10,
    20,
    30,
    40
])
```

这些值通常共享同一种 numerical representation。

这也是 NumPy 能做高效 vectorized computation 的基础。

---

## 16.2 Python list 和 NumPy array 不要画等号

看：

```python
a = [1, 2, 3]
b = np.array([1, 2, 3])
```

它们看起来很像：

```text
[1, 2, 3]
```

但行为很不一样。

加法：

```python
a + a
```

输出：

```text
[1, 2, 3, 1, 2, 3]
```

得到：

```python
[1, 2, 3, 1, 2, 3]
```

因为 list 的：

```python
+
```

表示 concatenation。

而：

```python
b + b
```

输出：

```text
array([2, 4, 6])
```

得到：

```python
array([2, 4, 6])
```

这是 element-wise addition。

再例如：

```python
a * 3
```

输出：

```text
[1, 2, 3, 1, 2, 3, 1, 2, 3]
```

得到：

```python
[
    1, 2, 3,
    1, 2, 3,
    1, 2, 3
]
```

输出：

```text
[1, 2, 3, 1, 2, 3, 1, 2, 3]
```

但：

```python
b * 3
```

输出：

```text
array([3, 6, 9])
```

得到：

```python
array([3, 6, 9])
```

因此后面看到：

```python
x + 1
x * 2
x / 100
x ** 2
```

输出：

```text
array([ 100,  400,  900, 1600])
```

一定先问：

```text
x 是 Python list
还是
NumPy ndarray？
```

这会直接决定代码含义。

---

## 16.3 `shape`、`ndim`、`size` 与 `dtype`：一个 array 不只是“一堆数字”

NumPy array 有几个属性非常重要：

```python
x.shape
x.ndim
x.size
x.dtype
```

输出：

```text
dtype('int64')
```

它们以后会一直出现。

---

先看一维 array：

```python
x = np.array([
    10,
    20,
    30,
    40
])
```

执行：

```python
x.shape
```

输出：

```text
(4,)
```

得到：

```python
(4,)
```

这个：

```text
(4,)
```

是一个 tuple。

第 4 章 学过 tuple，现在终于遇到一个非常典型的真实用途。

它表示：

> 这个 array 在唯一的 dimension 上有 4 个元素。

注意：

```python
(4,)
```

不是：

```python
(4)
```

输出：

```text
4
```

前者是一个单元素 tuple。

---

查看：

```python
x.ndim
```

输出：

```text
1
```

得到：

```text
1
```

表示：

```text
1 dimension
```

而：

```python
x.size
```

输出：

```text
4
```

得到：

```text
4
```

表示：

> array 中总共有 4 个元素。

所以：

```text
shape
→ 每一个 dimension 的大小

ndim
→ 一共有几个 dimension

size
→ 一共有多少个元素
```

---

现在看二维：

```python
x = np.array([
    [1, 2, 3],
    [4, 5, 6]
])
```

可以先把它想象成：

```text
1 2 3
4 5 6
```

这时候：

```python
x.shape
```

输出：

```text
(2, 3)
```

得到：

```python
(2, 3)
```

也就是：

```text
2 rows
3 columns
```

而：

```python
x.ndim
```

输出：

```text
2
```

得到：

```text
2
```

`size`：

```python
x.size
```

输出：

```text
6
```

得到：

```text
6
```

因为总元素数量是：

```text
2 × 3 = 6
```

所以：

```text
shape = (2, 3)
ndim  = 2
size  = 6
```

以后你看到深度学习：

```text
(batch_size, sequence_length, channels)
```

或者：

```text
(batch_size, sequence_length, embedding_dim)
```

其实本质上仍然是在描述：

```python
array.shape
```

只是每个 dimension 有明确的生物学或模型含义。

---

## 16.4 `dtype`：NumPy 对数据类型更加敏感

假设：

```python
x = np.array([
    1,
    2,
    3
])
```

查看：

```python
x.dtype
```

输出：

```text
dtype('int64')
```

可能得到：

```text
dtype('int64')
```

不同操作系统或环境具体显示可能有所不同，例如也可能看到其他 integer width。

真正重要的是：

```text
int
```

---

如果：

```python
x = np.array([
    1.2,
    2.5,
    3.8
])
```

那么：

```python
x.dtype
```

输出：

```text
dtype('float64')
```

通常类似：

```text
float64
```

这里出现了：

```text
64
```

表示使用多少 bit 存储一个数值。

以后你会经常遇到：

```text
int32
int64

float32
float64

bool
```

而 deep learning 中：

```text
float32
```

尤其常见。

---

这里和 Python list 有一个非常重要的区别。

Python list：

```python
x = [
    1,
    2.5,
    True
]
```

每个位置可以装不同类型对象。

NumPy array：

```python
x = np.array([
    1,
    2.5,
    3
])
```

NumPy 通常会寻找一个可以统一表示所有值的 dtype。

结果：

```python
x
```

输出：

```text
array([1. , 2.5, 3. ])
```

可能是：

```python
array([1. , 2.5, 3. ])
```

dtype：

```text
float64
```

因为：

```text
integer
+
float
↓
统一为 float
```

这叫：

```text
type promotion
```

现在不需要记规则，但要建立：

> **一个 ndarray 通常有一个统一 dtype。**

---

更明显的例子：

```python
x = np.array([
    1,
    2,
    "TP53"
])
```

NumPy 为了让整个 array 使用统一 dtype，可能会把数字也转成 string：

```text
"1"
"2"
"TP53"
```

所以不要因为 NumPy 可以塞 mixed data，就把它当成 list 使用。

科研中应该问：

> **这个 array 在概念上是不是同一类数据？**

---

#### 创建 array 时指定 dtype

也可以明确写：

```python
x = np.array(
    [1, 2, 3],
    dtype=float
)
```

于是：

```python
x
```

输出：

```text
array([1., 2., 3.])
```

得到：

```python
array([1., 2., 3.])
```

也可以：

```python
x = np.array(
    [1, 2, 3],
    dtype=np.float32
)
```

以后进入 PyTorch 时：

```text
dtype
```

会非常重要。

---

### 常见 array 创建方式

除了：

```python
np.array(...)
```

以后经常看到：

```python
np.zeros(5)
```

输出：

```text
array([0., 0., 0., 0., 0.])
```

```python
np.ones(4)
```

输出：

```text
array([1., 1., 1., 1.])
```

---

二维也可以：

```python
np.zeros((2,3))
```

输出：

```text
array([[0., 0., 0.],
       [0., 0., 0.]])
```


注意：

```python
(2, 3)
```

是：

```text
shape
```

---

还有一个你会非常熟悉的：

```python
np.arange(5)
```

输出：

```text
array([0, 1, 2, 3, 4])
```

```python
np.arange(2,10,2)
```

输出：

```text
array([2, 4, 6, 8])
```

和range的区别是：

```python
range(...)
```

产生一个：

```text
range object
```

而：

```python
np.arange(...)
```

直接创建一个：

```text
ndarray
```

对于浮点间隔，以后还会遇到：

```python
np.linspace()
```

报错：

```text
TypeError: linspace() missing 2 required positional arguments: 'start' and 'stop'  (第 1 行)
```

但这一章不用把所有 array constructors 都背一遍。

目前真正值得熟悉的是：

```python
np.array()
np.zeros()
np.ones()
np.arange()
```

报错：

```text
TypeError: array() missing required argument 'object' (pos 0)  (第 1 行)
```

---

## 16.5 Indexing、Slicing 与修改 array

好消息是：

> 前面学习 Python string / list 时掌握的很多 indexing 思维可以直接迁移。

例如：

```python
x = np.array(
    [10,20,30,40,50]
)
```

---

第一个元素：

```python
x[0]
```

输出：

```text
np.int64(10)
```

最后一个：

```python
x[-1]
```

输出：

```text
np.int64(50)
```

slice:

```python
x[1:4]
```

输出：

```text
array([20, 30, 40])
```

所以依然是：

```text
start inclusive
stop exclusive
```

也就是：

```python
[start:stop)
```

和 Python string / list 完全一致。

---

步长也一样：

```python
x[::2]
```

输出：

```text
array([10, 30, 50])
```

反转：

```python
x[::-1]
```

输出：

```text
array([50, 40, 30, 20, 10])
```

### 二维 indexing

假设：

```python
x = np.array([
    [10, 20, 30],
    [40, 50, 60]
])

x
```

输出：

```text
array([[10, 20, 30],
       [40, 50, 60]])
```

```python
x.shape
```

输出：

```text
(2, 3)
```

如果想取：

```text
row 0
column 1
```

可以：

```python
x[0, 1]
```

输出：

```text
np.int64(20)
```

这一点和普通 nested list 的写法略有区别。

Python nested list 通常：

```python
x[0][1]
```

输出：

```text
np.int64(20)
```

NumPy 更典型的是：

```python
x[0, 1]
```

输出：

```text
np.int64(20)
```

也就是：

```text
array[row, column]
```

---

取第一行：

```python
x[0,:]
```

输出：

```text
array([10, 20, 30])
```

这里：

```python
:
```

表示：

> 这个 dimension 全部都要。

所以：

```python
x[0, :]
```

输出：

```text
array([10, 20, 30])
```

可以读成：

```text
row 0
+
all columns
```

---

取第一列：

```python
x[:, 0]
```

输出：

```text
array([10, 40])
```

读成：

```text
all rows
+
column 0
```

## 16.6 ndarray 是 mutable

和 list 一样：

```python
x = np.array([1,2,3])
x[0] = 100
x
```

输出：

```text
array([100,   2,   3])
```

所以：

```text
str
→ immutable

list
→ mutable

ndarray
→ mutable
```

---

但 NumPy slicing 有一个非常值得现在就知道的陷阱。

看：

```python
x = np.array([
    10,
    20,
    30,
    40
])

y = x[1:3]
```

此时：

```python
y
```

输出：

```text
array([20, 30])
```

得到：

```python
array([20, 30])
```

你可能很自然地认为：

```text
y 是 x 的独立副本
```

但 NumPy 为了效率，很多基本 slicing 返回的是：

```text
view
```

也就是说：

> `y` 可能仍然共享 `x` 原来的数据。

例如：

```python
y[0] = 999
```

那么：

```python
x
```

输出：

```text
array([ 10, 999,  30,  40])
```

可能已经变成：

```python
array([
    10,
    999,
    30,
    40
])
```

这对 R 用户尤其容易意外。

可以暂时画成：

```text
x
↓
[10, 20, 30, 40]
      ↑   ↑
      └─ y ─┘
```

`y` 并不一定拥有独立的数据。

如果你明确需要独立 copy：

```python
y = x[1:3].copy()
```

现在：

```python
y[0] = 999
```

不会改变：

```python
x
```

输出：

```text
array([ 10, 999,  30,  40])
```

这和 第 4 章 的：

```python
b = a
```

以及：

```python
b = a.copy()
```

在思想上是相通的。

不过 NumPy 的：

```text
view / copy
```

规则会更复杂。

这一章只保留一个非常实用的警觉：

> **修改 NumPy slice 前，要知道它可能和原 array 共用数据。**

---

## 16.7 Vectorization：为什么 NumPy 不再需要大量 Python `for`

这是 第 16 章 最核心的部分。

假设：

```python
values = [
    10, 20, 30, 40
]
```

我们想让所有值乘 2。

纯 Python 可以：

```python
result = []

for value in values:
    result.append(value * 2)

result
```

输出：

```text
[20, 40, 60, 80]
```

或者 第 7 章：

```python
result = [
    value * 2
    for value in values
]

result
```

输出：

```text
[20, 40, 60, 80]
```

这完全正确。

但是 NumPy：

```python
values = np.array([
    10, 20, 30, 40
])

result = values * 2

result
```

输出：

```text
array([20, 40, 60, 80])
```

我们没有显式写：

```python
for
```

但操作显然作用到了 array 的所有元素。

这就是：

```text
vectorized operation
```

---

#### element-wise arithmetic

```python
x = np.array([
    1,2,3
])
```

加：

```python
x + 10
```

输出：

```text
array([11, 12, 13])
```

减：

```python
x - 1
```

输出：

```text
array([0, 1, 2])
```

乘：

```python
x * 2
```

输出：

```text
array([2, 4, 6])
```

除：

```python
x / 2
```

输出：

```text
array([0.5, 1. , 1.5])
```

平方：

```python
x ** 2
```

输出：

```text
array([1, 4, 9])
```

这对 R 用户应该非常自然。

---

两个相同 shape 的 array 也可以：

```python
a = np.array([
    1, 2, 3
])

b = np.array([
    10, 20, 30
])

a + b
```

输出：

```text
array([11, 22, 33])
```

因为是：

```text
1 + 10
2 + 20
3 + 30
```

也就是：

```text
element-wise
```

---

乘法也一样：

```python
a * b
```

输出：

```text
array([10, 40, 90])
```

非常重要：

```python
*
```

在 NumPy array 中这里表示：

> **element-wise multiplication**

不是 matrix multiplication。

以后真正的 matrix multiplication 会看到：

```python
@
```

以及：

```python
np.matmul()
```

报错：

```text
TypeError: matmul() takes from 2 to 3 positional arguments but 0 were given  (第 1 行)
```

但那是后面的内容。

---

### NumPy function 同样可以作用于整个 array

例如：

```python
x = np.array([
    1, 4, 9, 16
])
```

平方根：

```python
np.sqrt(x)
```

输出：

```text
array([1., 2., 3., 4.])
```

log：

```python
np.log(x)
```

输出：

```text
array([0.        , 1.38629436, 2.19722458, 2.77258872])
```

指数：

```python
np.exp(x)
```

输出：

```text
array([2.71828183e+00, 5.45981500e+01, 8.10308393e+03, 8.88611052e+06])
```

这些通常可以理解成：

```text
对整个 ndarray
执行 element-wise numerical operation
```

以后会看到：

```text
ufunc
```

也就是：

```text
universal function
```

现在不用深入实现机制。

---

### Aggregation：把一批数字总结成一个结果

NumPy 也有：

```python
np.sum(x)
np.mean(x)
np.min(x)
np.max(x)
```

输出：

```text
np.int64(16)
```

例如：

```python
x = np.array([
    10, 20, 30, 40
])
```

总和：

```python
np.sum(x)
```

输出：

```text
np.int64(100)
```

平均：

```python
np.mean(x)
```

输出：

```text
np.float64(25.0)
```

最大：

```python
np.max(x)
```

输出：

```text
np.int64(40)
```

也可以使用 method：

```python
x.sum()
x.mean()
x.min()
x.max()
```

输出：

```text
np.int64(40)
```

两种形式你都会看到。

---

#### R 对照

你在 R 里非常习惯：

```r
x <- c(10, 20, 30)

mean(x)
sum(x)
max(x)
```

NumPy：

```python
x = np.array([
    10,
    20,
    30
])

np.mean(x)
np.sum(x)
np.max(x)
```

输出：

```text
np.int64(30)
```

所以进入 NumPy 后，你会重新获得一种很熟悉的感觉：

```text
“对整批数据做操作”
```

而不是前面的：

```text
Python list
↓
for / comprehension
↓
逐个处理 object
```

---

### 为什么 vectorization 很重要？

第一层原因是：

```text
代码更直接
```

例如：

```python
x = x * 2
```

比：

```python
result = []

for value in x:
    result.append(
        value * 2
    )
```

更直接表达：

> 所有数据乘 2。

第二层原因更加重要：

> **NumPy 的大量底层 numerical operations 使用编译好的高性能代码实现，而不是由 Python interpreter 一个一个执行元素。**

所以面对大型 numerical array：

```text
10 个值
100 个值
1,000,000 个值
```

vectorized NumPy operations 通常会比纯 Python loop 高效很多。

不过有一个原则很重要：

> **不要为了“vectorization”把代码写得难以理解。**

而且并不是所有生物信息学任务都适合 NumPy。

例如 第 10–12 章 的：

```python
for seq_id, seq in read_fasta(path):
```

这种：

```text
streaming heterogeneous records
```

就完全没有必要硬改成 NumPy。

NumPy 最擅长的是：

```text
大量
规则
同类型
numerical
array-like
data
```

这也是为什么：

```text
FASTA parser
→ Python generator

numerical matrix
→ NumPy ndarray
```

它们解决的是不同问题。

---

## 16.8 把 NumPy 放回 genomics：sequence encoding 与 read length

这一部分把 NumPy 和你的研究任务连接起来。

现在先不用 NumPy 取代 string sequence。

DNA：

```python
seq = "ATGCGT"
```

依然非常适合：

```text
str
```

因为：

```python
seq.startswith("ATG")
seq.count("G")
seq[2:5]
```

输出：

```text
'GCG'
```

这些 string operations 很自然。

所以：

> **学了 NumPy，并不意味着以后 sequence 都必须变成 ndarray。**

真正的问题是：

> 什么时候 sequence 需要转成 numerical representation？

这在机器学习中尤其重要。

---

### nucleotide encoding

假设：

```python
seq = "ACGT"
```

模型不能直接把：

```text
A
C
G
T
```

当作 numerical input。

一种最简单的 encoding：

```text
A → 0
C → 1
G → 2
T → 3
```

可以：

```python
seq = "ACGT"

encoding = {
    "A": 0,
    "C": 1,
    "G": 2,
    "T": 3,
}

encoded = [
    encoding[base]
    for base in seq
]

print(encoded)

encoded = np.array(encoded)
print(encoded)
```

输出：

```text
[0, 1, 2, 3]
[0 1 2 3]
```

也可以：

```python
encoded = np.array([
    encoding[base]
    for base in seq
])
print(encoded)
```

输出：

```text
[0 1 2 3]
```

此时：

```python
encoded.shape
```

输出：

```text
(4,)
```

是：

```python
(4,)
```

`dtype` 通常是 integer。

这里形成：

```text
DNA string
↓
Python comprehension
↓
numerical values
↓
NumPy ndarray
```

以后 第 24 章：

```text
NumPy
↓
PyTorch Tensor
```

会自然接上。

---

#### 但这种 encoding 有一个问题

数字：

```text
A = 0
C = 1
G = 2
T = 3
```

在数学上似乎暗示：

```text
T > G > C > A
```

甚至：

```text
T - A = 3
```

但 nucleotide 本身并不存在这种 ordinal relationship。

所以 deep learning 中更常见的是：

```text
one-hot encoding
```

例如：

```text
A → [1, 0, 0, 0]
C → [0, 1, 0, 0]
G → [0, 0, 1, 0]
T → [0, 0, 0, 1]
```

这样一条：

```text
ACGT
```

会变成一个：

```text
4 × 4 matrix
```

不过这个我们放到 第 17 章 / 第 24 章 再系统展开。

这一章只需要知道：

> **NumPy 是 sequence 从 symbolic data 转向 numerical data 后的重要容器。**

---

## 16.9 用 ndarray 处理 read lengths

假设 第 10–12 章 的 generator：

```python
read_fasta(path)
```

不断产生：

```python
(seq_id, seq)
```

我们可以：

```python
lengths = []

for seq_id, seq in read_fasta(
    "assembly.fa"
):
    lengths.append(
        len(seq)
    )
```

然后：

```python
lengths = np.array(lengths)
```

现在：

```python
lengths
```

输出：

```text
array([], dtype=float64)
```

可能是：

```python
array([
    1050,
    870,
    2200,
    1560,
    430
])
```

于是：

```python
lengths.mean()
```

输出：

```text
np.float64(nan)
```

得到平均 contig length。

```python
lengths.min()
```

报错：

```text
ValueError: zero-size array to reduction operation minimum which has no identity  (第 47 行)
```

最短 contig。

```python
lengths.max()
```

报错：

```text
ValueError: zero-size array to reduction operation maximum which has no identity  (第 43 行)
```

最长 contig。

```python
lengths.sum()
```

输出：

```text
np.float64(0.0)
```

总 assembled bases。

这就是一个很典型的 workflow：

```text
FASTA
↓
generator parser
↓
每条 record 的 length
↓
Python list
↓
NumPy ndarray
↓
numerical analysis
```

注意我们没有写成：

```text
把整个 FASTA
↓
硬塞进 NumPy
```

因为：

```text
sequence record parsing
```

和：

```text
numerical summary
```

是两个不同阶段。

这和前面一直强调的：

```text
parser
+
analysis
分离
```

完全一致。

---

## 16.10 本章最重要的心智模型

这一章真正需要留下来的不是几十个 NumPy function。

第一条：

```text
Python list
≠
NumPy ndarray
```

list：

```text
通用 object container
```

ndarray：

```text
规则的
N-dimensional
同 dtype
numerical array
```

---

第二条：

```python
x.shape
```

输出：

```text
(3,)
```

回答：

> 数据在每个 dimension 上有多大？

```python
x.ndim
```

输出：

```text
1
```

回答：

> 有几个 dimension？

```python
x.size
```

输出：

```text
3
```

回答：

> 总共有多少个元素？

```python
x.dtype
```

输出：

```text
dtype('int64')
```

回答：

> 这些数据以什么 numerical type 存储？

---

第三条：

```python
x * 2
```

输出：

```text
array([ 40,  80, 120])
```

对于 list：

```text
重复容器
```

对于 ndarray：

```text
element-wise multiplication
```

所以永远要知道：

```text
object type
```

---

第四条：

NumPy 的核心思维之一是：

```text
整批 numerical data
↓
vectorized operation
```

而不是默认：

```text
for 每个元素
```

---

第五条：

NumPy slicing：

```python
y = x[1:3]
```

经常产生：

```text
view
```

而不是独立 copy。

需要真正复制时：

```python
y = x[1:3].copy()
```

---

最后：

```text
string / FASTA record
```

不应该因为学习 NumPy 就全部改成 array。

更合理的是：

```text
文本和 records
↓
Python string / generator

数值化后的规则数据
↓
NumPy ndarray
```

这就是这一章真正完成的转变。

---

## 练习

### 练习 1｜List 还是 ndarray？

给定：

```python
a = [1, 2, 3]

b = np.array([
    1,
    2,
    3
])
```

预测：

```python
a * 2
b * 2
a + a
b + b
```

输出：

```text
array([2, 4, 6])
```

分别是什么。

1. [1,2,3,1,2,3]
2. [2,4,6]
3. [1,2,3,1,2,3]
4. [2,4,6]

---

### 练习 2｜判断 `shape`、`ndim` 和 `size`

给定：

```python
x = np.array([
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 10, 11, 12]
])
```

回答：

```python
x.shape
x.ndim
x.size
```

输出：

```text
12
```

分别是什么。

### 答案

有：

```text
3 rows
4 columns
```

所以：

```python
x.shape
```

输出：

```text
(3, 4)
```

是：

```python
(3, 4)
```

共有两个 dimension：

```python
x.ndim
```

输出：

```text
2
```

是：

```text
2
```

总元素：

```text
3 × 4 = 12
```

所以：

```python
x.size
```

输出：

```text
12
```

是：

```text
12
```

---

### 练习 3｜dtype 会发生什么？

预测下面两个 array 的 dtype 类型方向。

```python
x = np.array([
    1,
    2,
    3
])
```

以及：

```python
y = np.array([
    1,
    2.5,
    3
])
```

### 答案

`x` 全部是 integer，所以通常：

```python
x.dtype
```

输出：

```text
dtype('int64')
```

会是某种 integer dtype，例如：

```text
int64
```

具体 width 可能依环境而不同。

而：

```python
y
```

输出：

```text
array([1. , 2.5, 3. ])
```

同时包含：

```text
integer
+
float
```

NumPy 会统一成能够表示所有值的 float 类型。

所以通常：

```python
y.dtype
```

输出：

```text
dtype('float64')
```

类似：

```text
float64
```

并且：

```python
y
```

输出：

```text
array([1. , 2.5, 3. ])
```

显示类似：

```python
array([
    1. ,
    2.5,
    3.
])
```

核心不是死记：

```text
64
```

而是理解：

```text
一个 ndarray 通常拥有统一 dtype
```

---

### 练习 4｜二维 indexing

给定：

```python
x = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])
```

预测：

```python
x[1, 2]
x[0, :]
x[:, 1]
```

输出：

```text
array([20, 50, 80])
```

1. 60
2. [10, 20, 30]
3. [20, 50, 80]

---

### 练习 5｜预测 slice 修改

给定：

```python
x = np.array([
    10,
    20,
    30,
    40
])

y = x[1:3]

y[0] = 999
```

最后：

```python
x
```

输出：

```text
array([ 10, 999,  30,  40])
```

是什么？

为什么？

---

#### 答案

x是[10, 999, 30, 40]。因为ndarray是mutable。

如果不希望影响原 array：

```python
y = x[1:3].copy()
```

这样：

```python
y[0] = 999
```

不会改变 `x`。

---

### 练习 6｜Vectorization

给定：

```python
depth = np.array([
    10,
    20,
    30,
    40
])
```

要求：

1. 所有 coverage 乘 2
2. 所有 coverage 加 5
3. 求平均 coverage
4. 求最大 coverage

不要写 `for`。

#### 答案

```python
depth = np.array([
    10, 20, 30, 40
])

print(depth * 2)
print(depth + 5)
print(np.mean(depth))
print(np.max(depth))
```

输出：

```text
[20 40 60 80]
[15 25 35 45]
25.0
40
```

---

### 练习 7｜DNA encoding

给定：

```python
seq = "AGTCCA"
```

以及：

```python
encoding = {
    "A": 0,
    "C": 1,
    "G": 2,
    "T": 3
}
```

要求得到：

```python
array([
    0,
    2,
    3,
    1,
    1,
    0
])
```

#### 答案

```python
import numpy as np

seq = "AGTCCA"

encoding = {
    "A": 0,
    "C": 1,
    "G": 2,
    "T": 3
}

encoded = np.array([
    encoding[base]
    for base in seq
])

encoded
```

输出：

```text
array([0, 2, 3, 1, 1, 0])
```

---

### 练习 8｜FASTA length summary 综合题

假设 第 10–12 章 的：

```python
read_fasta(path)
```

已经存在。

要求写：

```python
def fasta_length_summary(path):
    ...
```

返回：

```python
{
    "n_sequences": ...,
    "total_length": ...,
    "mean_length": ...,
    "min_length": ...,
    "max_length": ...
}
```

要求使用 NumPy 计算 numerical summaries。

#### 答案

```python
import numpy as np

def fasta_length_sumary(path):

    lengths = []

    for seq_id, seq in read_fasta(path):
        lengths.append(len(seq))

    if len(lengths) == 0:
        raise ValueError("FASTA contains no sequeces")

    lengths = np.array(lengths)

    return {
        "n_sequences": lengths.size,
        "total_length": lengths.sum(),
        "mean_length": lengths.mean(),
        "min_length": lengths.min(),
        "max_length": lengths.max()
    }
```

这里的数据流非常重要：

```text
FASTA
↓
read_fasta()
↓
(seq_id, seq)
↓
len(seq)
↓
Python list
↓
np.array()
↓
numerical summary
```

比如：

```python
lengths = np.array([
    100,
    200,
    300
])
```

那么：

```text
n_sequences = 3
total_length = 600
mean_length = 200
min_length = 100
max_length = 300
```

---

---

# 第 17 章　NumPy 高维数据：axis、broadcasting 与 boolean indexing

## 17.1 `axis`：NumPy 到底沿哪个维度计算？

这是这一章最重要的概念。

先从：

```python
import numpy as np

x = np.array([
    [10, 20, 30],
    [40, 50, 60]
])

x
```

输出：

```text
array([[10, 20, 30],
       [40, 50, 60]])
```

开始。

它可以想象成：

```text
          column
        0    1    2

row 0   10   20   30
row 1   40   50   60
```

所以：

```python
x.shape
```

输出：

```text
(2, 3)
```

是：

```python
(2, 3)
```

对应：

```text
axis 0 → size 2
axis 1 → size 3
```

也就是说：

```text
shape = (2, 3)
         ↑  ↑
       axis0 axis1
```

这是理解 axis 最稳的方法：

> **axis 就是 shape 中各个位置对应的维度编号。**

因此：

```python
x.shape[0]
```

输出：

```text
2
```

得到：

```text
2
```

而：

```python
x.shape[1]
```

输出：

```text
3
```

得到：

```text
3
```

---

### `axis=0` 到底是什么意思？

执行：

```python
x.sum(axis=0)
```

输出：

```text
array([50, 70, 90])
```

结果：

```python
array([
    50,
    70,
    90
])
```

为什么？

因为计算的是：

```text
10 + 40 = 50
20 + 50 = 70
30 + 60 = 90
```

也就是：

```text
每一列分别求和
```

这时最容易出现一种记忆方式：

```text
axis=0
=
按列计算
```

这个说法在二维 matrix 中有一定帮助，但我不建议死记。

因为到了 3D、4D，它就会开始失效。

更准确的理解是：

> **`axis=0` 表示把 axis 0 这个维度压掉。**

原始：

```text
shape = (2, 3)
```

执行：

```python
x.sum(axis=0)
```

输出：

```text
array([50, 70, 90])
```

axis 0 被消掉：

```text
(2, 3)
 ↓
(3,)
```

所以结果留下三个值。

可以画成：

```text
10   20   30
↓    ↓    ↓
40   50   60
────────────
50   70   90
```

这里沿着：

```text
axis 0
```

这个方向把数据聚合了。

---

## 17.2 `axis=1` 呢？

执行：

```python
x.sum(axis=1)
```

输出：

```text
array([ 60, 150])
```

结果：

```python
array([
    60,
    150
])
```

因为：

```text
10 + 20 + 30 = 60
40 + 50 + 60 = 150
```

也就是每一行分别求和。

从 shape 看：

```text
原来：

(2, 3)

axis=1
     ↑
     消掉

得到：

(2,)
```

所以保留下两个结果。

---

因此对于二维 array：

```python
x = np.array([
    [10, 20, 30],
    [40, 50, 60]
])
```

可以整理成：

```text
x.sum()
↓
所有元素一起 sum
↓
scalar
```

```text
x.sum(axis=0)
↓
消掉 axis 0
↓
shape (3,)
```

```text
x.sum(axis=1)
↓
消掉 axis 1
↓
shape (2,)
```

这才是以后最值得保留的模型。

---

#### `mean()` 完全一样

```python
x.mean()
```

输出：

```text
np.float64(35.0)
```

得到：

```text
35.0
```

因为所有：

```text
10 20 30 40 50 60
```

一起平均。

---

```python
x.mean(axis=0)
```

输出：

```text
array([25., 35., 45.])
```

得到：

```python
array([
    25.,
    35.,
    45.
])
```

计算的是：

```text
(10 + 40) / 2 = 25
(20 + 50) / 2 = 35
(30 + 60) / 2 = 45
```

---

```python
x.mean(axis=1)
```

输出：

```text
array([20., 50.])
```

得到：

```python
array([
    20.,
    50.
])
```

也就是：

```text
row 0 mean = 20
row 1 mean = 50
```

---

### R 用户怎样理解？

假设 R matrix：

```r
x <- matrix(
    c(10, 20, 30, 40, 50, 60),
    nrow = 2,
    byrow = TRUE
)
```

你可能熟悉：

```r
colMeans(x)
rowMeans(x)
```

NumPy：

```python
x.mean(axis=0)
```

输出：

```text
array([25., 35., 45.])
```

对应二维情况下的：

```text
column means
```

而：

```python
x.mean(axis=1)
```

输出：

```text
array([20., 50.])
```

对应：

```text
row means
```

可以暂时类比：

```text
R colMeans(x)
≈
NumPy x.mean(axis=0)
```

```text
R rowMeans(x)
≈
NumPy x.mean(axis=1)
```

但是仍然建议最终摆脱：

```text
axis 0 = column
axis 1 = row
```

这种死记。

更通用的是：

> **看 shape，然后问：我要消掉哪个 dimension？**

---

## 17.3 用 genomics 数据理解 axis

假设有三条 sequence，每条 sequence 统计：

```text
A C G T
```

的数量。

```python
counts = np.array([
    [10, 20, 30, 40],
    [15, 25, 20, 40],
    [12, 18, 35, 35]
])
```

可以理解为：

```text
          A   C   G   T

seq1     10  20  30  40
seq2     15  25  20  40
seq3     12  18  35  35
```

shape：

```python
counts.shape
```

输出：

```text
(3, 4)
```

是：

```python
(3, 4)
```

也就是：

```text
3 sequences
×
4 nucleotide categories
```

如果问：

> 三条 sequence 中，每种 nucleotide 平均有多少？

我们想保留：

```text
A C G T
```

四个结果。

也就是最后 shape 应该：

```text
(4,)
```

所以必须消掉：

```text
sequence dimension
=
axis 0
```

因此：

```python
counts.mean(axis=0)
```

输出：

```text
array([12.33333333, 21.        , 28.33333333, 38.33333333])
```

---

如果问：

> 每条 sequence 的总 nucleotide count 是多少？

我们想最后保留：

```text
3 sequences
```

所以结果 shape：

```text
(3,)
```

需要消掉 nucleotide dimension：

```text
axis 1
```

因此：

```python
counts.sum(axis=1)
```

输出：

```text
array([100, 100, 100])
```

这就是 axis 真正的用法：

> **先决定结果想留下哪些 dimensions，再决定消掉哪个 axis。**

---

## 17.4 `reshape()`、transpose 与维度变化

NumPy 中经常需要改变：

```text
数据的排列方式
```

而不是改变：

```text
数据本身的值
```

最常见的是：

```python
reshape()
```

假设：

```python
x = np.array([
    1,2,3,4,5,6
])
```

现在：

```python
x.shape
```

输出：

```text
(6,)
```

是：

```python
(6,)
```

我们可以：

```python
y = x.reshape(2,3)
y
```

输出：

```text
array([[1, 2, 3],
       [4, 5, 6]])
```

得到：

```python
array([
    [1, 2, 3],
    [4, 5, 6]
])
```

此时：

```python
y.shape
```

输出：

```text
(2, 3)
```

是：

```python
(2, 3)
```

注意：

```text
元素还是那 6 个
```

只是从：

```text
一维
```

重新解释为：

```text
2 × 3
```

所以必须满足：

```text
old size
=
new size
```

这里：

```text
6
=
2 × 3
```

因此合法。

---

但：

```python
x.reshape(4, 2)
```

报错：

```text
ValueError: cannot reshape array of size 6 into shape (4,2)  (第 1 行)
```

不行。

因为：

```text
4 × 2 = 8
```

而原来只有：

```text
6
```

个元素。

---

### `-1`：让 NumPy 自动推断一个 dimension

非常常见：

```python
x.reshape(2, -1)
```

输出：

```text
array([[1, 2, 3],
       [4, 5, 6]])
```

NumPy 知道：

```text
总 size = 6
第一维 = 2
```

所以自动计算：

```text
第二维 = 3
```

得到：

```text
shape = (2, 3)
```

同样：

```python
x.reshape(3, -1)
```

输出：

```text
array([[1, 2],
       [3, 4],
       [5, 6]])
```

得到：

```text
shape = (3, 2)
```

但是只能有一个：

```text
-1
```

因为 NumPy 必须能够唯一推断。

---

## 17.5 一维 `(n,)` 和二维 `(n, 1)` 不一样

这是以后 broadcasting 和 PyTorch 非常容易踩坑的地方。

```python
x = np.array([
    10,
    20,
    30
])
```

shape：

```python
x.shape
```

输出：

```text
(3,)
```

是：

```python
(3,)
```

这是：

```text
1D array
```

---

如果：

```python
y = x.reshape(3, 1)
```

得到：

```python
array([
    [10],
    [20],
    [30]
])
```

shape：

```python
(3, 1)
```

这是：

```text
2D column-like array
```

虽然看起来数据一样：

```text
10
20
30
```

但：

```text
(3,)
```

和：

```text
(3, 1)
```

绝对不是同一个 shape。

同样：

```python
x.reshape(1, 3)
```

输出：

```text
array([[10, 20, 30]])
```

得到：

```python
array([
    [10, 20, 30]
])
```

shape：

```text
(1, 3)
```

所以：

```text
(3,)
(3, 1)
(1, 3)
```

是三个不同的 shape。

以后 neural network 中：

```text
batch
channel
sequence
```

少一个 dimension 都可能让整个 operation 行为变化。

---

## 17.6 transpose：交换 axis

二维 matrix：

```python
x = np.array([
    [1, 2, 3],
    [4, 5, 6]
])
```

```python
x.shape
```

输出：

```text
(2, 3)
```

```python
x.T
```

输出：

```text
array([[1, 4],
       [2, 5],
       [3, 6]])
```

```python
x.T.shape
```

输出：

```text
(3, 2)
```

也就是：

```text
rows ↔ columns
```

交换。

可以写：

```text
(2, 3)
 ↓ T
(3, 2)
```

---

不过一个值得注意的小坑：

```python
x = np.array([
    1,
    2,
    3
])
```

shape：

```text
(3,)
```

执行：

```python
x.T
```

输出：

```text
array([1, 2, 3])
```

仍然是：

```text
(3,)
```

因为：

> 一维 array 只有一个 axis，没有第二个 axis 可以交换。

这也是为什么：

```text
1D vector
```

和：

```text
2D row / column matrix
```

不能混为一谈。

如果确实需要二维：

```python
x.reshape(1, 3)
```

输出：

```text
array([[1, 2, 3]])
```

或者：

```python
x.reshape(3, 1)
```

输出：

```text
array([[1],
       [2],
       [3]])
```

---

## 17.7 Broadcasting：不同 shape 为什么还能一起计算？

这是 NumPy 最强大、同时也最容易产生“代码运行了但结果不是你想的”的机制之一。

先从最简单的开始。

```python
x = np.array([
    1,
    2,
    3
])
```

执行：

```python
x + 10
```

输出：

```text
array([11, 12, 13])
```

得到：

```python
array([
    11,
    12,
    13
])
```

这里：

```text
x shape = (3,)
```

而：

```text
10
```

只是 scalar。

可以想象 NumPy 在逻辑上做了：

```text
[1, 2, 3]
+
[10, 10, 10]
```

但并不意味着 NumPy 一定真的先创建：

```python
[10, 10, 10]
```

这个 array。

这种：

```text
小 shape
自动适配
大 shape
```

的机制就是：

```text
broadcasting
```

---

### 二维 array + 一维 array

```python
x = np.array([
    [10, 20, 30],
    [40, 50, 60]
])

x.shape
```

输出：

```text
(2, 3)
```


现在：

```python
offset = np.array([
    1,2,3
])

offset.shape
```

输出：

```text
(3,)
```

执行：

```python
x + offset
```

输出：

```text
array([[11, 22, 33],
       [41, 52, 63]])
```

得到：

```python
array([
    [11, 22, 33],
    [41, 52, 63]
])
```

可以想象：

```text
      [1, 2, 3]
          ↓
[10, 20, 30]
[40, 50, 60]
```

一维 array 被应用到每一行。

---

为什么：

```text
(2, 3)
+
(3,)
```

可以？

NumPy broadcasting 比较 shape 时，是从：

> **最后一个 dimension 开始向左比较。**

写成：

```text
(2, 3)
   (3)
```

最后一个 dimension：

```text
3
和
3
```

一致。

所以可以 broadcast。

---

### broadcasting 的核心规则

两个 dimensions 如果：

```text
相等
```

可以。

或者其中一个是：

```text
1
```

也可以。

例如：

```text
3 vs 3
→ 可以
```

```text
1 vs 3
→ 可以
```

```text
2 vs 3
→ 不可以
```

如果某个 array 缺少前面的 dimension，可以把它暂时理解成：

```text
前面补 1
```

所以：

```text
(3,)
```

可以理解为：

```text
(1, 3)
```

再和：

```text
(2, 3)
```

比较：

```text
(2, 3)
(1, 3)
```

从右往左：

```text
3 vs 3 → OK
2 vs 1 → OK
```

所以最终 broadcast 为：

```text
(2, 3)
```

---

## 17.8 一个非常重要的例子：row normalization

假设：

```python
x = np.array([
    [10, 20, 30],
    [40, 50, 60]
])
```

我们希望：

> 每一行都除以自己的总和。

首先：

```python
row_sums = x.sum(axis=1)
row_sums
```

输出：

```text
array([ 60, 150])
```

```python
row_sums.shape
```

输出：

```text
(2,)
```

直觉上可能想：

```python
x / row_sums
```

报错：

```text
ValueError: operands could not be broadcast together with shapes (2,3) (2,)   (第 1 行)
```

但 shapes：

```text
x
(2, 3)

row_sums
(2,)
```

从右侧比较：

```text
3 vs 2
```

不兼容。

所以这样不能表达“每行除以自己的总和”。

我们真正需要的 denominator shape 是：

```text
(2, 1)
```

即：

```python
row_sums = x.sum(
    axis=1,
    keepdims=True
)
```

得到类似：

```python
array([
    [60],
    [150]
])
```

shape：

```text
(2, 1)
```

现在：

```text
x
(2, 3)

row_sums
(2, 1)
```

比较：

```text
3 vs 1 → OK
2 vs 2 → OK
```

所以：

```python
x / row_sums
```

输出：

```text
array([[0.16666667, 0.33333333, 0.5       ],
       [0.26666667, 0.33333333, 0.4       ]])
```

得到：

```python
array([
    [0.166..., 0.333..., 0.5],
    [0.266..., 0.333..., 0.4]
])
```

每一行的和接近：

```text
1
```

---

这里第一次出现：

```python
keepdims=True
```

它非常有用。

默认：

```python
x.sum(axis=1)
```

输出：

```text
array([ 60, 150])
```

把 axis 1 消掉：

```text
(2, 3)
↓
(2,)
```

而：

```python
x.sum(
    axis=1,
    keepdims=True
)
```

输出：

```text
array([[ 60],
       [150]])
```

不会彻底删除这个 axis，而是保留一个 size 1 的 dimension：

```text
(2, 3)
↓
(2, 1)
```

这样往往更方便后续 broadcasting。

所以：

```text
axis
+
keepdims
+
broadcasting
```

实际上是一组高度相关的概念。

---

### genomics example：每个位点减去样本平均 coverage

假设：

```python
coverage = np.array([
    [10, 12, 14, 16],
    [20, 22, 24, 26],
    [30, 32, 34, 36]
])
```

我们定义：

```text
row = sample
column = genomic position
```

shape：

```text
(3, 4)
```

现在想计算：

> 每个位点减去所有 samples 在这个位点的平均 coverage。

先求：

```python
position_mean = coverage.mean(
    axis=0
)
```

结果 shape：

```text
(4,)
```

例如：

```python
array([
    20.,
    22.,
    24.,
    26.
])
```

然后：

```python
centered = coverage - position_mean
```

由于：

```text
coverage
(3, 4)

position_mean
   (4,)
```

可以 broadcast。

结果：

```python
array([
    [-10., -10., -10., -10.],
    [  0.,   0.,   0.,   0.],
    [ 10.,  10.,  10.,  10.]
])
```

这种：

```text
matrix
-
column-wise summary
```

模式在 scientific computing 中非常常见。

---

## 17.9 Boolean indexing：用条件直接筛选 array

第 6 章 我们学：

```python
if
```

第 7 章 学：

```python
[
    x
    for x in data
    if condition
]
```

进入 NumPy 后，我们可以直接让 condition 作用于整个 array。

例如：

```python
x = np.array([
    10,
    20,
    30,
    40,
    50
])

x
```

输出：

```text
array([10, 20, 30, 40, 50])
```

执行：

```python
x > 25
```

输出：

```text
array([False, False,  True,  True,  True])
```

得到的不是单个：

```text
True
或
False
```

而是：

```python
array([
    False,
    False,
    True,
    True,
    True
])
```

因为比较是：

```text
element-wise
```

即：

```text
10 > 25 → False
20 > 25 → False
30 > 25 → True
40 > 25 → True
50 > 25 → True
```

这个 boolean array：

```python
x > 25
```

输出：

```text
array([False, False,  True,  True,  True])
```

本身就叫：

```text
boolean mask
```

---

然后可以：

```python
x[x>25]
```

输出：

```text
array([30, 40, 50])
```

得到：

```python
array([
    30,
    40,
    50
])
```

逻辑是：

```text
x
[10, 20, 30, 40, 50]

mask
[F,  F,  T,  T,  T]

↓ 保留 True

[30, 40, 50]
```

这就是：

```text
boolean indexing
```

---

## 17.10 多个条件

假设：

```python
depth = np.array([
    5,
    10,
    20,
    50,
    100
])
```

想保留：

```text
10 ≤ depth ≤ 50
```

NumPy 常写：

```python
depth[
    (depth <= 50)
    &
    (depth >= 10)
]
```

输出：

```text
array([10, 20, 50])
```


得到：

```python
array([
    10,
    20,
    50
])
```

这里非常重要：

不是：

```python
and
```

而是：

```python
&
```

因为：

```python
depth >= 10
```

输出：

```text
array([False,  True,  True,  True,  True])
```

产生的是整个 boolean array。

我们是在做：

```text
element-wise logical AND
```

类似地：

```python
|
```

表示 element-wise OR。

---

因此：

```python
(depth >= 10) & (depth <= 50)
```

输出：

```text
array([False,  True,  True,  True, False])
```

要写括号。

不要写：

```python
depth >= 10 & depth <= 50
```

报错：

```text
ValueError: The truth value of an array with more than one element is ambiguous. Use a.any() or a.all()  (第 1 行)
```

因为 operator precedence 会导致含义与你预想不同。

形成习惯：

```python
(condition1) & (condition2)
```

非常重要。

---

### 修改满足条件的元素

Boolean indexing 不只能读取。

例如：

```python
x = np.array([
    10,
    20,
    30,
    40
])
```

我们可以：

```python
x[x < 25] = 0
```

结果：

```python
array([
    0,
    0,
    30,
    40
])
```

也就是说：

```text
找到满足 condition 的位置
↓
直接赋值
```

这非常强大。

---

## 17.11 二维 boolean filtering

假设 coverage matrix：

```python
coverage = np.array([
    [5, 10, 15],
    [20, 25, 30],
    [35, 40, 45]
])
```

执行：

```python
coverage >= 25
```

输出：

```text
array([[False, False, False],
       [False,  True,  True],
       [ True,  True,  True]])
```

得到：

```python
array([
    [False, False, False],
    [False, True,  True ],
    [True,  True,  True ]
])
```

然后：

```python
coverage[coverage >= 25]
```

输出：

```text
array([25, 30, 35, 40, 45])
```

得到：

```python
array([
    25,
    30,
    35,
    40,
    45
])
```

注意：

> 结果这里变成了一维 array。

因为我们是在：

```text
从整个 matrix 中
挑出所有满足条件的 individual elements
```

而不是保留原 matrix structure。

---

如果你想筛：

```text
rows
```

则思路不同。

例如：

```python
x = np.array([
    [10, 20],
    [30, 40],
    [50, 60]
])
```

每行平均：

```python
row_mean = x.mean(axis=1)
```

得到：

```python
array([
    15.,
    35.,
    55.
])
```

想保留：

```text
row mean > 30
```

首先 mask：

```python
row_mean > 30
```

输出：

```text
array([False,  True,  True])
```

得到：

```python
array([
    False,
    True,
    True
])
```

然后：

```python
x[row_mean > 30]
```

输出：

```text
array([[30, 40],
       [50, 60]])
```

得到：

```python
array([
    [30, 40],
    [50, 60]
])
```

这里实际上：

```text
mask length = number of rows
```

所以是在筛 rows。

这是一种很常见的模式：

```text
先按 axis 计算 summary
↓
得到一维 mask
↓
用 mask 筛另一维
```

---

### `np.where()`

以后还会经常看到：

```python
np.where()
```

报错：

```text
TypeError: where() missing 1 required positional argument: 'condition'  (第 1 行)
```

例如：

```python
depth = np.array([
    5,
    20,
    50
])
```

如果希望：

```text
depth >= 10 → "pass"
否则 → "low"
```

可以：

```python
labels = np.where(
    depth >= 10,
    "pass",
    "low"
)
```

得到：

```python
array([
    "low",
    "pass",
    "pass"
])
```

这和 第 7 章：

```python
[
    "pass" if x >= 10 else "low"
    for x in depth
]
```

输出：

```text
['low', 'pass', 'pass']
```

逻辑上很像。

区别是：

```text
comprehension
→ Python iteration

np.where()
→ NumPy array operation
```

---

## 17.12 Genomics 实战：One-hot Encoding 与 coverage matrix

现在把前面几个概念组合起来。

### DNA one-hot encoding

上一课我们做过最简单的：

```text
A → 0
C → 1
G → 2
T → 3
```

但已经提到，这种 encoding 会人为引入：

```text
0 < 1 < 2 < 3
```

这种 nucleotide 实际并不存在的顺序。

所以 deep learning 中更常见：

```text
one-hot encoding
```

定义：

```text
A → [1, 0, 0, 0]
C → [0, 1, 0, 0]
G → [0, 0, 1, 0]
T → [0, 0, 0, 1]
```

比如：

```python
seq = "ACGT"
encoding = {
    "A": [1,0,0,0],
    "C": [0,1,0,0],
    "G": [0,0,0,0],
    "T": [0,0,0,1]
}
```

然后：

```python
one_hot = np.array([
    encoding[base]
    for base in seq
])
```

得到：

```python
array([
    [1, 0, 0, 0],
    [0, 1, 0, 0],
    [0, 0, 1, 0],
    [0, 0, 0, 1]
])
```

shape：

```python
one_hot.shape
```

输出：

```text
(4, 4)
```

可以解释为：

```text
sequence length
×
nucleotide channels
```

也就是：

```text
positions × channels
```

如果 sequence：

```text
ACGTA
```

那么 shape：

```text
(5, 4)
```

如果 sequence length 是：

```text
1000
```

则：

```text
(1000, 4)
```

这就是后面深度学习非常典型的数据结构。

---

### axis 在 one-hot matrix 中是什么？

假设：

```python
one_hot = np.array([
    [1, 0, 0, 0],
    [0, 1, 0, 0],
    [1, 0, 0, 0],
    [0, 0, 1, 0],
    [1, 0, 0, 0]
])
```

对应：

```text
A
C
A
G
A
```

shape：

```text
(5, 4)
```

其中：

```text
axis 0
=
positions

axis 1
=
nucleotide channels
```

如果：

```python
one_hot.sum(axis=0)
```

输出：

```text
array([3, 1, 1, 0])
```

我们消掉：

```text
positions
```

保留：

```text
4 nucleotide channels
```

结果：

```python
array([
    3,
    1,
    1,
    0
])
```

正好就是：

```text
A = 3
C = 1
G = 1
T = 0
```

这个例子非常漂亮地说明：

```text
axis
```

不是抽象数学术语。

它实际上是在问：

> **我希望沿哪个 biological dimension 聚合？**

---

## 17.13 coverage matrix

假设：

```python
coverage = np.array([
    [10, 12, 15, 20, 18],
    [11, 13, 14, 19, 17],
    [30, 28, 32, 35, 31]
])
```

定义：

```text
rows
=
samples

columns
=
genomic positions
```

shape：

```text
(3, 5)
```

也就是：

```text
3 samples
×
5 positions
```

---

每个 position 的平均 coverage：

```python
coverage.mean(axis=0)
```

输出：

```text
array([17.        , 17.66666667, 20.33333333, 24.66666667, 22.        ])
```

结果 shape：

```text
(5,)
```

因为：

```text
sample axis
被聚合
```

---

每个 sample 的平均 coverage：

```python
coverage.mean(axis=1)
```

输出：

```text
array([15. , 14.8, 31.2])
```

结果 shape：

```text
(3,)
```

因为：

```text
position axis
被聚合
```

---

找到 coverage < 15 的所有 observation：

```python
coverage[coverage < 15]
```

输出：

```text
array([10, 12, 11, 13, 14])
```

---

把 coverage < 15 设为 0：

```python
filtered = coverage.copy()

filtered[filtered < 15] = 0
```

注意这里：

```python
copy()
```

非常重要。

如果直接：

```python
filtered = coverage
```

然后修改：

```python
filtered[filtered < 15] = 0
```

原来的：

```python
coverage
```

输出：

```text
array([[ 0,  0, 15, 20, 18],
       [ 0,  0,  0, 19, 17],
       [30, 28, 32, 35, 31]])
```

也会改变。

这又把 第 4 章：

```text
reference / copy
```

和 第 16 章：

```text
mutable ndarray
```

连接回来了。

---

## 17.14 本章最重要的心智模型

这一章如果只留下几件事，应该是下面这些。

第一：

```text
shape
=
每个 axis 的 size
```

例如：

```text
shape = (3, 5)
```

意味着：

```text
axis 0 size = 3
axis 1 size = 5
```

---

第二：

```python
x.mean(axis=0)
```

输出：

```text
array([30., 40.])
```

真正的意思不是死记：

```text
按列
```

而是：

> **聚合并消掉 axis 0。**

```python
x.mean(axis=1)
```

输出：

```text
array([15., 35., 55.])
```

则是：

> **聚合并消掉 axis 1。**

最稳的判断方式：

```text
先看原 shape
↓
决定最终想保留什么
↓
看哪个 axis 应该消失
```

---

第三：

```python
reshape()
```

改变：

```text
shape
```

而不改变：

```text
元素总数
```

所以：

```text
size 必须保持一致
```

---

第四：

```text
(3,)
(3, 1)
(1, 3)
```

不是一回事。

这件事以后 PyTorch 中极其重要。

---

第五：

broadcasting 比较 shape 时：

```text
从右向左
```

两个 dimension：

```text
相同
```

或者：

```text
其中一个为 1
```

就可以兼容。

---

第六：

```python
x[x > threshold]
```

就是 NumPy 最典型的：

```text
boolean indexing
```

条件产生：

```text
boolean mask
```

mask 再决定保留哪些数据。

---

最后，从这一章开始，看到一个 array 时最好养成一个习惯：

不要只看：

```python
x
```

输出：

```text
array([[10, 20],
       [30, 40],
       [50, 60]])
```

而要先问：

```text
这个 array 的 shape 是什么？

每个 axis 在现实问题中代表什么？
```

比如：

```text
(100, 4)
```

本身并没有生物学含义。

只有定义：

```text
100 positions
×
4 nucleotide channels
```

之后，它才成为有意义的数据结构。

以后 deep learning 中：

```text
(batch, sequence, channels)
```

也是同样的逻辑。

---

## 练习

继续建议先自己完成，再看答案。

### 练习 1｜彻底理解 `axis`

给定：

```python
x = np.array([
    [1, 2, 3],
    [4, 5, 6]
])
```

预测：

```python
x.sum()
x.sum(axis=0)
x.sum(axis=1)

x.mean(axis=0)
x.mean(axis=1)
```

输出：

```text
array([2., 5.])
```

以及每个结果的 shape。

#### 答案

```python
21
[5,7,9]
[6,15]
[2.5,3.5,4.5]
[2.,5.]
```

输出：

```text
[2.0, 5.0]
```

### 练习 2｜从 biological question 推断 axis

给定：

```python
counts = np.array([
    [10, 20, 30, 40],
    [20, 30, 40, 50],
    [30, 40, 50, 60]
])
```

定义：

```text
rows = samples
columns = A, C, G, T
```

回答：

1. 每个 nucleotide 在所有 samples 中的平均 count 应该用哪个 axis？
2. 每个 sample 的总 nucleotide count 用哪个 axis？
3. 两个结果的 shape 分别是什么？

#### 答案

1. axis0
2. axis1
3. (4,), (3,)

---

### 练习 3｜`reshape()`

给定：

```python
x = np.arange(12)
```

回答：

```python
x.shape
```

输出：

```text
(12,)
```

是什么？

下面哪些 reshape 合法？

```python
x.reshape(3, 4)

x.reshape(2, 6)

x.reshape(4, 4)

x.reshape(3, -1)
```

报错：

```text
ValueError: cannot reshape array of size 12 into shape (4,4)  (第 5 行)
```

#### 答案
x.shape是(12,)。除了x.reshape(4,4)都合法

---

### 练习 4｜为什么 `(3,)` 和 `(3, 1)` 不一样？

给定：

```python
x = np.array([
    10,
    20,
    30
])
```

写代码分别把它变成：

```text
(3, 1)
```

和：

```text
(1, 3)
```

#### 答案

x.reshape(3,1); x.reshape(1,3)

---

### 练习 5｜Broadcasting

给定：

```python
x = np.array([
    [10, 20, 30],
    [40, 50, 60]
])

offset = np.array([
    1,
    2,
    3
])
```

预测：

```python
x + offset
```

输出：

```text
array([[11, 22, 33],
       [41, 52, 63]])
```

并解释为什么 broadcasting 合法。

### 答案


shape：

```text
x
(2, 3)

offset
(3,)
```

把：

```text
(3,)
```

从 broadcasting 角度看成：

```text
(1, 3)
```

于是：

```text
(2, 3)
(1, 3)
```

从右向左：

```text
3 vs 3
→ compatible

2 vs 1
→ compatible
```

所以可以 broadcast。

结果：

```python
array([
    [11, 22, 33],
    [41, 52, 63]
])
```

相当于：

```text
每一行
+
[1, 2, 3]
```

---

### 练习 6｜使用 `keepdims`

给定：

```python
x = np.array([
    [10, 20, 30],
    [40, 50, 60]
])
```

比较：

```python
x.sum(axis=1)
```

输出：

```text
array([ 60, 150])
```

和：

```python
x.sum(
    axis=1,
    keepdims=True
)
```

输出：

```text
array([[ 60],
       [150]])
```

的结果和 shape。

#### 答案

x.sum(axis=1) 的结果为[60,150]，shape为(2,)。加上keepdims后，结果为[[60],[150]]，shape为(2,1)。

---

### 练习 7｜Boolean indexing

给定：

```python
depth = np.array([
    3,
    10,
    15,
    20,
    50,
    100
])
```

要求：

1. 找出 depth ≥ 20 的值
2. 找出 10 ≤ depth ≤ 50 的值
3. 创建 copy，把 depth < 10 的值改为 0

#### 答案

```python
depth[depth>20]
depth[(depth>=10) & (depth<=50)]
depth_new = depth.copy
depth_new[depth_new < 10] = 10
```

报错：

```text
TypeError: '<' not supported between instances of 'builtin_function_or_method' and 'int'  (第 4 行)
```

---

### 练习 8｜One-hot encoding

给定：

```python
seq = "ACAGA"
```

要求使用：

```text
A → [1, 0, 0, 0]
C → [0, 1, 0, 0]
G → [0, 0, 1, 0]
T → [0, 0, 0, 1]
```

创建 one-hot matrix。

然后：

1. 输出 matrix shape
2. 使用 NumPy 计算 A/C/G/T 分别出现几次

### 答案

```python
seq = "ACAGA"

encoding = {
    "A": [1,0,0,0],
    "C": [0,1,0,0],
    "G": [0,0,1,0],
    "T": [0,0,0,1]
}

one_hot = np.array([
    encoding[base]
    for base in seq
])

print(one_hot)
one_hot.sum(axis = 0)
```

输出：

```text
[[1 0 0 0]
 [0 1 0 0]
 [1 0 0 0]
 [0 0 1 0]
 [1 0 0 0]]
array([3, 1, 1, 0])
```

---

### 练习 9｜Coverage matrix 综合题

给定：

```python
coverage = np.array([
    [10, 20, 5, 30],
    [15, 25, 10, 40],
    [20, 30, 15, 50]
])
```

定义：

```text
rows = samples
columns = genomic positions
```

要求：

1. 计算每个 genomic position 的平均 coverage
2. 计算每个 sample 的平均 coverage
3. 找出所有 coverage < 15 的值
4. 创建一个新的 matrix，把所有 coverage < 15 改成 0
5. 每个 genomic position 减去该 position 在所有 samples 中的平均值

### 答案

```python
coverage = np.array([
    [10, 20, 5, 30],
    [15, 25, 10, 40],
    [20, 30, 15, 50]
])

# 1
coverage.mean(axis=0)
# 2
coverage.mean(axis=1)
# 3
coverage[coverage<15]
# 4
filtered = coverage.copy()
filtered[filtered<15] = 0
# 5
position_mean = coverage.mean(axis=0)
coverage - position_mean
```

输出：

```text
array([[ -5.,  -5.,  -5., -10.],
       [  0.,   0.,   0.,   0.],
       [  5.,   5.,   5.,  10.]])
```

---

# 第 18 章　Pandas：从 NumPy array 到组学数据表

## 18.1 DataFrame：Python 中的表格数据

首先：

```python
import pandas as pd
```

这是 Pandas 几乎固定的写法：

```text
pandas
↓
pd
```

和：

```python
import numpy as np
```

一样。

---

### 从一个简单的 genomics table 开始

```python
import pandas as pd

df = pd.DataFrame({
    "gene": [
        "TP53",
        "EGFR",
        "KRAS",
        "MYC"
    ],
    "chrom": [
        "chr17",
        "chr7",
        "chr12",
        "chr8"
    ],
    "length": [
        19149,
        188307,
        45646,
        6000
    ],
    "expression": [
        12.5,
        35.2,
        8.7,
        50.1
    ]
})

df
```

输出：

```text
   gene  chrom  length  expression
0  TP53  chr17   19149        12.5
1  EGFR   chr7  188307        35.2
2  KRAS  chr12   45646         8.7
3   MYC   chr8    6000        50.1
```

这里最明显的新东西有三个：

```text
columns
index
不同 column 可以有不同 dtype
```

---

### DataFrame 和 NumPy ndarray 的根本区别

先看：

```python
df.shape
```

输出：

```text
(4, 4)
```

这和 NumPy 很像：

```text
4 rows
×
4 columns
```

但是 DataFrame 不只是一个 `(4, 4)` matrix。

它的 column 有名字：

```python
df.columns
```

输出：

```text
Index(['gene', 'chrom', 'length', 'expression'], dtype='str')
```

还有：

```python
df.index
```

输出：

```text
RangeIndex(start=0, stop=4, step=1)
```

所以 DataFrame 可以粗略理解成：

```text
二维数据
+
column labels
+
row index
```

---

#### 最重要的区别：不同 column 可以保存不同 dtype

查看：

```python
df.dtypes
```

输出：

```text
gene              str
chrom             str
length          int64
expression    float64
dtype: object
```

也就是说：

```text
gene
↓
string-like data

length
↓
integer

expression
↓
float
```

这和 NumPy：

```python
np.array(...)
```

通常希望整个 array 拥有统一 dtype，是非常不同的设计。

---

### 和 R 的对照

R：

```r
df <- data.frame(
    gene = c("TP53", "EGFR"),
    length = c(19149, 188307)
)
```

Pandas：

```python
df = pd.DataFrame({
    "gene": [
        "TP53",
        "EGFR"
    ],
    "length": [
        19149,
        188307
    ]
})
```

概念上：

（示意，不运行）

```text
Pandas DataFrame
≈
R data.frame / tibble
```

这个类比非常有用。

当然实现机制并不完全相同，但对于数据分析思维而言，两者非常接近。

---

## 18.2 从真实文件读取 DataFrame

实际工作当然不会经常手写：

```python
pd.DataFrame({...})
```

更多时候你会有：

```text
expression.tsv
variants.tsv
genes.csv
metadata.csv
```

例如：

```python
df = pd.read_csv(
    "genes.tsv",
    sep="\t"
)
```

这里：

```text
read_csv
```

名字虽然叫 CSV，但只要通过：

```python
sep="\t"
```

指定 tab separator，就可以读取 TSV。

这点和 R：

```r
read.delim(...)
```

或者：

```r
readr::read_tsv(...)
```

的思路类似。

读取后第一件事情通常不是立刻分析，而是检查：

```python
df.head()
```

输出：

```text
   gene  length
0  TP53   19149
1  EGFR  188307
```

前几行。

```python
df.shape
```

输出：

（示意，不运行）

```text
(2, 2)
```

多少 rows 和 columns。

```python
df.columns
```

输出：

```text
Index(['gene', 'length'], dtype='str')
```

有哪些 column。

```python
df.dtypes
```

输出：

```text
gene        str
length    int64
dtype: object
```

每列是什么 dtype。

以及非常常用的：

```python
df.info()
```

输出：

```text
<class 'pandas.DataFrame'>
RangeIndex: 2 entries, 0 to 1
Data columns (total 2 columns):
 #   Column  Non-Null Count  Dtype
---  ------  --------------  -----
 0   gene    2 non-null      str  
 1   length  2 non-null      int64
dtypes: int64(1), str(1)
memory usage: 164.0 bytes
```

它会给你一个整体结构摘要。

对于科研分析，我非常建议形成这种习惯：

```text
read data
↓
head
↓
shape
↓
columns
↓
dtypes / info
↓
再分析
```

而不是读完文件立刻开始做十几步 transformation。

---

```python
df = pd.read_csv("genome_summary.tsv", sep="\t")

df.head()
```

```python
df.shape
```

输出：

```text
(2, 2)
```

```python
df.columns
```

输出：

```text
Index(['gene', 'length'], dtype='str')
```

```python
df.info()
```

输出：

```text
<class 'pandas.DataFrame'>
RangeIndex: 2 entries, 0 to 1
Data columns (total 2 columns):
 #   Column  Non-Null Count  Dtype
---  ------  --------------  -----
 0   gene    2 non-null      str  
 1   length  2 non-null      int64
dtypes: int64(1), str(1)
memory usage: 164.0 bytes
```

## 18.3 选择数据：column、row 与 boolean filtering

Pandas 初学时最容易乱的地方，就是：

```text
df["..."]
df.loc[...]
df.iloc[...]
```

看起来都是“取数据”，但其实解决的是不同问题。

最核心的问题只有两个：

> 我要取哪些 rows？

以及：

> 我要取哪些 columns？

---

### 选择一个 column

最常见：

```python
import pandas as pd

df = pd.DataFrame({
    "gene": ["TP53", "EGFR", "KRAS", "MYC"],
    "chrom": ["chr17", "chr7", "chr12", "chr8"],
    "length": [19149, 188307, 45646, 6000],
    "expression": [12.5, 35.2, 8.7, 50.1]
})

df["gene"]
```

输出：

```text
0    TP53
1    EGFR
2    KRAS
3     MYC
Name: gene, dtype: str
```

结果类似：

```text
0    TP53
1    EGFR
2    KRAS
3     MYC
```

这个结果不是 DataFrame，而是：

```python
type(df["gene"])
```

输出：

```text
<class 'pandas.Series'>
```

所以 Pandas 中还有一个核心数据结构：

```text
Series
```

可以暂时理解成：

> **带 index 的一维数据。**

例如：

```python
df["expression"]
```

输出：

```text
0    12.5
1    35.2
2     8.7
3    50.1
Name: expression, dtype: float64
```

就是一个一维 Series。

---

如果想保留二维 DataFrame：

```python
df[["gene"]]
```

输出：

```text
   gene
0  TP53
1  EGFR
2  KRAS
3   MYC
```

注意是：

```text
双层 []
```

结果仍然是：

```python
type(df[["gene"]])
```

输出：

```text
<class 'pandas.DataFrame'>
```

所以：

```python
df["gene"]
```

输出：

```text
0    TP53
1    EGFR
2    KRAS
3     MYC
Name: gene, dtype: str
```

得到：

```text
Series
```

而：

```python
df[["gene"]]
```

输出：

```text
   gene
0  TP53
1  EGFR
2  KRAS
3   MYC
```

得到：

```text
DataFrame
```

这个区别以后经常会影响 function 的输入和输出。

---

### 一次选择多个 columns

```python
df[
    [
        "gene", "expression"
    ]
]
```

输出：

```text
   gene  expression
0  TP53        12.5
1  EGFR        35.2
2  KRAS         8.7
3   MYC        50.1
```

这和 tidyverse：

```r
df |>
    select(
        gene,
        expression
    )
```

思维非常接近。

---

### Boolean filtering

假设只想保留：

```text
expression > 20
```

首先：

```python
df["expression"] > 20
```

输出：

```text
0    False
1     True
2    False
3     True
Name: expression, dtype: bool
```

会得到：

```text
False
True
False
True
```

这就是 第 17 章 已经认识的：

```text
boolean mask
```

然后：

```python
df[
    df["expression"] > 20
]
```

输出：

```text
   gene chrom  length  expression
1  EGFR  chr7  188307        35.2
3   MYC  chr8    6000        50.1
```

得到：

```text
   gene   chrom   length   expression
1  EGFR   chr7    188307         35.2
3  MYC    chr8      6000         50.1
```

逻辑和 NumPy：

```python
x[x > 20]
```

完全是一条思维链。

所以你会发现 第 17 章 的 boolean indexing 并不是独立知识。

到了 Pandas，它直接变成了表格筛选。

---

### 多个条件

例如：

```text
expression > 10
并且
length < 50000
```

写：

```python
filtered = df[
    (df["expression"] > 10) & (df["length"] < 50000)
]

filtered
```

输出：

```text
   gene  chrom  length  expression
0  TP53  chr17   19149        12.5
3   MYC   chr8    6000        50.1
```

注意依然是：

```python
&
```

不是：

```python
and
```

并且每个 condition 都加括号：

```python
(condition1) & (condition2)
```

原因和 NumPy 完全一样：

```text
每个 condition
↓
产生一整个 boolean Series
```

我们要进行的是：

```text
element-wise logical operation
```

---

### `.loc`：按照 label 选择 row 和 column

`.loc` 可以理解成：

```text
label-based selection
```

最常见模式：

```python
df.loc[
    rows,
    columns
]
```

例如：

```python
df.loc[
    df["expression"] > 20,
    [
        "gene",
        "expression"
    ]
]
```

输出：

```text
   gene  expression
1  EGFR        35.2
3   MYC        50.1
```

得到：

```text
   gene   expression
1  EGFR         35.2
3  MYC          50.1
```

这句话实际上同时完成：

```text
rows
↓
expression > 20

columns
↓
gene + expression
```

---

对于真实分析，这种写法非常自然：

```python
high_expression = df.loc[
    df["expression"] > 20,
    [
        "gene", "chrom", "expression"
    ]
]

high_expression
```

输出：

```text
   gene chrom  expression
1  EGFR  chr7        35.2
3   MYC  chr8        50.1
```

可以直接读成：

> 从 `df` 中找到 expression > 20 的 rows，并选择 gene、chrom 和 expression 三列。

---

### `.iloc`：按照 integer position 选择

`.iloc` 是：

```text
integer-location based selection
```

例如：

```python
df.iloc[0]
```

输出：

```text
gene           TP53
chrom         chr17
length        19149
expression     12.5
Name: 0, dtype: object
```

表示：

```text
第 0 行
```

而：

```python
df.iloc[0:2]
```

输出：

```text
   gene  chrom  length  expression
0  TP53  chr17   19149        12.5
1  EGFR   chr7  188307        35.2
```

表示：

```text
第 0、1 行
```

这再次回到 Python 的 slicing：

```text
start included
stop excluded
```

例如：

```python
df.iloc[
    0:2,
    0:3
]
```

输出：

```text
   gene  chrom  length
0  TP53  chr17   19149
1  EGFR   chr7  188307
```

表示：

```text
rows:
0 和 1

columns:
0、1、2
```

---

所以可以先建立非常清楚的区别：

```text
loc
↓
labels / conditions

iloc
↓
integer positions
```

例如：

```python
df.loc[
    df["expression"] > 20,
    "gene"
]
```

输出：

```text
1    EGFR
3     MYC
Name: gene, dtype: str
```

和：

```python
df.iloc[
    0:3,
    0
]
```

输出：

```text
0    TP53
1    EGFR
2    KRAS
Name: gene, dtype: str
```

虽然都在取数据，思维完全不同。

---

### 对 R 用户特别重要的一点：Pandas 的 index 不是 R row number

默认 DataFrame：

```text
index
0
1
2
3
```

看起来很像普通 row number。

但实际上：

> `index` 是 DataFrame 自己的一组 row labels。

例如：

```python
df = df.set_index("gene")
df.index
```

输出：

```text
Index(['TP53', 'EGFR', 'KRAS', 'MYC'], dtype='str', name='gene')
```

现在：

```text
gene
TP53
EGFR
KRAS
MYC
```

成为 index。

此时：

```python
df
```

输出：

```text
      chrom  length  expression
gene                           
TP53  chr17   19149        12.5
EGFR   chr7  188307        35.2
KRAS  chr12   45646         8.7
MYC    chr8    6000        50.1
```

```python
df.loc["TP53"]
```

输出：

```text
chrom         chr17
length        19149
expression     12.5
Name: TP53, dtype: object
```

是合法的。

但：

```python
df.iloc[0]
```

输出：

```text
chrom         chr17
length        19149
expression     12.5
Name: TP53, dtype: object
```

仍然表示：

```text
第一个 position
```

所以：

```text
loc
↓
看 index label

iloc
↓
看 physical position
```

这两个概念一定不要混在一起。

---

## 18.4 创建和修改 column：Pandas 中的 vectorized transformation

Data analysis 中非常常见的任务是：

```text
已有 columns
↓
计算新 column
```

例如：

```python
df["length_kb"] = (df["length"] / 1000)
df
```

输出：

```text
      chrom  length  expression  length_kb
gene                                      
TP53  chr17   19149        12.5     19.149
EGFR   chr7  188307        35.2    188.307
KRAS  chr12   45646         8.7     45.646
MYC    chr8    6000        50.1      6.000
```

这里没有写：

```python
for ...
```

因为：

```python
df["length"]
```

输出：

```text
gene
TP53     19149
EGFR    188307
KRAS     45646
MYC       6000
Name: length, dtype: int64
```

本身就是一个 Series。

所以：

```python
df["length"] / 1000
```

输出：

```text
gene
TP53     19.149
EGFR    188.307
KRAS     45.646
MYC       6.000
Name: length, dtype: float64
```

会进行 element-wise vectorized operation。

这和 R：

```r
df$length_kb <- df$length / 1000
```

思维几乎完全一样。

---

### 根据多个 columns 创建新 column

例如：

```python
df["end"] = [
    7687550,
    55211628,
    25250936,
    128753680
]

df["start"] = [
    7668402,
    55019017,
    25205246,
    128747680
]
```

可以：

```python
df["region_length"] = (
    df["end"]
    -
    df["start"]
)
```

这就是非常典型的：

```text
column-wise vectorized calculation
```

---

### `assign()`：另一种常见写法

你也可能看到：

```python
df = df.assign(
    length_kb=df["length"] / 1000
)
```

如果用 tidyverse 思维类比，它比直接赋值：

```python
df["length_kb"] = ...
```

更接近：

```r
mutate()
```

但是目前不必强迫自己使用某一种。

两种都很常见：

```python
df["new_column"] = ...
```

和：

```python
df.assign(...)
```

先真正理解 transformation，再谈 coding style。

---

## 18.5 缺失值：`NaN`

真实组学表中经常有 missing value。

例如：

```python
df = pd.DataFrame({
    "gene": [
        "TP53",
        "EGFR",
        "KRAS"
    ],
    "expression": [
        12.5,
        None,
        8.7
    ]
})
```

打印：

```python
df
```

输出：

```text
   gene  expression
0  TP53        12.5
1  EGFR         NaN
2  KRAS         8.7
```

通常会看到：

```text
gene   expression
TP53   12.5
EGFR   NaN
KRAS   8.7
```

这里：

```text
NaN
```

代表 missing value。

检测：

```python
df["expression"].isna()
```

输出：

```text
0    False
1     True
2    False
Name: expression, dtype: bool
```

得到：

```text
False
True
False
```

只保留不是 missing 的：

```python
df[
    df["expression"].notna()
]
```

输出：

```text
   gene  expression
0  TP53        12.5
2  KRAS         8.7
```

---

也可以：

```python
df.dropna()
```

输出：

```text
   gene  expression
0  TP53        12.5
2  KRAS         8.7
```

删除含 missing value 的 rows。

或者：

```python
df["expression"] = (
    df["expression"].fillna(0)
)
```

把 missing value 填成 0。

但是科研分析中必须特别注意：

> **缺失值应该怎样处理，是 biological/statistical question，不只是 programming question。**

例如：

```text
missing expression
```

是否真的等于：

```text
expression = 0
```

完全取决于数据含义。

所以：

```python
fillna(0)
```

虽然语法很简单，但不能无脑使用。

这和你在 R 中处理：

```r
NA
```

是同一个原则。

---

## 18.6 `groupby()`：从“每一行”进入“分组统计”

这是 Pandas 最重要的能力之一。

假设我们有：

```python
df = pd.DataFrame({
    "sample": [
        "S1",
        "S1",
        "S2",
        "S2",
        "S3",
        "S3"
    ],
    "gene": [
        "TP53",
        "EGFR",
        "TP53",
        "EGFR",
        "TP53",
        "EGFR"
    ],
    "expression": [
        10,
        20,
        15,
        30,
        20,
        40
    ]
})

df
```

输出：

```text
  sample  gene  expression
0     S1  TP53          10
1     S1  EGFR          20
2     S2  TP53          15
3     S2  EGFR          30
4     S3  TP53          20
5     S3  EGFR          40
```

现在问：

> 每个 gene 的平均 expression 是多少？

这个问题的逻辑是：

```text
按 gene 分组
↓
取 expression
↓
求 mean
```

Pandas：

```python
df.groupby("gene")["expression"].mean()
```

输出：

```text
gene
EGFR    30.0
TP53    15.0
Name: expression, dtype: float64
```

得到：

```text
gene
EGFR    30.0
TP53    15.0
```

这和 tidyverse：

```r
df |>
    group_by(gene) |>
    summarise(
        mean_expression =
            mean(expression)
    )
```

本质上就是同一个：

```text
split
↓
apply
↓
combine
```

的思路。

---

### 把 `groupby` 拆开理解

不要一开始把：

```python
df.groupby("gene")["expression"].mean()
```

输出：

```text
gene
EGFR    30.0
TP53    15.0
Name: expression, dtype: float64
```

当成一串必须背的代码。

它实际上是：

```python
df.groupby("gene")
```

输出：

```text
<pandas.api.typing.DataFrameGroupBy object at 0x000002376245A030>
```

先定义：

> 数据按照哪个 variable 分组。

然后：

```python
["expression"]
```

输出：

```text
['expression']
```

表示：

> 我要分析哪个 column。

最后：

```python
.mean()
```

表示：

> 每组做什么 aggregation。

所以结构：

```text
group
↓
select variable
↓
aggregate
```

---

### 多种 aggregation

除了：

```python
.mean()
```

还可以：

```python
.sum()
.min()
.max()
.count()
.median()
```

例如：

```python
df.groupby("gene")["expression"].max()
```

输出：

```text
gene
EGFR    40
TP53    20
Name: expression, dtype: int64
```


得到每个 gene 的最大 expression。

---

更常见的是一次做多个：

```python
summary = (
    df
    .groupby("gene")["expression"]
    .agg([
        "mean",
        "median",
        "min",
        "max",
        "count"
    ])
)

summary
```

输出：

```text
      mean  median  min  max  count
gene                               
EGFR  30.0    30.0   20   40      3
TP53  15.0    15.0   10   20      3
```

结果类似：

```text
       mean   median   min   max   count
gene

EGFR   30.0    30.0    20    40      3
TP53   15.0    15.0    10    20      3
```

---

### 为什么结果中的 `gene` 跑到 index 里了？

这是 Pandas 初学时很容易困惑的一点。

执行：

```python
df.groupby("gene")["expression"].mean()
```

输出：

```text
gene
EGFR    30.0
TP53    15.0
Name: expression, dtype: float64
```

结果中的：

```text
gene
```

默认变成了 index。

如果希望它重新变成普通 column：

```python
summary = (
    df
    .groupby("gene")["expression"]
    .mean()
    .reset_index()
)

summary
```

输出：

```text
   gene  expression
0  EGFR        30.0
1  TP53        15.0
```

现在：

```text
gene   expression

EGFR   30.0
TP53   15.0
```

又成为普通 DataFrame。

---

也可以直接：

```python
summary = (
    df
    .groupby("gene", as_index=False)["expression"]
    .mean()
)

summary
```

输出：

```text
   gene  expression
0  EGFR        30.0
1  TP53        15.0
```

这里：

```python
as_index=False
```

表示：

> 不要把 grouping variable 放进 index。

对于很多来自 R/tidyverse 的用户，这种形式有时更直觉。

---

### 多个 grouping variables

假设再加入：

```text
condition
```

例如：

```python
df = pd.DataFrame({
    "condition": [
        "control",
        "control",
        "treated",
        "treated",
        "control",
        "treated"
    ],
    "gene": [
        "TP53",
        "EGFR",
        "TP53",
        "EGFR",
        "TP53",
        "EGFR"
    ],
    "expression": [
        10,
        20,
        30,
        50,
        20,
        70
    ]
})
```

可以：

```python
df.groupby(["condition", "gene"], as_index=False)["expression"].mean()
```

输出：

```text
  condition  gene  expression
0   control  EGFR        20.0
1   control  TP53        15.0
2   treated  EGFR        60.0
3   treated  TP53        30.0
```

即：

```text
condition × gene
```

每一个 combination 单独统计。

这就是：

```r
group_by(
    condition,
    gene
)
```

的 Pandas 对应思维。

---

## 18.7 `merge()`：把多个数据表连接起来

真实生物信息学项目中，数据通常不会全部存在一个 table 中。

例如：

```text
expression.tsv

gene
expression
```

同时还有：

```text
annotation.tsv

gene
chrom
biotype
```

我们需要：

```text
gene
↓
作为 key
↓
把两个 table 合并
```

这就是：

```python
merge()
```

---

假设：

```python
import pandas as pd

expression = pd.DataFrame({
    "gene": ["TP53", "EGFR", "KRAS"],
    "expression": [12.5, 35.2, 8.7]
})

annotation = pd.DataFrame({
    "gene": ["TP53", "EGFR", "MYC"],
    "chrom": ["chr17", "chr7", "chr8"]
})
```


注意两个表的 gene 并不完全一样：

```text
expression:

TP53
EGFR
KRAS
```

而：

```text
annotation:

TP53
EGFR
MYC
```

---

### Inner join

```python
expression.merge(
    annotation,
    on="gene",
    how = "inner"
)
```

输出：

```text
   gene  expression  chrom
0  TP53        12.5  chr17
1  EGFR        35.2   chr7
```

因为 inner join 只保留：

```text
两个 table 都存在的 key
```

也就是：

```text
TP53
EGFR
```

---

### Left join

```python
expression.merge(
    annotation,
    on="gene",
    how="left"
)
```

输出：

```text
   gene  expression  chrom
0  TP53        12.5  chr17
1  EGFR        35.2   chr7
2  KRAS         8.7    NaN
```

因为 left join 保留：

> 左边 `expression` table 中的所有 rows。

所以：

```text
KRAS
```

仍然存在，只是 annotation 中找不到对应数据，因此：

```text
chrom = NaN
```
---

### Outer join

```python
expression.merge(
    annotation,
    on="gene",
    how="outer"
)
```

输出：

```text
   gene  expression  chrom
0  EGFR        35.2   chr7
1  KRAS         8.7    NaN
2   MYC         NaN   chr8
3  TP53        12.5  chr17
```

会保留两个 table 中的所有 key：

```text
TP53
EGFR
KRAS
MYC
```

缺失的信息用：

```text
NaN
```

表示。

---

### 和 dplyr 对照

这个对应关系几乎可以直接迁移：

```text
Pandas

how="inner"
↓
dplyr::inner_join()


how="left"
↓
dplyr::left_join()


how="outer"
↓
dplyr::full_join()
```

所以你不需要重新学习 join 的统计学/数据分析概念。

真正需要学习的是 Pandas 的写法。

---

## 18.8 `merge` 前一定要问：key 是否唯一？

这是实际科研分析里比语法重要得多的问题。

假设：

```text
expression
```

中：

```text
TP53
```

只有一行。

但：

```text
annotation
```

中：

```text
TP53
```

出现三次。

那么：

```python
expression.merge(
    annotation,
    on="gene"
)
```

输出：

```text
   gene  expression  chrom
0  TP53        12.5  chr17
1  EGFR        35.2   chr7
```

之后 TP53 就会扩展成三行。

因为 merge 不是：

```text
“把 annotation 随便贴到 expression 上”
```

而是在做：

```text
key matching
```

如果左右两边 key 都重复，就可能发生：

```text
many-to-many expansion
```

所以 merge 之前，非常值得检查：

```python
expression["gene"].is_unique
```

输出：

```text
True
```

或者

```python
expression["gene"].duplicated()
```

输出：

```text
0    False
1    False
2    False
Name: gene, dtype: bool
```

以及

```python
expression[
    expression["gene"].duplicated()
]
```

输出：

```text
Empty DataFrame
Columns: [gene, expression]
Index: []
```

这在：

```text
gene annotation
transcript annotation
variant annotation
sample metadata
```

中尤其重要。

因为：

```text
gene
```

和：

```text
transcript
```

往往天然不是一对一关系。

> **很多 merge bug 并不会报错，而是悄悄让 rows 数量膨胀。**

这是比记住 `how="left"` 更值得掌握的 Pandas 技能。

---

## 18.9 一个完整的 genomics workflow

现在把这一章串起来。

假设：

```python
df = pd.DataFrame({
    "sample": ["S1", "S1", "S2", "S2", "S3", "S3"],
    "gene": [ "TP53", "EGFR", "TP53", "EGFR", "TP53", "EGFR"],
    "expression": [10, 5, 20, 30, 15, 40]
})

annotation = pd.DataFrame({
    "gene": [ "TP53", "EGFR"],
    "chrom": ["chr17", "chr7"],
    "biotype": ["protein_coding", "protein_coding"]
})
```


---

第一步，只保留：

```text
expression >= 10
```

```python
filtered = df[df["expression"] >= 10]
filtered
```

输出：

```text
  sample  gene  expression
0     S1  TP53          10
2     S2  TP53          20
3     S2  EGFR          30
4     S3  TP53          15
5     S3  EGFR          40
```

---

第二步，计算每个 gene 的平均 expression：

```python
summary = filtered.groupby("gene",as_index=False)["expression"].mean()
summary
```

输出：

```text
   gene  expression
0  EGFR        35.0
1  TP53        15.0
```

---

第三步，加入 annotation：

```python
summary.merge(annotation, on="gene",how="left")
```

输出：

```text
   gene  expression  chrom         biotype
0  EGFR        35.0   chr7  protein_coding
1  TP53        15.0  chr17  protein_coding
```

整个 workflow：

```text
raw table
↓
filter rows
↓
group
↓
summarise
↓
join annotation
↓
final table
```

你在 R 中其实已经做过无数次。

真正变化的只是语法：

```text
R / tidyverse
↓
Python / Pandas
```

而数据分析思维几乎完全可以迁移。

---

## 18.10 Pandas 和 NumPy 到底怎么分工？

到这里应该把 第 16–18 章 连起来。

NumPy：

```text
ndarray
↓
规则 numerical data
↓
fast numerical operations
↓
matrix / tensor
```

例如：

```text
coverage matrix
one-hot sequence
genotype matrix
image
deep learning input
```

Pandas：

```text
DataFrame
↓
labeled tabular data
↓
mixed columns
↓
filter / group / merge
```

例如：

```text
sample metadata
gene expression table
variant summary
annotation table
clinical variables
GWAS results
```

一个非常常见的真实 workflow 是：

```text
CSV / TSV
↓
Pandas DataFrame
↓
clean / filter / merge
↓
select numerical columns
↓
NumPy ndarray
↓
machine learning / statistics
```

例如：


```python
X = df[
    [
        "feature1",
        "feature2",
        "feature3"
    ]
].to_numpy()
```

报错：

```text
KeyError: "None of [Index(['feature1', 'feature2', 'feature3'], dtype='str')] are in the [columns]"  (第 6352 行)
```

现在：

```python
type(X)
```

就是：

```python
numpy.ndarray
```

也就是说：

```text
Pandas
↓
数据管理

NumPy
↓
数值计算
```

两者不是竞争关系，而是经常一起使用。

---

## 18.11 本章最重要的心智模型

如果这一章最后只保留几个概念，希望是下面这些。

第一：

```text
DataFrame
=
二维表格
+
column labels
+
row index
+
每列独立 dtype
```

---

第二：

```python
df["gene"]
```

输出：

```text
0    TP53
1    EGFR
2    TP53
3    EGFR
4    TP53
5    EGFR
Name: gene, dtype: str
```

选择 column。

```python
df.loc[
    row_condition,
    columns
]
```

按照 labels / conditions 选择。

```python
df.iloc[
    row_positions,
    column_positions
]
```

按照 integer positions 选择。

---

第三：

Pandas filtering 本质仍然是 第 17 章 的：

```text
boolean mask
```

例如：

```python
df[
    df["expression"] > 20
]
```

输出：

```text
  sample  gene  expression
3     S2  EGFR          30
5     S3  EGFR          40
```

---

第四：

```python
df.groupby(...)
```

不要当成特殊魔法。

它的核心始终是：

```text
split
↓
apply
↓
combine
```

也就是：

```text
分组
↓
每组统计
↓
重新组合
```

---

第五：

```python
merge()
```

的核心不是“把两个表拼起来”。

而是：

```text
根据 key
建立 row 对 row 的匹配关系
```

所以 merge 前一定要意识到：

```text
key 是否唯一？
是一对一？
一对多？
还是多对多？
```

---

第六：

对于你的背景，一个很好用的迁移表是：

```text
R / tidyverse             Pandas

data.frame / tibble       DataFrame

select()                  df[[...]]

filter()                  df[mask]
                          df.loc[mask]

mutate()                  df["new"] = ...
                          df.assign(...)

group_by()                df.groupby(...)

summarise()               .agg(...)
                          .mean()
                          .sum()

left_join()               merge(..., how="left")

inner_join()              merge(..., how="inner")

full_join()               merge(..., how="outer")

is.na()                   .isna()

drop_na()                 .dropna()
```

但是千万不要因此试图：

> 把每一句 tidyverse 代码机械翻译成 Pandas。

更好的目标是：

> **保留你已有的数据分析思维，同时学习 Pandas 自己自然的表达方式。**

---

## 练习

---

### 练习 1｜创建并检查 DataFrame

创建：

```text
gene   chrom   expression

TP53   chr17   12.5
EGFR   chr7    35.2
KRAS   chr12   8.7
MYC    chr8    50.1
```

然后：

1. 查看 shape
2. 查看 columns
3. 查看 dtype
4. 查看前两行

#### 答案

```python
import pandas as pd

df = pd.DataFrame({
    "gene" : ["TP53", "EGFR", "KRAS", "MYC"],
    "chrom" : ["chr17", "chr7", "chr12", "chr8"],
    "expression" : [12.5, 35.2, 8.7, 50.1]
})

df
```

输出：

```text
   gene  chrom  expression
0  TP53  chr17        12.5
1  EGFR   chr7        35.2
2  KRAS  chr12         8.7
3   MYC   chr8        50.1
```

```python
df.shape
```

输出：

```text
(4, 3)
```

```python
df.columns
```

输出：

```text
Index(['gene', 'chrom', 'expression'], dtype='str')
```

```python
df.dtypes
```

输出：

```text
gene              str
chrom             str
expression    float64
dtype: object
```

```python
df.head(n=2)
```

输出：

```text
   gene  chrom  expression
0  TP53  chr17        12.5
1  EGFR   chr7        35.2
```


---

### 练习 2｜选择 columns

从 `df` 中分别取：

1. `gene`
2. `gene + expression`

并说明结果类型。

#### 答案

```python
df["gene"]
```

输出：

```text
0    TP53
1    EGFR
2    KRAS
3     MYC
Name: gene, dtype: str
```

```python
type(df["gene"])
```

输出：

```text
<class 'pandas.Series'>
```

```python
type(df[["gene"]])
```

输出：

```text
<class 'pandas.DataFrame'>
```

```python
df[["gene","expression"]]
```

输出：

```text
   gene  expression
0  TP53        12.5
1  EGFR        35.2
2  KRAS         8.7
3   MYC        50.1
```

```python
type(df[["gene","expression"]])
```

输出：

```text
<class 'pandas.DataFrame'>
```


---

### 练习 3｜Boolean filtering

找出：

```text
expression >= 20
```

的 genes。

#### 答案

```python
df[df["expression"] >= 20]["gene"]
```

输出：

```text
1    EGFR
3     MYC
Name: gene, dtype: str
```

```python
df.loc[
    df["expression"] >= 20,
    ["gene","expression"]
]
```

输出：

```text
   gene  expression
1  EGFR        35.2
3   MYC        50.1
```


---

### 练习 4｜多个条件

只保留：

```text
expression >= 10
```

并且：

```text
expression <= 40
```

的 rows。

#### 答案

```python
df[
    (df["expression"] >= 10)
    &
    (df["expression"] <= 40)
]
```

输出：

```text
   gene  chrom  expression
0  TP53  chr17        12.5
1  EGFR   chr7        35.2
```

---

### 练习 5｜创建新 column

给：

```python
df["length"] = [
    19149,
    188307,
    45646,
    6000
]
```

创建：

```text
length_kb
```

#### 答案

```python
df["length"] = [
    19149,
    188307,
    45646,
    6000
]

df["length_kb"] = (df["length"] / 1000)
df
```

输出：

```text
   gene  chrom  expression  length  length_kb
0  TP53  chr17        12.5   19149     19.149
1  EGFR   chr7        35.2  188307    188.307
2  KRAS  chr12         8.7   45646     45.646
3   MYC   chr8        50.1    6000      6.000
```


---

### 练习 6｜缺失值

```python
x = pd.DataFrame({
    "gene": [
        "TP53",
        "EGFR",
        "KRAS"
    ],
    "expression": [
        10,
        None,
        30
    ]
})
```

要求：

1. 找到 missing row
2. 删除 missing row
3. 创建 copy，并把 missing 填成 0

#### 答案

1. 找到 missing row

```python
x = pd.DataFrame({
    "gene": ["TP53", "EGFR", "KRAS"],
    "expression": [10, None, 30]
})

x[x["expression"].isna()]
```

输出：

```text
   gene  expression
1  EGFR         NaN
```

2. 删除 missing row

```python
filtered = x[x["expression"].notna()]
filtered
```

输出：

```text
   gene  expression
0  TP53        10.0
2  KRAS        30.0
```

```python
filtered = x.dropna()
filtered
```

输出：

```text
   gene  expression
0  TP53        10.0
2  KRAS        30.0
```

创建 copy，并把 missing 填成 0

```python
filtered = x.copy()
filtered["expression"] = (filtered["expression"].fillna(0))
filtered
```

输出：

```text
   gene  expression
0  TP53        10.0
1  EGFR         0.0
2  KRAS        30.0
```


---

### 练习 7｜`groupby`

数据：

```python
expr = pd.DataFrame({
    "sample": [
        "S1",
        "S1",
        "S2",
        "S2",
        "S3",
        "S3"
    ],
    "gene": [
        "TP53",
        "EGFR",
        "TP53",
        "EGFR",
        "TP53",
        "EGFR"
    ],
    "expression": [
        10,
        20,
        15,
        30,
        20,
        40
    ]
})
```

计算：

1. 每个 gene 的平均 expression
2. 每个 gene 的最大 expression
3. 每个 gene 有多少 observations

#### 答案

```python
expr = pd.DataFrame({
    "sample": ["S1", "S1", "S2", "S2", "S3", "S3"],
    "gene": ["TP53", "EGFR", "TP53", "EGFR", "TP53", "EGFR"],
    "expression": [10, 20, 15, 30, 20, 40]
})
```

1. 每个 gene 的平均 expression

```python
expr.groupby("gene")["expression"].mean()
```

输出：

```text
gene
EGFR    30.0
TP53    15.0
Name: expression, dtype: float64
```

```python
gene_avgexp = (
    expr
    .groupby("gene",as_index=False)
    ["expression"]
    .mean()
)
gene_avgexp
```

输出：

```text
   gene  expression
0  EGFR        30.0
1  TP53        15.0
```

2. 每个 gene 的最大 expression

```python
expr.groupby("gene",as_index=False)["expression"].max()
```

输出：

```text
   gene  expression
0  EGFR          40
1  TP53          20
```

3. 每个 gene 有多少 observations

```python
expr.groupby("gene")["expression"].count()
```

输出：

```text
gene
EGFR    3
TP53    3
Name: expression, dtype: int64
```

也可以一次完成

```python
(
    expr
    .groupby("gene")["expression"]
    .agg(["mean", "max", "count"])
)
```

输出：

```text
      mean  max  count
gene                  
EGFR  30.0   40      3
TP53  15.0   20      3
```


---

### 练习 8｜`merge`

```python
expression = pd.DataFrame({
    "gene": [
        "TP53",
        "EGFR",
        "KRAS"
    ],
    "expression": [
        10,
        20,
        30
    ]
})
```

和：

```python
annotation = pd.DataFrame({
    "gene": [
        "TP53",
        "EGFR",
        "MYC"
    ],
    "chrom": [
        "chr17",
        "chr7",
        "chr8"
    ]
})
```

分别做：

1. inner join
2. left join

#### 答案

```python
expression = pd.DataFrame({
    "gene": ["TP53", "EGFR", "KRAS"],
    "expression": [10, 20, 30]
})

annotation = pd.DataFrame({
    "gene": ["TP53", "EGFR", "MYC"],
    "chrom": ["chr17","chr7", "chr8"]
})
```

1. inner join

```python
expression.merge(
    annotation,
    on="gene",
    how="inner"
)
```

输出：

```text
   gene  expression  chrom
0  TP53          10  chr17
1  EGFR          20   chr7
```

2. left join

```python
expression.merge(
    annotation,
    on="gene",
    how="left"
)
```

输出：

```text
   gene  expression  chrom
0  TP53          10  chr17
1  EGFR          20   chr7
2  KRAS          30    NaN
```


---

### 练习 9｜为什么 merge 后 rows 变多？

给定：

```python
genes = pd.DataFrame({
    "gene": [
        "TP53",
        "EGFR"
    ]
})
```

以及：

```python
transcripts = pd.DataFrame({
    "gene": [
        "TP53",
        "TP53",
        "EGFR"
    ],
    "transcript": [
        "T1",
        "T2",
        "T3"
    ]
})
```

预测：

```python
genes.merge(
    transcripts,
    on="gene"
)
```

输出：

```text
   gene transcript
0  TP53         T1
1  TP53         T2
2  EGFR         T3
```

有几行？

#### 答案


结果：

```text
gene   transcript

TP53   T1
TP53   T2
EGFR   T3
```

一共：

```text
3 rows
```

原因是 TP53 在：

```text
genes
```

中出现一次，但在：

```text
transcripts
```

中匹配两次。

所以：

```text
one gene
↓
multiple transcripts
```

发生：

```text
one-to-many join
```

这一行为是正确的，不是 Pandas 重复了数据。

这就是为什么做 annotation merge 时，必须首先理解：

```text
gene
transcript
variant
sample
```

之间真正的关系。

---


### 练习 10｜综合 genomics table

给定：

```python
expr = pd.DataFrame({
    "sample": [
        "S1",
        "S1",
        "S2",
        "S2",
        "S3",
        "S3"
    ],
    "gene": [
        "TP53",
        "EGFR",
        "TP53",
        "EGFR",
        "TP53",
        "EGFR"
    ],
    "expression": [
        5,
        20,
        15,
        30,
        25,
        40
    ]
})
```

以及：

```python
annotation = pd.DataFrame({
    "gene": [
        "TP53",
        "EGFR"
    ],
    "chrom": [
        "chr17",
        "chr7"
    ]
})
```

完成：

```text
1. 去掉 expression < 10

2. 计算每个 gene 的平均 expression

3. 将 annotation 加入结果
```

#### 答案

```python
expr = pd.DataFrame({
    "sample": ["S1", "S1", "S2", "S2", "S3", "S3"],
    "gene": ["TP53", "EGFR", "TP53", "EGFR", "TP53", "EGFR"],
    "expression": [5, 20, 15, 30, 25, 40]
})

annotation = pd.DataFrame({
    "gene": ["TP53", "EGFR"],
    "chrom": ["chr17", "chr7"]
})
```

1. 去掉 expression < 10

```python
filtered = expr[expr["expression"] >= 10]
filtered
```

输出：

```text
  sample  gene  expression
1     S1  EGFR          20
2     S2  TP53          15
3     S2  EGFR          30
4     S3  TP53          25
5     S3  EGFR          40
```

2. 计算每个 gene 的平均 expression

```python
gene_avexp = filtered.groupby("gene",as_index=False)["expression"].mean()
gene_avexp
```

输出：

```text
   gene  expression
0  EGFR        30.0
1  TP53        20.0
```

3. 将 annotation 加入结果

```python
gene_avexp.merge(
    annotation, on="gene",how="left"
)
```

输出：

```text
   gene  expression  chrom
0  EGFR        30.0   chr7
1  TP53        20.0  chr17
```

这一题已经包含：

```text
boolean filtering
↓
groupby
↓
aggregation
↓
merge
```

它基本就是 Pandas 最经典的一条科研分析 workflow。

---

---

# 第 19 章　Sequence Algorithms：从 DNA 字符串到生物信息学算法

## 19.1 序列首先是字符串，但不能只把它当普通字符串

假设：

```python
seq = "ATGCGTAC"
```

对于 Python：

```text
A T G C G T A C
```

只是 8 个字符。

但对于我们：

```text
DNA alphabet
orientation
strand
frame
codon
ambiguity
```

都有生物学含义。

所以真正写 sequence function 时，第一步通常不是立刻计算，而是先明确：

```text
输入允许什么？
输出是什么？
边界条件是什么？
```

---

### 1.1 序列标准化

实际数据可能出现：

```python
seq = "atgcgtac"
```

也可能：

```python
seq = "ATGCGTAC\n"
```

甚至：

```python
seq = " ATGCGTAC "
```

因此一个简单的标准化 function 可以写成：

```python
def normalize_dna(seq):
    return seq.strip().upper()
```

例如：

```python
seq = normalize_dna("atgcgtac\n")
print(seq)
```

输出：

```text
ATGCGTAC
```

得到：

```text
ATGCGTAC
```

这一步看起来很简单，但科研脚本里很重要。

因为：

```python
seq.count("G")
```

输出：

```text
2
```

不会把：

```text
g
```

算成：

```text
G
```

---

## 19.2 1.2 验证 nucleotide alphabet

如果我们只允许标准 DNA：

```text
A C G T
```

可以：

```python
def validate_dna(seq):
    allowed = {
        "A", "C", "G", "T"
    }

    return set(seq) <= allowed
```

例如：

```python
validate_dna("ATGCGT")
```

输出：

```text
True
```

得到：

```python
True
```

而：

```python
validate_dna("ATGCNT")
```

输出：

```text
False
```

得到：

```python
False
```

这里：

```python
set(seq)
```

输出：

```text
{'G', 'A', 'C', 'T'}
```

可能得到：

```python
{"A", "T", "G", "C"}
```

输出：

```text
{'G', 'A', 'C', 'T'}
```

然后：

```python
set(seq) <= allowed
```

问的是：

> `seq` 中出现的所有字符，是不是都属于允许集合？

这正好把 第 5 章 的 `set` 用到了真正的 sequence validation。

---

#### 现实数据中的 `N`

真实 sequencing data 很常见：

```text
N
```

表示：

```text
unknown / ambiguous base
```

所以有时我们允许：

```python
allowed = {
    "A",
    "C",
    "G",
    "T",
    "N"
}
```

这说明一个非常重要的科研编程原则：

> **所谓“合法输入”不是 Python 决定的，而是你的 biological problem 决定的。**

---

## 19.3 1.3 Reverse complement

这是最基本的 DNA algorithm 之一。

DNA complement：

```text
A ↔ T
C ↔ G
```

所以：

```text
5'-ATGCCG-3'
```

它的 complementary strand 是：

```text
3'-TACGGC-5'
```

但是我们通常仍然按照：

```text
5' → 3'
```

方向写序列。

因此 reverse complement 是：

```text
CGGCAT
```

算法其实有两个步骤：

```text
complement
↓
reverse
```

可以使用 dictionary：

```python
def reverse_complement(seq):

    complement = {
        "A" : "T",
        "T" : "A",
        "C" : "G",
        "G" : "C",
    }

    return "".join(
        complement[base]
        for base in reversed(seq)
    )
    # reversed返回一个反向迭代器，空间复杂度O(1)，适合大序列或流式处理。
    # seq[::-1]切片操作，立即创建完整反转副本，空间复杂度O(n)，隐含内存开销。
```

例如：

```python
reverse_complement("ATGCCG")
```

输出：

```text
'CGGCAT'
```

得到：

```text
CGGCAT
```

---

这里：

```python
reversed(seq)
```

输出：

```text
<reversed object at 0x000002375DEDEAD0>
```

会按照：

```text
G C C G T A
```

遍历。

然后：

```python
complement[base]
```

转换：

```text
G → C
C → G
C → G
G → C
T → A
A → T
```

最终：

```text
CGGCAT
```

---

#### 如果允许 `N`

只需要扩展：

```python
complement = {
    "A": "T",
    "T": "A",
    "C": "G",
    "G": "C",
    "N": "N"
}
```

这比在 function 里面写大量：

```python
if base == ...
```

自然得多。

这里 dictionary 实际上就是：

> **一个 nucleotide mapping table。**

---

## 19.4 Sequence composition：从 nucleotide count 到 GC content

我们以前其实已经写过：

```python
seq.count("G")
```

输出：

```text
2
```

但现在把它正式看作一个 algorithm。

---

### 2.1 Nucleotide counting

最直接：

```python
def nucleotide_counts(seq):
    return {
        "A": seq.count("A"),
        "C": seq.count("C"),
        "G": seq.count("G"),
        "T": seq.count("T")
    }
```

例如：

```python
seq = "AAGCGTT"

nucleotide_counts(seq)
```

输出：

```text
{'A': 2, 'C': 1, 'G': 2, 'T': 2}
```

得到：

```python
{
    "A": 2,
    "C": 1,
    "G": 2,
    "T": 2
}
```

输出：

```text
{'A': 2, 'C': 1, 'G': 2, 'T': 2}
```

但是 第 14 章 已经学习：

```python
Counter
```

所以更自然的是：

```python
from collections import Counter

def nucleotide_counts(seq):
    return Counter(seq)
```

```python
seq = "AAGCGTT"

nucleotide_counts(seq)
```

输出：

```text
Counter({'A': 2, 'G': 2, 'T': 2, 'C': 1})
```


得到：

```python
Counter({
    "A": 2,
    "G": 2,
    "T": 2,
    "C": 1
})
```

输出：

```text
Counter({'A': 2, 'G': 2, 'T': 2, 'C': 1})
```

---

### 2.2 GC content

最基本定义：

```text
G + C
-----
总长度
```

所以：

```python
def gc_content(seq):
    if len(seq) == 0:
        raise ValueError("Sequence is empty")

    gc = seq.count("G") + seq.count("C")

    return gc / len(seq)
```

例如：

```python
gc_content("ATGC")
```

输出：

```text
0.5
```


得到：

```text
0.5
```

也就是：

```text
50%
```

如果希望返回百分比：

```python
def gc_content(seq, percentage = True):
    if len(seq) == 0:
        raise ValueError("Sequence is empty")

    gc = seq.count("G") + seq.count("C")

    if percentage:
        gc = gc * 100

    return gc / len(seq)
```


---

## 19.5 2.3 `N` 到底应不应该进入 denominator？

这是一个很好的例子：

```python
seq = "AGCNNN"
```

如果直接：

```text
GC / total length
```

那么：

```text
2 / 6
```

而如果只统计已确定 nucleotide：

```text
A C G T
```

那么 denominator 是：

```text
3
```

结果变成：

```text
2 / 3
```

这两个结果差异很大。

因此实际 function 最好明确规则。

例如：

```python
def gc_content(seq):
    seq = seq.upper()

    valid = [
        base
        for base in seq
        if base in "ATGC"
    ]

    if len(valid) == 0:
        raise ValueError("No valid A/C/G/T bases")

    gc = valid.count("G") + valid.count("C")

    return gc / len(valid)
```

但现在：

```text
valid
```

是一个 list。

我们也可以直接遍历 sequence：

```python
def gc_content(seq):
    gc=0
    valid=0

    for base in seq.upper():
        if base in "ATCG":
            valid += 1

            if base in "GC":
                gc += 1

        if valid == 0:
            raise ValueError("No valid bases")

    return gc / valid
```

这段代码更能体现 algorithm：

```text
读取一个 base
↓
是不是 A/C/G/T？
↓
valid += 1
↓
是不是 G/C？
↓
gc += 1
```

---

#### 一个重要习惯

以后不要只写：

```python
def gc_content(seq):
    ...
```

还应该能回答：

```text
lowercase 怎么处理？

N 怎么处理？

empty sequence 怎么处理？

结果返回 0–1 还是 0–100？
```

这就是从：

```text
“代码能运行”
```

进入：

```text
“科研 function 定义明确”
```

的区别。

---

## 19.6 Motif searching 与 Hamming distance

这两个 algorithm 很适合建立：

```text
position
window
comparison
```

思维。

---

### 3.1 最简单的 motif searching

假设：

```python
seq = "ATGCGATGAC"
motif = "ATG"
```

我们想找到所有：

```text
ATG
```

的位置。

---

Python string 自带：

```python
seq = "ATGCGATGAC"
motif = "ATG"

seq.find(motif)
```

输出：

```text
0
```

得到：

```text
0
```

因为第一个 `ATG` 从 index 0 开始。

但是如果要找：

> 所有 occurrence

自己写算法更有教学价值。

---

### 3.2 Sliding window

motif 长度：

```python
m = len(motif)
```

然后从：

```text
position 0
```

开始检查：

```python
seq[i:i + m]
```

代码：

```python
def find_motif(seq, motif):
    positions = []

    m = len(motif)

    for i in range(len(seq) - m + 1):
        window = seq[i:i+m]

        if window == motif:
            positions.append(i)

    return positions
```

例如：

```python
find_motif(
    "ATGCGATGAC",
    "ATG"
)
```

输出：

```text
[0, 5]
```

得到：

```text
[0, 5]
```

这里最重要的是：

```python
range(
    len(seq) - len(motif) + 1
)
```

输出：

```text
range(0, 8)
```

如果：

```text
sequence length = n
motif length    = m
```

最后合法起点：

```text
n - m
```

所以 Python 的 range stop 是：

```text
n - m + 1
```

这和 第 6–7 章 中 k-mer sliding window 是同一个数学结构。

### 3.3 Overlapping motif

假设：

```python
seq = "AAAAA"
motif = "AAA"
```

可能的窗口：

```text
position 0 → AAA
position 1 → AAA
position 2 → AAA
```

所以：

```python
find_motif(
    "AAAAA",
    "AAA"
)
```

输出：

```text
[0, 1, 2]
```

应该得到：

```text
[0, 1, 2]
```

这说明：

>motif occurrence 可以 overlap。

这是为什么简单连续调用某些 string search 方法时，要特别注意它是否保留 overlapping match。

### 3.4 Python coordinates 和 biological coordinates

我们目前返回：

```python
[0, 5]
```

这是：

```text
0-based Python indexing
```

但是很多生物信息学格式可能使用：

```text
1-based coordinates
```

或者：

```text
0-based half-open interval
```

所以如果题目要求 1-based position：

```python
positions_1based = [
    i + 1
    for i in positions
]
```

得到：

```python
[1, 6]
```

> **坐标系统一定必须明确。**

这是生物信息学中非常常见，而且非常危险的一类 off-by-one error。

以后 BED、GFF/GTF、VCF 都会再次遇到。

---

## 19.7 3.5 Hamming distance

对于两条**等长序列**：

```text
seq1
seq2
```

Hamming distance 定义为：

> 对应位置上不同字符的数量。

例如：

```text
GAGCCT
CATCGT
```

逐位：

```text
G vs C → different
A vs A → same
G vs T → different
C vs C → same
C vs G → different
T vs T → same
```

所以：

```text
Hamming distance = 3
```

---

最清晰的 Python：

```python
def hamming_distance(seq1, seq2):
    if len(seq1) != len(seq2):
        raise ValueError("Sequences must have equal length")

    distance = 0

    for a,b in zip(seq1, seq2):
        if a != b:
            distance += 1

    return distance
```

这里：

```python
zip(seq1, seq2)
```

正好把同一 position 的两个 nucleotide 放在一起。

---

可以进一步写成：

```python
def hamming_distance(seq1, seq2):
    if len(seq1) != len(seq2):
        raise ValueError("Sequences must have equal length")

    return sum(
        a != b
        for a, b in zip(seq1, seq2)
    )
```

为什么可以？

因为：

```python
a != b
```

产生：

```text
True / False
```

而在数值上下文：

```text
True  → 1
False → 0
```

所以：

```python
sum(...)
```

就是 mismatch 数量。

---

#### Hamming distance 不是 edit distance

这一点要明确。

Hamming：

```text
只能比较等长 sequence
只统计 substitution-like mismatch
```

如果：

```text
ATGC
ATGGC
```

长度不同，就不能直接使用 Hamming distance。

因为这涉及：

```text
insertion / deletion
```

那属于更一般的：

```text
edit distance
alignment
dynamic programming
```

问题。

后续算法中会遇到，但这里不要把两者混淆。

---

## 19.8 DNA → Protein：Translation 是一个 frame-dependent algorithm

现在进入这一章非常重要的一部分。

DNA sequence：

```text
ATGGCC...
```

不是简单地：

```text
每三个字符随便翻译
```

因为 translation 依赖：

```text
strand
reading frame
codon
stop codon
```

---

### 4.1 Codon

DNA：

```text
ATGGCCATT
```

从 frame 0 开始：

```text
ATG GCC ATT
```

也就是每：

```text
3 nucleotides
```

形成一个 codon。

因此 sliding step 不再是：

```python
1
```

而是：

```python
3
```

可以：

```python
for i in range(0, len(seq)-2, 3):
    codon = seq[i:i+3]
```

这里：

```text
start = 0
step  = 3
```

---

### 4.2 Codon table

为了教学，我们自己建立 codon dictionary。

这里只展示完整 standard genetic code：

```python
CODON_TABLE = {
    "TTT": "F", "TTC": "F",
    "TTA": "L", "TTG": "L",

    "TCT": "S", "TCC": "S",
    "TCA": "S", "TCG": "S",

    "TAT": "Y", "TAC": "Y",
    "TAA": "*", "TAG": "*",

    "TGT": "C", "TGC": "C",
    "TGA": "*", "TGG": "W",

    "CTT": "L", "CTC": "L",
    "CTA": "L", "CTG": "L",

    "CCT": "P", "CCC": "P",
    "CCA": "P", "CCG": "P",

    "CAT": "H", "CAC": "H",
    "CAA": "Q", "CAG": "Q",

    "CGT": "R", "CGC": "R",
    "CGA": "R", "CGG": "R",

    "ATT": "I", "ATC": "I",
    "ATA": "I", "ATG": "M",

    "ACT": "T", "ACC": "T",
    "ACA": "T", "ACG": "T",

    "AAT": "N", "AAC": "N",
    "AAA": "K", "AAG": "K",

    "AGT": "S", "AGC": "S",
    "AGA": "R", "AGG": "R",

    "GTT": "V", "GTC": "V",
    "GTA": "V", "GTG": "V",

    "GCT": "A", "GCC": "A",
    "GCA": "A", "GCG": "A",

    "GAT": "D", "GAC": "D",
    "GAA": "E", "GAG": "E",

    "GGT": "G", "GGC": "G",
    "GGA": "G", "GGG": "G"
}
```

这里：

```text
*
```

表示：

```text
stop codon
```

---

### 4.3 Translation function

最基本版本：

```python
def translate_dna(seq):
    protein = []

    for i in range(0, len(seq)-2, 3):
        codon = seq[i:i+3]

        amino_acid = CODON_TABLE[codon]

        protein.append(amino_acid)

    return "".join(protein)
```

例如：

```python
translate_dna(
    "ATGGCCATT"
)
```

输出：

```text
'MAI'
```

得到：

```text
MAI
```

因为：

```text
ATG → M
GCC → A
ATT → I
```

---

### 4.4 遇到 stop codon 时怎么办？

取决于 function 的定义。

有一种需求是：

> 遇到 stop 就停止 translation。

可以：

```python
def translate_dna(seq):
    protein = []

    for i in range(0, len(seq)-2, 3):
        codon = seq[i:i+3]

        amino_acid = CODON_TABLE[codon]

        if amino_acid == "*":
            break

        protein.append(amino_acid)

    return "".join(protein)
```

例如：

```text
ATG GCC TAA AAA
```

翻译：

```text
M A stop
```

返回：

```text
MA
```

而不是继续：

```text
MAK
```

---

但有时你可能想保留：

```text
*
```

这时就不能 `break`。

因此 novamente：

> **function 的行为必须根据 biological question 明确定义。**

---

### 4.5 Reading frame

假设：

```text
AATGGCCATT
```

frame 0：

```text
AAT GCC ATT
```

frame 1：

```text
ATG GCC ...
```

frame 2：

```text
TGG CCA ...
```

同一条 DNA：

```text
三个 frame
```

产生完全不同的 codon sequence。

可以写：

```python
def translate_frame(seq, frame):
    protein = []

    for i in range(frame, len(seq)-2, 3):
        codon = seq[i:i+3]

        protein.append(CODON_TABLE[codon])

    return "".join(protein)
```


然后：

```python
translate_frame(seq, 0)
translate_frame(seq, 1)
translate_frame(seq, 2)
```

输出：

```text
'K'
```

---

#### 为什么会有六个 reading frames？

一条双链 DNA：

```text
forward strand
reverse-complement strand
```

每条都有：

```text
3 frames
```

所以总共：

```text
3 + 3 = 6 reading frames
```

即：

```text
forward:
0
1
2

reverse complement:
0
1
2
```

这就是后面 ORF searching 的基础。

---

## 19.9 ORF：把多个基础算法真正组合起来

ORF：

```text
Open Reading Frame
```

最基础的教学定义可以先理解为：

```text
start codon
↓
连续 codons
↓
stop codon
```

典型 start：

```text
ATG
```

stop：

```text
TAA
TAG
TGA
```

---

### 5.1 最简单的单 frame ORF

假设：

```text
CCCATGAAACCCGGGTAAAC
```

从某个 frame 中看到：

```text
ATG AAA CCC GGG TAA
```

那么可以得到：

```text
MKPG
```

---

算法需要记录一个状态：

```text
现在是不是已经进入 ORF？
```

这时候我们第一次明显看到：

```text
state
```

进入 sequence algorithm。

---

可以写：

```python
def find_orfs_in_frame(seq):
    proteins = []
    in_orf = False
    current = []

    for i in range(0, len(seq) - 2, 3):
        codon = seq[i:i + 3]

        # State 1: outside an ORF
        if not in_orf:
            if codon == "ATG":
                in_orf = True
                current = ["M"]

        # State 2: inside an ORF
        else:
            amino_acid = CODON_TABLE[codon]

            if amino_acid == "*":
                proteins.append("".join(current))
                in_orf = False
                current = []
            else:
                current.append(amino_acid)

    return proteins
```

这个 function 的核心不是语法，而是：

```text
state 1:
还没有进入 ORF

遇到 ATG
↓

state 2:
正在 ORF 中

不断添加 amino acid

遇到 stop
↓

保存 protein
回到 state 1
```

这是非常重要的算法思维。

---

### 5.2 一个隐藏的问题：nested start codon

例如：

```text
ATG AAA ATG CCC TAA
```

这里第二个：

```text
ATG
```

也可能成为另一个 ORF 的起点。

上面那个简单的：

```text
in_orf
```

算法只会追踪：

```text
第一个 start
```

并不会同时保留内部 start。

如果题目要求：

> 找出所有 possible ORFs

算法就需要更加精细。

这就是为什么：

> **“ORF search”并不是一句 `find("ATG")` 就能解决的问题。**

---

### 5.3 一个更透明的 ORF algorithm

我们可以：

1. 找到每个 `ATG`
2. 从这个位置按照 codon step = 3 向后搜索
3. 找到第一个 in-frame stop
4. 翻译该 ORF

例如：

```python
STOP_CODONS = {"TAA", "TAG", "TGA"}

def translate_dna(seq):
    protein = []

    for i in range(0, len(seq)-2, 3):
        codon = seq[i:i+3]

        amino_acid = CODON_TABLE[codon]

        if amino_acid == "*":
            break

        protein.append(amino_acid)

    return "".join(protein)

def find_orfs(seq):
    proteins = []

    for start in range(len(seq) - 2):
        if seq[start:start+3] != "ATG":
            continue

        for end in range(start+3, len(seq)-2, 3):
            codon = seq[end:end+3]

            if codon in STOP_CODONS:
                coding_seq = seq[start:end]

                protein = translate_dna(coding_seq)

                proteins.append(protein)

                break

    return proteins
```

---

这里最关键的是：

```python
range(start + 3, len(seq) - 2, 3)
```

它保证：

> stop codon 必须和 start codon 在同一个 reading frame。

假如不使用 step 3：

```python
for end in range(start + 3, ...):
```

你可能会错误地把：

```text
out-of-frame TAA
```

当成 stop codon。

这在生物学上就是错误的。

---

### 5.4 两条 strand 都需要搜索

真正搜索 DNA ORF 时，还要考虑：

```python
forward = seq
reverse = reverse_complement(seq)
```

然后两边都找：

```python
forward_orfs = find_orfs(
    forward
)

reverse_orfs = find_orfs(
    reverse
)
```

最终：

```python
all_orfs = (
    forward_orfs
    +
    reverse_orfs
)
```

如果只想 unique protein：

```python
unique_orfs = set(
    all_orfs
)
```

这里一次串起了：

```text
dictionary
string
reverse complement
loop
range
function
translation
set
```

这已经是非常典型的 Rosalind-style sequence algorithm。

---

## 19.10 从算法专家角度看：这几个问题其实是一类问题

现在把这一章重新抽象一次。

---

### GC content

```text
sequence
↓
逐个 nucleotide
↓
分类 / count
↓
summary statistic
```

---

### Motif searching

```text
sequence
↓
sliding window
↓
compare pattern
↓
record positions
```

---

### Hamming distance

```text
two aligned sequences
↓
position-wise comparison
↓
count mismatches
```

---

### Translation

```text
sequence
↓
fixed-size window = 3
↓
lookup table
↓
amino acid sequence
```

---

### ORF

```text
sequence
↓
find start
↓
advance by codons
↓
maintain frame
↓
find stop
↓
translate
```

所以这些不是五个互不相关的小题。

它们背后重复出现的是：

```text
iteration
window
position
mapping
state
```

这五个词非常重要。

因为接下来 genome assembly 中：

```text
k-mer generation
k-mer counting
overlap
graph construction
Eulerian path
```

本质上仍然是在继续使用这些 algorithmic building blocks。

---

## 19.11 时间复杂度：开始建立算法意识

从 第 19 章 开始，可以慢慢开始问：

```text
这个 algorithm 需要扫描 sequence 几次？
```

假设 sequence length：

```text
n
```

---

GC counting：

```python
for base in seq:
```

大约访问每个字符一次：

```text
O(n)
```

---

Hamming distance：

```python
for a, b in zip(seq1, seq2):
```

也是：

```text
O(n)
```

---

motif sliding window：

```text
大约 n 个窗口
每个窗口比较 m 个字符
```

朴素算法大约：

```text
O(nm)
```

其中：

```text
m = motif length
```

当 motif 很短时问题不大。

但如果：

```text
genome length = billions
pattern 很长
```

就会开始考虑更高级的 string-search algorithm。

目前不需要学习 KMP 等算法，但需要开始建立一个意识：

> **代码正确只是第一步；数据规模变大以后，算法复杂度会变成实际科研问题。**

---

## 19.12 本章最重要的几个心智模型

第一：

```text
DNA sequence
```

在 Python 中首先是：

```text
string
```

但 biological meaning 决定：

```text
alphabet
strand
frame
coordinates
```

---

第二：

很多 sequence algorithm 都是：

```text
for position
↓
取一个 window
↓
检查 biological rule
```

---

第三：

坐标一定明确：

```text
Python:
0-based

某些生物学表示:
1-based
```

永远不要模糊处理。

---

第四：

translation 必须理解：

```text
codon
frame
stop codon
```

而不是只背一个 translation function。

---

第五：

ORF 本质是一个：

```text
start
+
frame
+
stop
+
state
```

问题。

---

第六：

以后看到 sequence problem，先不要立刻写代码。

先问：

```text
输入是什么？

输出是什么？

我要遍历 nucleotide、
position 还是 window？

window size 是多少？

step 是多少？

需要记录 state 吗？

需要考虑 reverse complement 吗？

坐标系统是什么？

ambiguous base 怎么处理？
```

这套问题比记任何 Python method 都重要。

---

## 练习

建议先自己写，再看答案。

---

### 练习 1｜Reverse complement

写 function：

```python
reverse_complement(seq)
```

输出：

```text
'TTTTT'
```

要求：

```text
A ↔ T
C ↔ G
N → N
```

计算：

```text
ATGCNTA
```

的 reverse complement。

#### 答案

```python
def reverse_complement(seq):
    complement = {
        "A": "T",
        "T": "A",
        "G": "C",
        "C": "G",
        "N": "N"
    }

    return "".join(
        complement[base]
        for base in reversed(seq.upper())
    )


reverse_complement("ATGCNTA")
```

输出：

```text
'TANGCAT'
```


---

### 练习 2｜GC content

给定：

```text
AAGCGCNNNT
```

分别计算：

1. 把 `N` 计入 denominator
2. 忽略 `N`

#### 答案

```python
def gc_content(seq, ambiguous_N=True):
    if len(seq) == 0:
        raise ValueError("Sequence is empty")

    if ambiguous_N:
        gc = seq.count("G") + seq.count("C")
        gc_content = gc / len(seq)

    else:

        valid = 0
        gc = 0

        for base in seq:
            if base in "ATGC":
                valid += 1

                if base in "GC":
                    gc +=1

        gc_content = gc / valid

    return gc_content


print(gc_content("AAGCGCNNNT",ambiguous_N=True))
print(gc_content("AAGCGCNNNT",ambiguous_N=False))

```

输出：

```text
0.4
0.5714285714285714
```


序列：

```text
A A G C G C N N N T
```

总长度：

```text
10
```

GC：

```text
G = 2
C = 2

GC = 4
```

如果 N 计入 denominator：

```text
4 / 10
=
0.4
```

即：

```text
40%
```

如果忽略 N：

```text
valid A/C/G/T = 7
```

所以：

```text
4 / 7
≈
0.5714
```

即：

```text
57.14%
```

这很好地说明：

> GC content 的 denominator 必须明确。

---

### 练习 3｜Motif positions

给定：

```python
seq = "ATATAT"
motif = "ATA"
```

寻找所有 0-based positions。

#### 答案

```python
seq = "ATATAT"
motif = "ATA"

def find_motif(seq, motif):

    position = []

    for i in range(len(seq) - len(motif) + 1):
        if seq[i:i+len(motif)] == motif:
            position.append(i)

    return position

find_motif(seq, motif)
```

输出：

```text
[0, 2]
```

如果题目要求 1-based：

```python
[
    i + 1
    for i in find_motif(
        seq,
        motif
    )
]
```

输出：

```text
[1, 3]
```

得到：

```python
[1, 3]
```

---

### 练习 4｜Hamming distance

计算：

```text
GAGCCTACTAACGGGAT
CATCGTAATGACGGCCT
```

的 Hamming distance。

#### 答案

```python
def hamming_distance(seq1, seq2):
    if len(seq1) != len(seq2):
        raise ValueError("Sequence length is not equal")

    return sum(
        a!=b
        for a, b in zip(seq1, seq2)
    )

hamming_distance("GAGCCTACTAACGGGAT","CATCGTAATGACGGCCT")
```

输出：

```text
7
```


---

### 练习 5｜Codon generation

给：

```python
seq = "ATGGCCATTGTA"
```

把 frame 0 的 codons 生成为：

```python
[
    "ATG",
    "GCC",
    "ATT",
    "GTA"
]
```

输出：

```text
['ATG', 'GCC', 'ATT', 'GTA']
```

#### 答案

```python
seq = "ATGGCCATTGTA"

[
    seq[i:i+3]
    for i in range(0, len(seq)-2, 3)
]
```

输出：

```text
['ATG', 'GCC', 'ATT', 'GTA']
```


---

### 练习 6｜三个 reading frames

给定：

```python
seq = "AATGGCCATT"
```

生成 forward strand 上三个 frame 的 codons。

#### 答案

```python
seq = "AATGGCCATT"

for frame in range(3):

    print(f"frame: {frame}")

    codons = [
        seq[i:i+3]
        for i in range(frame, len(seq)-2, 3)
    ]

    print(f"codons: {codons}")
```

输出：

```text
frame: 0
codons: ['AAT', 'GGC', 'CAT']
frame: 1
codons: ['ATG', 'GCC', 'ATT']
frame: 2
codons: ['TGG', 'CCA']
```


---

### 练习 7｜Translation

使用 codon table 翻译：

```text
ATGGCCATTTAA
```

并在 stop codon 处停止。

### 答案

```python
def translate_dna(seq):

    if len(seq) == 0:
        raise ValueError("Sequence is empty")

    protein = []

    for i in range(0, len(seq)-2, 3):
        codon = seq[i:i+3]

        amino_acid = CODON_TABLE[codon]

        if amino_acid == "*":
            break

        protein.append(amino_acid)

    return "".join(protein)

translate_dna("ATGGCCATTTAA")
```

输出：

```text
'MAI'
```

---

### 练习 8｜找单个 ORF

给定：

```text
CCCATGAAACCCTAGGG
```

找出：

```text
ATG
↓
同 frame stop
```

对应的 protein。

#### 答案

```python
STOP_CODONS = {"TAA", "TAG", "TGA"}

def find_orfs(seq):
    protein = []

    for start in range(len(seq)-2):
        if seq[start:start+3] != "ATG":
            continue

        for end in range(start+3, len(seq)-2, 3):
            codon = seq[end:end+3]

            if codon in STOP_CODONS:
                coding_seq = seq[start:end]

                for i in range(0, len(coding_seq)-2, 3):
                    codon = coding_seq[i:i+3]

                    amino_acid = CODON_TABLE[codon]

                    if amino_acid =="":
                        break

                    protein.append(amino_acid)

    return "".join(protein)


find_orfs("CCCATGAAACCCTAGGG")
```

输出：

```text
'MKP'
```

---

### 练习 9｜为什么这个 stop codon 不能使用？

给：

```text
ATG AAA CTA AGG
```

字符串中虽然可以看到：

```text
TAA
```

但它是否一定能终止这个 `ATG` 开始的 ORF？

#### 答案


不能。

必须按照 start codon 的 reading frame：

```text
ATG | AAA | CTA | AGG
```

读取。

在这个 frame 中没有：

```text
TAA
TAG
TGA
```

所以即使字符序列跨 codon boundary 时出现：

```text
TAA
```

它也不是：

```text
in-frame stop codon
```

这就是 ORF algorithm 为什么必须：

```python
step = 3
```

而不能简单：

```python
seq.find("TAA")
```

输出：

```text
-1
```

---


### 练习 10｜综合题：FASTA sequence summary

假设我们已经从 第 10–12 章 得到：

```python
records = {
    "seq1": "ATGCGCGTAA",
    "seq2": "AATATATGC",
    "seq3": "GGGCNNNTTT"
}
```

要求对每条 sequence 输出：

```text
sequence ID
length
GC content
reverse complement
```

GC calculation 忽略 `N`。

### 答案

```python
def gc_content(seq):
    if len(seq) == 0:
        raise ValueError("Sequence is empty")

    valid = 0
    gc = 0

    for base in seq.upper():
        if base in "ATGC":
            valid += 1

            if base in "GC":
                gc += 1

    if valid == 0:
        return None

    return gc / valid

def reverse_complement(seq):
    if len(seq) == 0:
        raise ValueError("Sequence is empty")

    complement = {
        "A": "T",
        "T": "A",
        "C": "G",
        "G": "C",
        "N": "N",
    }

    return "".join(
        complement[base]
        for base in reversed(seq.upper())
    )


records = {
    "seq1": "ATGCGCGTAA",
    "seq2": "AATATATGC",
    "seq3": "GGGCNNNTTT"
}

for seq_id, seq in records.items():
        print(
            f"{seq_id}\t"
            f"{len(seq)}\t"
            f"{gc_content(seq)}\t"
            f"{reverse_complement(seq)}\n"
        )
```

输出：

```text
seq1	10	0.5	TTACGCGCAT

seq2	9	0.2222222222222222	GCATATATT

seq3	10	0.5714285714285714	AAANNNGCCC
```

这里已经把前面的课程完整连接起来：

```text
dictionary
↓
for loop
↓
function
↓
sequence algorithm
↓
summary
```

---

### 练习 11｜综合算法：寻找六个 reading frames 中的 ORF

要求：

```text
forward strand
+
reverse complement
```

都搜索 ORF，并返回 unique proteins。

#### 答案

```python
def translate_dna(seq):

    if len(seq) == 0:
        raise ValueError("Sequence is empty")

    protein = []

    for i in range(0, len(seq)-2, 3):
        codon = seq[i:i+3]

        amino_acid = CODON_TABLE[codon]

        if amino_acid == "*":
            break

        protein.append(amino_acid)

    return "".join(protein)

def reverse_complement(seq):
    if len(seq) == 0:
        raise ValueError("Sequence is empty")

    complement = {
        "A": "T",
        "T": "A",
        "C": "G",
        "G": "C",
        "N": "N",
    }

    return "".join(
        complement[base]
        for base in reversed(seq.upper())
    )

def find_orfs_on_strand(seq):
    proteins = []

    for frame in range(3):

        for start in range(frame, len(seq)-2, 3):
            if seq[start:start+3] != "ATG":
                continue

            for end in range(start, len(seq)-2, 3):
                codon = seq[end:end+3]

                if codon in STOP_CODONS:
                    coding_seq = seq[start:end]

                    proteins.append(
                        translate_dna(
                            coding_seq
                        )
                    )

                    break

    return proteins

def find_orfs_all(seq):

    seq = seq.upper()

    reverse = reverse_complement(seq)

    proteins = find_orfs_on_strand(seq) + find_orfs_on_strand(reverse)

    return set(proteins)


#translate_dna("CCCATGAAACCCTAGGG")
find_orfs_all("CCCATGAAACCCTAGGGATGCCCAAATAGGG")
#find_orfs_on_strand("CCCATGAAACCCTAGGG")
```

输出：

```text
{'MPK', 'MKP'}
```

这已经是一段真正有生物信息学意义的小程序。

它完成：

```text
DNA
↓
forward / reverse complement
↓
3 reading frames each
↓
start codon
↓
in-frame stop
↓
translation
↓
unique protein sequences
```

也就是：

```text
6-frame ORF search
```

---

# 第 20 章　k-mer：从序列切片到组装的基本数据单位

这一章把 DNA sequence 拆成一种更小的数据单位：长度为 `k` 的 substring，也就是 k-mer。我们从最朴素的 sliding window 出发，依次走过 generating、counting、frequency spectrum、canonical form 与 `k` 的选择，最后看清一个 k-mer 如何自然变成一个 graph edge。走完这一章，你会拥有一条从 sequence 到 de Bruijn graph 的完整数据链路。

第 19 章我们已经开始把 DNA sequence 当作一个真正的算法对象。例如 motif searching 里的 `seq[i:i + m]`，本质上是在做：

```text
sequence
↓
sliding window
↓
比较每一个 window
```

而 k-mer 的第一步几乎完全一样。假设 `seq = "ATGCGT"`、`k = 3`，我们依次取长度为 3 的窗口：

```text
ATGCGT
^^^
ATG

ATGCGT
 ^^^
 TGC

ATGCGT
  ^^^
  GCG

ATGCGT
   ^^^
   CGT
```

最终得到 `["ATG", "TGC", "GCG", "CGT"]`。每一个长度为 `k` 的 substring 就是一个 k-mer：`k = 3` 是 3-mer，`k = 21` 是 21-mer，`k = 31` 是 31-mer。

k-mer 在 genomics 中非常重要，因为它把一条很长的 sequence 拆成大量固定长度的小片段，然后很多问题就可以转化为：

```text
哪些 k-mer 出现过？
↓
每个 k-mer 出现多少次？
↓
哪些 k-mer 彼此连接？
↓
能不能根据这些局部关系重建原 sequence？
```

这正是 genome assembly 的核心思路之一。本章最重要的目标不是“会写一个 k-mer function”，而是理解下面这条链为什么能够成立：

```text
sequence
↓
k-mer
↓
count
↓
frequency
↓
prefix / suffix
↓
graph
```

> 本章原始 notebook：[lesson15.ipynb](/GenomicPythonStudyBook/notebooks/lesson15.ipynb)（可下载，对照运行）

## 20.1 k-mer generation：把 sequence 变成滑动窗口

![图 5 k-mer 滑动窗口：n=6、k=3 时得到 4 个窗口](public/figures/fig05.svg)


### k-mer 的数量为什么是 `n - k + 1`

假设 `seq = "ATGCGT"`、`k = 3`。合法的 window start positions 是 0、1、2、3，一共 4 个，即 `6 - 3 + 1 = 4`；一般来说，一条长度为 `n` 的 sequence 只要 `k <= n`，就能产生 `n - k + 1` 个 k-mer。

为什么最后一个 start position 是 `n - k`？因为最后一个 window 是 `seq[n-k:n]`，刚好取到 sequence 末尾；而 Python 中 `range(n - k + 1)` 会产生 0、1、…、n-k，刚好覆盖全部合法窗口。

### 用普通 `for` 生成 k-mer

**最直接的方法是遍历所有合法的 window start position，并进行 slicing。**

```python
def generate_kmers(seq, k):
    kmers = []

    for i in range(len(seq) - k + 1):
        kmer = seq[i:i + k]

        kmers.append(kmer)

    return kmers
```

例如：

```python
generate_kmers("ATGCGT", 3)
```

```text
['ATG', 'TGC', 'GCG', 'CGT']
```

这段代码完整表达了算法：`i` 是 window start，`seq[i:i+k]` 取一个 k-mer，再 `append`。第 7 章之后也可以写成 comprehension：

```python
def generate_kmers(seq, k):
    return [
        seq[i:i+k]
        for i in range(len(seq) - k + 1)
    ]
```

两种都正确，不要形成“comprehension > 普通 for”的判断。真正的问题是：哪一种更清楚地表达当前算法？对于简单滑动窗口，`[seq[i:i + k] for i in ...]` 确实非常自然。

### 输入边界条件必须定义

现在考虑 `generate_kmers("ATGC", 0)`：`k = 0` 在 biological meaning 上没有意义，所以应该写成 `if k <= 0: raise ValueError("k must be positive")`。

再考虑 `generate_kmers("ATGC", 10)`。sequence 长度只有 4，`range(len(seq) - k + 1)` 会变成类似 `range(-5)`，最终自然产生 `[]`，技术上没有报错。但 function 应该返回空 list，还是主动报错？两种设计都可以。如果把 `k > sequence length` 视为一个合法但没有 k-mer 的情况：

```python
def generate_kmers(seq, k):
    if k <= 0:
        raise ValueError("k must be positive")

    return [
        seq[i:i + k]
        for i in range(len(seq) - k + 1)
    ]
```

就可以让它返回 `[]`。如果认为这种情况本身意味着参数设置错误，也可以写成 `if k > len(seq): raise ValueError("k cannot exceed sequence length")`。这再次体现第 19 章的一个原则：边界行为应该由你的分析定义明确，而不是“碰巧 Python 没报错就算了”。

### k-mer 是否允许跨越 ambiguous bases？

例如 `seq = "ATGCNTA"`、`k = 3`，会产生 `ATG`、`TGC`、`GCN`、`CNT`、`NTA`。其中 GCN、CNT、NTA 含有 `N`，是否保留同样取决于任务；如果要过滤：

```python
def generate_kmers(seq, k):
    if k <= 0:
        raise ValueError("k must be positive")

    return [
        seq[i:i+k]
        for i in range(len(seq) - k + 1)
        if "N" not in seq[i:i+k]
    ]
```

那么得到 `["ATG", "TGC"]`。这里我们重复写了 `seq[i:i + k]` 两次，简单代码尚可接受；如果处理逻辑越来越复杂，普通 `for` 反而更清楚：

```python
def generate_kmers(seq, k):
    kmers = []

    for i in range(len(seq) - k + 1):
        kmer = seq[i:i + k]

        if "N" in kmer:
            continue

        kmers.append(kmer)

    return kmers
```

所以再次提醒：Pythonic 不等于“全部压缩成 comprehension”。

## 20.2 k-mer counting：从“有哪些”转向“出现多少次”

生成 k-mer 只是第一步。例如 `seq = "ATATAT"`、`k = 2`，所有 2-mers 是 `AT`、`TA`、`AT`、`TA`、`AT`；如果只保存 `set(...)`，得到的就是 `{"AT", "TA"}`，我们只知道哪些 k-mer 出现过，却不知道 AT 出现 3 次、TA 出现 2 次。assembly 和 sequencing data 中，**frequency 往往非常重要**，因此我们需要 counting。

### 用 dictionary 自己实现 k-mer counting

**Dictionary 可以保存 `k-mer → count`。**

```python
def kmer_counts(seq, k):
    counts = {}

    for i in range(len(seq) - k + 1):
        kmer = seq[i:i+k]

        if kmer not in counts:
            counts[kmer] = 0

        counts[kmer] += 1

    return counts
```

对于：

```python
kmer_counts("ATATAT", 2)
```

```text
{'AT': 3, 'TA': 2}
```

也就是 `{"AT": 3, "TA": 2}`。整个状态变化是：`AT` 让 `counts["AT"]` 依次变成 1、2、3，`TA` 让 `counts["TA"]` 依次变成 1、2，也就是 `sequence → sliding windows → dictionary key → increment count`。

### 用 `Counter`：更直接表达“我要计数”

第 14 章已经学习过 `from collections import Counter`，它正是为“对象 → 出现次数”这种问题设计的。所以：

```python
from collections import Counter

def kmer_counts(seq, k):
    return Counter(
        seq[i:i+k]
        for i in range(len(seq) - k + 1)
    )
```

例如：

```python
kmer_counts("ATATAT", 2)
```

```text
Counter({'AT': 3, 'TA': 2})
```

这段代码形成一个漂亮的数据流：`range` 产生 start positions，slicing 逐个产生 k-mer，`Counter` 直接计数。这里特意没有先建立 `kmers = [...]` 再 `Counter(kmers)`，而是直接使用 generator expression，这样无需为了计数先额外保存所有 k-mer 到一个 list。

### `Counter`、`set` 和 `list` 回答的是三个不同的问题

假设 `seq = "ATATAT"`、`k = 2`。

#### List

`["AT", "TA", "AT", "TA", "AT"]` 回答“每一个 window 按顺序是什么”，它保留 position、duplicate 和 order。

#### Set

`{"AT", "TA"}` 回答“出现过哪些不同的 k-mer”，它保留 unique identity，但是丢掉 frequency 和 position。

#### Counter

`{"AT": 3, "TA": 2}` 回答“每个不同 k-mer 出现多少次”，它保留 identity 和 frequency，但同样没有保存原始 position。

所以 list、set、Counter 不存在谁“更高级”，它们保存的是不同的信息。这是 assembly 数据结构里非常重要的思维。

## 20.3 k-mer frequency spectrum：频率本身也是数据

![图 6 k-mer 频率谱：singleton 多为测序错误，高 count 峰多为重复序列](public/figures/fig06.svg)


假设我们从一个 genome / reads 中得到 `counts = Counter({"AAA": 10, "AAC": 3, "AAG": 3, "AAT": 1, "ACA": 1, "ACC": 1})`。这里第一层统计是 k-mer → count：`AAA → 10`、`AAC → 3`、`AAG → 3`、`AAT → 1`、…。但我们还可以问第二层问题：

> 有多少种 k-mer 出现 1 次？有多少种出现 2 次？有多少种出现 10 次？

这就叫做一个简单的 k-mer frequency spectrum。

### 从 k-mer count 得到 count frequency

**再对 `counts.values()` 做一次 `Counter`，可以统计“某个 abundance 出现了多少个 k-mer”。**

```python
frequency_spectrum = Counter(
    counts.values()
)
```

上面的例子中，`counts.values()` 相当于 `10`、`3`、`3`、`1`、`1`、`1`，所以 `Counter(counts.values())` 得到 `{1: 3, 3: 2, 10: 1}`：出现 1 次的 k-mer 有 3 种，出现 3 次的有 2 种，出现 10 次的有 1 种。注意这是 frequency of frequencies：第一层是 k-mer → count，第二层是 count → 有多少个 k-mer 拥有这个 count。

### unique k-mer 和 repeated k-mer

**Count 等于 1 的 k-mer 通常称为 singleton / unique occurrence；count > 1 则是 repeated k-mer。**

```python
unique_kmers = {
    kmer
    for kmer, count in counts.items()
    if count == 1
}
```

重复的：

```python
repeated_kmers = {
    kmer
    for kmer, count in counts.items()
    if count > 1
}
```

例如 `counts = Counter({"AAA": 10, "AAC": 3, "AAG": 3, "AAT": 1})`，那么 `unique_kmers` 是 `{"AAT"}`，而 `repeated_kmers` 是 `{"AAA", "AAC", "AAG"}`。

### 为什么 k-mer abundance 在 sequencing 中有意义？

现在开始稍微进入真实 genomics。假设一个 genome region 被很多 reads 覆盖：真正来源于 genome 的 k-mer 会随着 sequencing coverage 反复出现，而由 sequencing error 产生的错误碱基常常只出现在少数 reads 中，因此错误产生的新 k-mer 很可能 abundance 很低。

```text
真实 k-mer → count 30 / 31 / 28
错误 k-mer → count 1 / 2
```

所以很多 k-mer-based 方法会利用 k-mer abundance 区分可信 sequence signal 与 potential sequencing error。当然这只是基本直觉：真实数据还会受到 coverage variation、repeats、heterozygosity、GC bias、sequencing technology、genome ploidy 等影响，因此不能简单认为 `count = 1` 一定是错误。但你应该开始建立一个很重要的 genomics 思维：**k-mer count 不只是一个编程结果，它包含 sequencing / genome structure 信息。**

### `most_common()`

**`Counter.most_common()` 用来按 frequency 从高到低取得最常见的对象。**例如 `counts.most_common(3)` 可能得到 `[("AAA", 10), ("AAC", 3), ("AAG", 3)]`。注意结果是 list of tuples，所以可以：

```python
for kmer, count in counts.most_common(3):
    print(kmer, count)
```

这里又把 Counter、tuple unpacking 和 `for` 连接起来了。

## 20.4 Strand 问题：canonical k-mer

这一部分非常重要，因为 DNA 是双链的。假设我们观察到 `5'-ATGC-3'`，它的 reverse complement 是 `5'-GCAT-3'`。从 biological molecule 的角度，它们对应的是同一个双链 DNA 片段的两个方向；但是对于 Python string，`"ATGC"` 和 `"GCAT"` 当然是两个不同的字符串，所以如果直接计数，`Counter(...)` 会把它们当成两个不同的 key。这就引出 canonical k-mer。

### canonical k-mer 的基本思想

**Canonical k-mer 通常在一个 k-mer 和它的 reverse complement 中选一个确定代表。**一种常见规则是选择 lexicographically smaller 的那个，即 `min(kmer, reverse_complement(kmer))`。

例如 `kmer = "ATGC"`，reverse complement 是 GCAT，那么 `min("ATGC", "GCAT")` 得到 `ATGC`，于是 `canonical("ATGC") = "ATGC"`。对于 `"GCAT"`，它的 reverse complement 是 ATGC，所以 `canonical("GCAT")` 同样得到 ATGC。这样 ATGC 和 GCAT 最终都映射到同一个 key：ATGC。

### 实现 `canonical_kmer()`

先复用第 19 章：

```python
def reverse_complement(seq):
    complement = {"A": "T", "T": "A",
                  "C": "G", "G": "C",
                  "N": "N"}

    return "".join(
        complement[base]
        for base in reversed(seq.upper())
    )
```

然后：

```python
def canonical_kmer(kmer):
    revcomp = reverse_complement(kmer)

    return min(kmer, revcomp)
```

例如 `canonical_kmer("ATGC")` 得到 `ATGC`，而 `canonical_kmer("GCAT")` 仍然得到 `ATGC`。

### Canonical k-mer counting

于是 counting 可以改成：

```python
from collections import Counter


def canonical_kmer_counts(seq, k):
    return Counter(
        canonical_kmer(seq[i:i + k])
        for i in range(len(seq) - k + 1)
    )
```

这意味着 `forward k-mer + reverse complement → 统一 orientation → Counter`，在很多 k-mer analysis 中非常有用。

### Palindromic k-mer

有一些 k-mer 满足 k-mer = reverse complement，例如 `ATAT`：它的 reverse complement 仍然是 ATAT，那么 `canonical_kmer("ATAT")` 当然仍然是 ATAT。这种 sequence 有时称为 reverse-complement palindrome。

这里需要注意：DNA reverse-complement palindrome 和普通字符串意义上的“正着读 = 倒着读”不是同一个概念。我们关心的是 `sequence = reverse_complement(sequence)`。

## 20.5 k 的选择为什么会改变整个 assembly 问题

到这里，`k` 看起来似乎只是一个参数：`generate_kmers(seq, k=3)`。但在真实 assembly 中：

> **k 的选择会直接改变信息的分辨率、重复结构和 graph。**

这是理解 de Bruijn assembly 必须提前建立的直觉。

### 小 k：容易连接，但容易失去唯一性

假设 sequence 是 `ATGCGATGCG`。如果 `k = 2`，只有 `AT`、`TG`、`GC`、`CG`、`GA`、…。DNA alphabet 只有 A C G T，理论上所有可能的 2-mer 只有 `4² = 16` 种，所以很多不同 genome positions 很容易产生相同 k-mer。这意味着：

```text
小 k
↓
很多 repeated k-mers
↓
难以区分不同 genomic regions
```

尤其对于 repetitive genome，很容易产生 ambiguous connections。

### 大 k：更独特，但要求更多完整信息

如果 `k = 31`，理论上的可能空间是 `4^31`，极大。真实 genome 中一个 31-mer 通常比一个 3-mer 更容易具有 uniqueness，所以更容易区分 repeats。但是代价也出现了：如果 read 中有一个 sequencing error，这个错误会影响覆盖该位置的许多 k-mer；而且 read length 是有限的。如果 k 太大，可提供 overlap 的机会下降，coverage requirement 更高，于是 graph 可能变得 fragmented。所以可以先形成一个极简直觉：

```text
k 小
↓
connection 容易
但 ambiguity 高

k 大
↓
specificity 高
但 connectivity 下降
```

真实 assembler 对 k 的选择当然比这复杂得多，但这条 trade-off 非常重要。

### k-mer space 为什么随 k 指数增长？

DNA 每一个位置有 4 种可能：A、C、G、T。因此长度为 `k` 的所有理论 k-mer 数量是 `4^k`：

```text
k = 1 → 4
k = 2 → 16
k = 3 → 64
k = 4 → 256
```

而 `k = 31` 的理论空间巨大。这会影响我们以后讨论 hash table、encoding、memory、counting strategy，为什么不能简单创建一个长度 `4^31` 的普通数组，把所有可能的 31-mer 都预先存起来——大多数根本不会在你的数据中出现。因此 `Counter` 或 `dict` 这种只存实际出现的 key 的数据结构就非常自然。

## 20.6 从单条 sequence 到 reads：真实 k-mer counting

目前我们一直用 `kmer_counts(seq, k)` 处理一条 sequence。真实 sequencing data 例如 `reads = ["ATGCGT", "TGCGTA", "GCGTAA"]`，我们的目标是：

```text
所有 reads
↓
所有 k-mers
↓
一个 global Counter
```

### 最容易理解的写法

```python
from collections import Counter


def count_kmers_in_reads(reads, k):
    counts = Counter()

    for read in reads:
        for i in range(len(read) - k + 1):
            counts[read[i:i + k]] += 1

    return counts
```

例如 `reads = ["ATGCG", "TGCGT"]`、`k = 3`：第一条产生 `ATG`、`TGC`、`GCG`，第二条产生 `TGC`、`GCG`、`CGT`，最终得到 `Counter({"TGC": 2, "GCG": 2, "ATG": 1, "CGT": 1})`。这已经非常接近真实 k-mer counting 的基本程序结构。

### 不需要把所有 k-mer 先存进一个巨大 list

不推荐先建立 `all_kmers = []`、循环 `append`、最后 `Counter(all_kmers)`，因为 `all_kmers` 可能非常大：如果数据是 100 million reads，那么中间 list 可能保存 billions of k-mer strings，而我们的最终目的明明只是 count。所以更自然：

```text
读到一个 k-mer
↓
立刻更新 Counter
↓
不保存全部 occurrence
```

这就是一种 streaming / incremental counting 思维。它和第 10–12 章的 generator 思维是一脉相承的：不要默认“全部产生 → 全部保存 → 最后处理”，而是产生一个、立刻处理一个。

### 和 FASTQ generator 连接

假设第 10–12 章的 parser 是 `for read_id, seq, quality in read_fastq("reads.fastq")`，那么可以：

```python
counts = Counter()

for read_id, seq, quality in read_fastq("reads.fastq"):
    for i in range(len(seq) - k + 1):
        counts[seq[i:i + k]] += 1
```

整个数据流是 `FASTQ on disk → generator → one read → sliding windows → one k-mer → Counter`，这已经是非常典型的 genomics streaming pipeline。

## 20.7 时间复杂度和内存：第一次认真考虑“大规模 k-mer”

第 19 章已经开始建立复杂度意识。GC counting、Hamming distance 都是典型的线性扫描，而 motif 的朴素 sliding-window 搜索可能需要比较约 `n` 个窗口、每个窗口长 `m`。k-mer generation 同样需要考虑规模：假设 sequence length 为 `n`，k-mer 数量是 `n - k + 1`，约等于 `O(n)` 个窗口。

### 生成所有 k-mer 的时间

```python
for i in range(len(seq) - k + 1):
    kmer = seq[i:i + k]
```

循环大约执行 `n` 次。但 slicing `seq[i:i + k]` 会创建长度为 `k` 的新 string，因此严格来说，朴素 Python string slicing 的工作量不能简单认为每个窗口是 O(1)。概念上大约是 `O(nk)` 字符复制量。如果在实际 assembly 工具中追求极高性能，就会使用更加专门的 k-mer encoding / rolling representation / optimized libraries。但目前我们的重点不是立刻优化它，而是知道：

> **“我写了一个 O(n) 次循环”并不自动意味着总工作一定是 O(n)，循环内部操作本身也有成本。**

### 把所有 k-mer 放入 list 的内存

如果写成 `kmers = [seq[i:i + k] for i in ...]`，我们保存 `n-k+1` 个 string objects。对于 `n = 3 billion` 的 genome，就是约 3 billion k-mers。显然不能把这种代码从课堂上的 `ATGCGT` 直接想当然地扩展到大型 genome。这就是为什么真实 k-mer tools 会认真处理：

```text
compact encoding
hashing
disk-based counting
partitioning
parallelization
Bloom filters
specialized k-mer data structures
```

我们目前不会展开这些实现，但必须开始形成规模意识：`ATGCGT` 这样的 toy sequence 用 Python list 很方便，而大型 sequencing dataset 必须考虑 memory 和 representation。

### Counter 也不是“免费”的

即使不保存所有 occurrence，而只保存 `Counter`，它仍然必须在内存中保存所有 unique k-mers 以及每个 k-mer 的 count。如果 unique k-mer 数量极大，memory 仍然可能成为瓶颈；特别是 sequencing errors 会产生大量 low-frequency unique k-mers。这也是为什么实际 k-mer counting 本身就是一个很重要的 bioinformatics engineering problem。

## 20.8 k-mer 如何自然变成 graph？

这是本章最重要的收尾。假设一个 k-mer `ATGC`，它有 `kmer[:-1]`，得到 ATG，和 `kmer[1:]`，得到 TGC。也就是说：

```text
ATGC

prefix
ATG

suffix
TGC
```

对于长度为 `k` 的 k-mer，prefix 是前 k-1 个字符，suffix 是后 k-1 个字符。那么一个 k-mer 可以天然表示一个关系 `prefix → suffix`。例如 `ATGC` 变成 `ATG → TGC`，再看 `TGCG` 得到 `TGC → GCG`，于是两个 k-mer `ATGC`、`TGCG` 自然形成：

```text
ATG
 ↓
TGC
 ↓
GCG
```

这已经是 graph 的雏形。

### 一个小例子

假设 `kmers = ["ATGC", "TGCG", "GCGT"]`，逐个拆就是 `ATGC → ATG → TGC`、`TGCG → TGC → GCG`、`GCGT → GCG → CGT`，得到：

```text
ATG → TGC → GCG → CGT
```

注意这里 k-mer 变成的是 edge，而 `(k-1)-mer` 变成的是 node。这就是 de Bruijn graph 最核心的构造思想之一。

下一章我们会正式解释 node、edge、adjacency list、indegree、outdegree，并把 `graph[prefix].append(suffix)` 真正构建出来。你现在应该能够预见为什么第 14 章专门提前学习了 `defaultdict(list)`，因为很快我们就会自然写：

```python
graph[prefix].append(
    suffix
)
```

## 20.9 本章的 8 个心智模型

第一：长度 `n` 的 sequence 加上窗口长度 `k`，会得到 `n - k + 1` 个 k-mer；Python 里就是 `seq[i:i + k]`，本质仍然是第 19 章的 sliding window。

第二：`list` 保留所有 occurrence，`set` 保留 unique k-mer，`Counter` 保留 k-mer → frequency；选择数据结构取决于你真正需要保存什么信息。

第三：k-mer count 不仅是程序计数，它可能携带 coverage、repeat、sequencing error、heterozygosity 等 genomics 信号。但 biological interpretation 永远不能只靠 `count` 高或低一个规则机械决定。

第四：`forward k-mer + reverse complement → canonical k-mer`，它可以把 DNA 两个方向统一到一个 representation。

第五：`k` 不是普通的小参数。

```text
small k
↓
connectivity ↑
uniqueness ↓

large k
↓
uniqueness ↑
connectivity ↓
```

这是 assembly 中非常重要的 trade-off。

第六：真正的大规模 k-mer counting 要开始关注 time、memory、number of unique k-mers、representation，而不是只问代码能不能运行。

第七，也是最关键的一条：

```text
k-mer
↓
prefix + suffix
↓
(k-1)-mer → (k-1)-mer
↓
edge
↓
graph
```

第八：把这七条接成一条路线。

```text
第 19 章 → sequence algorithms
第 20 章 → k-mer
第 21 章 → graph / de Bruijn graph
第 22 章 → Eulerian path
↓
sequence reconstruction
↓
genome assembly
```

所以课程接下来的路线已经非常自然。

## 20.10 从 k-mer 到图：下一步

到这里，我们已经可以从一条 DNA sequence 走到 k-mer list，再到 unique k-mers 和 k-mer → count，进一步进入 canonical k-mers，以及最关键的 `k-mer → prefix / suffix → edge`。前面十几章中很多看起来分散的知识，现在开始集中汇合：

```text
String slicing        → k-mer window
for / range           → 遍历 window positions
Generator             → 逐条读取 reads
Dictionary            → k-mer → count
Counter               → k-mer frequency
Set                   → unique k-mers
Reverse complement    → canonical k-mer
defaultdict(list)     → 下一章 adjacency list
```

所以第 21 章不会突然“开始学一个新的 graph 主题”。它实际上只是把本章最后一句 `prefix → suffix` 正式提升为 `node → neighbor`，也就是：

**第 21 章｜Graph、Overlap 与 de Bruijn Graph**

我们会重点解决：

```text
node / edge
↓
directed graph
↓
adjacency list
↓
indegree / outdegree
↓
overlap graph
↓
de Bruijn graph
```

然后你会第一次真正看到 `graph[prefix].append(suffix)` 如何把一批 k-mer 变成可以进行 genome assembly 的 graph。

## 练习

建议先自己完成，再看答案。

### 练习 1｜生成所有 k-mer

给定 `seq = "CAATCCAAC"`、`k = 5`。要求：先计算应该产生多少个 5-mer，再写 `generate_kmers()`，最后给出所有 5-mer。

<details class="answer"><summary>参考答案</summary>

sequence length 是 `n = 9`，因此 `n - k + 1 = 9 - 5 + 1 = 5`，一共 5 个 5-mer。

```python
def generate_kmers(seq, k):
    if k <= 0:
        raise ValueError("k must be positive")

    return [seq[i:i + k] for i in range(len(seq) - k + 1)]
```

`generate_kmers("CAATCCAAC", 5)` 得到 `["CAATC", "AATCC", "ATCCA", "TCCAA", "CCAAC"]`。

</details>

### 练习 2｜用 Counter 统计 k-mer

给定 `seq = "ATATAT"`、`k = 2`，要求得到每一种 2-mer 的 count。

<details class="answer"><summary>参考答案</summary>

所有 2-mer 依次是 `AT`、`TA`、`AT`、`TA`、`AT`，所以 `AT → 3`、`TA → 2`。

```python
def kmer_counts(seq, k):
    if k <= 0:
        raise ValueError("k must be positive")

    return Counter(
        seq[i:i + k] for i in range(len(seq) - k + 1)
    )
```

`kmer_counts("ATATAT", 2)` 得到 `Counter({"AT": 3, "TA": 2})`。

</details>

### 练习 3｜`list`、`set` 和 `Counter`

仍然使用 `seq = "ATATAT"`、`k = 2`，分别建立 `all_kmers`、`unique_kmers`、`counts`，并解释三者保存的信息有什么区别。

<details class="answer"><summary>参考答案</summary>

```python
all_kmers = [seq[i:i + k] for i in range(len(seq) - k + 1)]
unique_kmers = set(all_kmers)
counts = Counter(all_kmers)
```

`all_kmers` 是 `["AT", "TA", "AT", "TA", "AT"]`，`unique_kmers` 是 `{"AT", "TA"}`，`counts` 是 `Counter({"AT": 3, "TA": 2})`。三者的区别是：

```text
list → 保存每个 occurrence 和顺序
set → 只保存出现过哪些不同 k-mer
Counter → 保存每个不同 k-mer 出现多少次
```

</details>

### 练习 4｜Frequency spectrum

给定 `counts = Counter({"AAA": 8, "AAC": 3, "AAG": 3, "AAT": 1, "ACA": 1, "ACC": 1, "ACG": 2})`，回答：有多少种 k-mer 只出现 1 次？有多少种出现 3 次？并写代码得到完整 frequency spectrum。

<details class="answer"><summary>参考答案</summary>

counts 依次是 `8`、`3`、`3`、`1`、`1`、`1`、`2`，所以 `count = 1` 有 3 种 k-mer，`count = 3` 有 2 种 k-mer。

```python
frequency_spectrum = Counter(counts.values())
```

得到 `Counter({1: 3, 3: 2, 8: 1, 2: 1})`。`1: 3` 不是 k-mer `"1"` 出现 3 次，而是有 3 种 k-mer 各自出现 1 次。

</details>

### 练习 5｜过滤含 `N` 的 k-mer

给定 `seq = "ATGCNTA"`、`k = 3`，要求只保留不含 `N` 的 k-mer。

<details class="answer"><summary>参考答案</summary>

所有 k-mer 是 `ATG`、`TGC`、`GCN`、`CNT`、`NTA`，过滤后是 `ATG`、`TGC`。代码：

```python
valid_kmers = [
    seq[i:i + k]
    for i in range(len(seq) - k + 1)
    if "N" not in seq[i:i + k]
]
```

如果逻辑继续增加，我更推荐普通循环：

```python
valid_kmers = []

for i in range(len(seq) - k + 1):
    kmer = seq[i:i + k]
    if "N" not in kmer:
        valid_kmers.append(kmer)
```

</details>

### 练习 6｜Canonical k-mer

写 `canonical_kmer(kmer)`，要求 `canonical("ATGC") = canonical("GCAT")`。

<details class="answer"><summary>参考答案</summary>

```python
def reverse_complement(seq):
    complement = {"A": "T", "T": "A",
                  "C": "G", "G": "C",
                  "N": "N"}
    return "".join(
        complement[base] for base in reversed(seq.upper())
    )


def canonical_kmer(kmer):
    return min(kmer, reverse_complement(kmer))
```

`canonical_kmer("ATGC")` 得到 `ATGC`；`canonical_kmer("GCAT")` 的 reverse complement 是 `ATGC`，因此也得到 `ATGC`，所以两者相等，结果是 `True`。

</details>

### 练习 7｜多个 reads 的 k-mer counting

给定 `reads = ["ATGCG", "TGCGT"]`、`k = 3`，要求统计所有 reads 中的 3-mer。

<details class="answer"><summary>参考答案</summary>

第一条产生 `ATG`、`TGC`、`GCG`，第二条产生 `TGC`、`GCG`、`CGT`，所以 `ATG → 1`、`TGC → 2`、`GCG → 2`、`CGT → 1`。

```python
def count_kmers_in_reads(reads, k):
    counts = Counter()

    for read in reads:
        for i in range(len(read) - k + 1):
            counts[read[i:i + k]] += 1

    return counts
```

`count_kmers_in_reads(reads, 3)` 得到 `Counter({"TGC": 2, "GCG": 2, "ATG": 1, "CGT": 1})`。

</details>

### 练习 8｜k-mer → prefix / suffix

给定 `kmer = "ATGC"`，求 prefix 与 suffix，然后解释为什么这可以构成 graph edge。

<details class="answer"><summary>参考答案</summary>

prefix 是 `kmer[:-1]`，得到 `ATG`；suffix 是 `kmer[1:]`，得到 `TGC`。所以 `ATGC` 可以表达 `ATG → TGC`，其中 `ATG` 和 `TGC` 是两个长度为 `k - 1` 的字符串，于是 `k-mer → prefix / suffix → edge`。这就是下一章 de Bruijn graph 构造的基础。

</details>

### 练习 9｜预测一个简单 de Bruijn chain

给定 `kmers = ["ATGC", "TGCG", "GCGT"]`，分别写出每个 k-mer 的 `prefix → suffix`，并预测形成的 chain。

<details class="answer"><summary>参考答案</summary>

`ATGC` 得到 `ATG → TGC`，`TGCG` 得到 `TGC → GCG`，`GCGT` 得到 `GCG → CGT`。连接起来：

```text
ATG → TGC → GCG → CGT
```

注意这里真正成为 graph nodes 的是 3-mers，因为原始 `k = 4`，所以 node 长度是 `k - 1 = 3`。

</details>

### 练习 10｜综合题：从 reads 到 canonical k-mer counts

给定 `reads = ["ATGCGT", "ACGCAT"]`、`k = 4`。要求：对每条 read 生成所有 4-mer，把每个 4-mer 转成 canonical form，并统计 canonical k-mer counts。

<details class="answer"><summary>参考答案</summary>

复用练习 6 的 `reverse_complement()` 与 `canonical_kmer()`，再写：

```python
def canonical_counts(reads, k):
    counts = Counter()

    for read in reads:
        for i in range(len(read) - k + 1):
            kmer = read[i:i + k]
            counts[canonical_kmer(kmer)] += 1

    return counts
```

第一条 read `ATGCGT` 产生 `ATGC`、`TGCG`、`GCGT`；第二条 `ACGCAT` 产生 `ACGC`、`CGCA`、`GCAT`。注意 `ATGC` 和 `GCAT` 互为 reverse complement，所以 canonicalization 后会被计入同一个 key。

这一题真正想训练的不是手算最终所有 lexical ordering，而是理解完整数据流 `reads → sliding windows → k-mers → reverse complement → canonical representation → Counter`。

</details>

---

# 第 21 章　Graph：邻接表、degree 与 de Bruijn graph

前 20 章，我们已经能够读取 FASTA/FASTQ 文件，并将 DNA 序列切分成 k-mer 列表或统计其频率。但在基因组组装（Genome Assembly）中，测序仪给出的是一堆打碎的短读长（Reads），我们需要把它们重新拼成完整的基因组。

在计算机科学中，“把碎片按重叠关系连接起来”本质上是一个**图论（Graph Theory）**问题。而在宏基因组（Metagenomics）场景下，数据中混杂着多种不同丰度的微生物以及测序错误，这使得图结构比单基因组更加复杂。

---

## 21.1 图的 Python 表示：`dictionary + list` 构建邻接表

在图论中，图 $G = (V, E)$ 由**节点（Vertex / Node）**和**有向边（Directed Edge）**组成。与 R 语言中常依赖 `igraph` 包构建矩阵或图对象不同，Python 算法中最地道、最高效的图表示法是**邻接表（Adjacency List）**——即用 `dict` 存储每个节点及其指向的邻居列表。

### 1.1 使用 `defaultdict(list)` 构建有向图

**`defaultdict(list)` 用来在访问不存在的节点键时自动初始化一个空列表，从而直接追加邻居节点。**

```python
from collections import defaultdict

# 假设有一组有向边 (起点, 终点)
edges = [
    ("ATG", "TGC"),
    ("TGC", "GCG"),
    ("TGC", "GCA"),
    ("GCG", "CGT")
]

graph = defaultdict(list)
for u, v in edges:
    graph[u].append(v)

print(dict(graph))
# 输出: {'ATG': ['TGC'], 'TGC': ['GCG', 'GCA'], 'GCG': ['CGT']}
```

输出：

```text
{'ATG': ['TGC'], 'TGC': ['GCG', 'GCA'], 'GCG': ['CGT']}
```

在这段代码中：
- **键（Key）** 代表起始节点 $u$；
- **值（Value）** 代表从 $u$ 出发能够到达的所有目标节点列表 $[v_1, v_2, \dots]$；
- 如果某个节点存在多条平行有向边（例如高丰度基因组中同一个 k-mer 反复出现），只需继续 `.append(v)`，邻接表自然支持**多重有向图（Directed Multigraph）**。

---

## 21.2 度（Degree）计算与图遍历基础（DFS / BFS）

在有向图中，每个节点的连接状态由两个核心指标刻画：
- **入度（In-degree）**：有多少条有向边指向该节点；
- **出度（Out-degree）**：有多少条有向边从该节点出发。

### 2.1 统计每个节点的入度与出度

**`compute_degrees` 函数用来遍历邻接表，统计图中所有节点的入边数量和出边数量。**

```python
from collections import defaultdict

def compute_degrees(graph):
    in_degree = defaultdict(int)
    out_degree = defaultdict(int)
    all_nodes = set(graph.keys())

    for u, neighbors in graph.items():
        out_degree[u] = len(neighbors)
        for v in neighbors:
            in_degree[v] += 1
            all_nodes.add(v)

    # 确保所有节点（包括没有出边的终点）都在两个字典中有记录
    for node in all_nodes:
        _ = in_degree[node]
        _ = out_degree[node]

    return dict(in_degree), dict(out_degree)

in_deg, out_deg = compute_degrees(graph)
print("入度:", in_deg)
print("出度:", out_deg)
```

输出：

```text
入度: {'TGC': 1, 'GCG': 1, 'GCA': 1, 'CGT': 1, 'ATG': 0}
出度: {'ATG': 1, 'TGC': 2, 'GCG': 1, 'GCA': 0, 'CGT': 0}
```

> **生信直觉**：在一个理想无分支的基因组片段内部，所有节点的入度都等于 1，出度也等于 1（称为 **1-in-1-out 节点**）。一旦出现 $\text{out\_degree} > 1$（分叉）或 $\text{in\_degree} > 1$（汇聚），就意味着遇到了**重复序列、测序错误，或宏基因组中不同物种共享的保守区域**。

### 2.2 深度优先搜索（DFS）与广度优先搜索（BFS）

图遍历用于探索连通分量（Connected Components，在宏基因组中常对应不同的物种簇或质粒）。

**`bfs_traverse` 使用队列（`deque`）按层级向外探索节点，适合寻找最短路径或隔离独立子图。**

```python
from collections import deque

def bfs_traverse(graph, start_node):
    visited = set([start_node])
    queue = deque([start_node])
    order = []

    while queue:
        current = queue.popleft()
        order.append(current)
        for neighbor in graph.get(current, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return order

print("BFS 遍历顺序:", bfs_traverse(graph, "ATG"))
```

输出：

```text
BFS 遍历顺序: ['ATG', 'TGC', 'GCG', 'GCA', 'CGT']
```

---

## 21.3 Overlap Graph vs De Bruijn Graph：为什么短读长组装选择后者？

![图 7 overlap graph 与 de Bruijn graph 的节点选择对比](public/figures/fig07.svg)


理解这两种图的差异，是掌握现代组装算法（如 MEGAHIT、metaSPAdes）的关键。

| 维度 | Overlap Graph（重叠图） | De Bruijn Graph（德布鲁因图） |
| :--- | :--- | :--- |
| **节点（Node）** | 整条 Read | $(k-1)$-mer（k-mer 的前缀与后缀） |
| **边（Edge）** | 两条 Read 之间的后缀-前缀重叠关系 | 长度为 $k$ 的 k-mer 本身 |
| **核心算法目标** | 寻找**哈密顿路径**（访问每个节点一次，NP-hard） | 寻找**欧拉路径**（访问每条边一次，多项式时间可解） |
| **适用测序技术** | 长读长测序（PacBio HiFi / ONT，Reads 少但长） | 二代短读长测序（Illumina，Reads 极多但短） |

### 3.1 构建 De Bruijn Graph 的核心逻辑

给定一个 k-mer（例如 `"ATGCG"`，$k=5$）：
- **前缀（Prefix）**：`kmer[:-1]` $\rightarrow$ `"ATGC"`（作为起点节点 $u$）
- **后缀（Suffix）**：`kmer[1:]` $\rightarrow$ `"TGCG"`（作为终点节点 $v$）
- **有向边**：`"ATGC" -> "TGCG"` 代表了原始 k-mer `"ATGCG"`。

**`build_debruijn_graph` 函数用来将一批 Reads 切分为 k-mer，并转化为以 $(k-1)$-mer 为节点的邻接表。**

```python
from collections import defaultdict

def build_debruijn_graph(reads, k):
    graph = defaultdict(list)
    for read in reads:
        for i in range(len(read) - k + 1):
            kmer = read[i:i + k]
            prefix = kmer[:-1]
            suffix = kmer[1:]
            graph[prefix].append(suffix)
    return graph

sample_reads = ["ATGCG", "TGCGT", "GCGTA"]
dbg = build_debruijn_graph(sample_reads, k=4)
for node, targets in dbg.items():
    print(f"{node} -> {targets}")
```

输出：

```text
ATG -> ['TGC']
TGC -> ['GCG', 'GCG']
GCG -> ['CGT', 'CGT']
CGT -> ['GTA']
```

---

## 21.4 宏基因组 De Bruijn Graph：覆盖度权重与 Tip / Bubble 结构

![图 8 带覆盖度权重的 de Bruijn graph：tip 与 bubble](public/figures/fig08.svg)


在单基因组中，测序深度近似均匀（例如整体 30x）；但在**宏基因组**中，不同菌株的丰度可能相差几个数量级（如菌株 A 占 80%，覆盖度 100x；菌株 B 占 1%，覆盖度 2x）。此外，不同菌株可能共享保守基因（如 16S rRNA 或转座子）。

因此，宏基因组 De Bruijn Graph 必须引入**边覆盖度权重（Edge Weight / Coverage）**，并识别三类典型拓扑结构：

1. **Tip（死胡同短枝）**：由 Read 末端的单碱基测序错误引起，表现为一条极短且覆盖度极低（如 `weight = 1`）的盲端分支。
2. **Bubble（气泡结构）**：由 Read 中间的测序错误，或两个近缘菌株（Strain-level SNP）的同源区变异引起，表现为路径分叉后又迅速汇聚到同一个节点。
3. **跨物种共享重复区（Inter-species Repeat）**：高丰度菌 A 与低丰度菌 B 共享一段完全相同的序列，导致图在此处发生“X 型”交叉汇聚与分叉。

### 4.1 构建带覆盖度权重的宏基因组 De Bruijn Graph

**`build_weighted_metagenome_dbg` 用来统计每条有向边的出现频次（覆盖度），以便后续区分真实菌株路径与测序噪音。**

```python
from collections import defaultdict

def build_weighted_metagenome_dbg(reads, k):
    # 结构: graph[prefix][suffix] = coverage_count
    weighted_graph = defaultdict(lambda: defaultdict(int))
    for read in reads:
        for i in range(len(read) - k + 1):
            kmer = read[i:i + k]
            prefix = kmer[:-1]
            suffix = kmer[1:]
            weighted_graph[prefix][suffix] += 1
    return weighted_graph

# 模拟宏基因组数据：
# 高丰度菌 (3条reads): ATGCGTAC
# 低丰度菌 (1条read) : GGGCGTAT (与高丰度菌共享保守核心 "CGTA")
# 测序错误 (1条read) : ATGCGTAA (末端 C->A 错误，形成 Tip)
meta_reads = [
    "ATGCGTAC", "ATGCGTAC", "ATGCGTAC",
    "GGGCGTAT",
    "ATGCGTAA"
]

w_dbg = build_weighted_metagenome_dbg(meta_reads, k=4)
for u, edges in w_dbg.items():
    print(f"{u} -> {dict(edges)}")
```

输出：

```text
ATG -> {'TGC': 4}
TGC -> {'GCG': 4}
GCG -> {'CGT': 5}
CGT -> {'GTA': 5}
GTA -> {'TAC': 3, 'TAT': 1, 'TAA': 1}
GGG -> {'GGC': 1}
GGC -> {'GCG': 1}
```

观察输出结果中的关键节点 `"GTA"`：
- `"GCG" -> {'CGT': 4}`（两条菌株在此汇聚，覆盖度叠加为 $3 + 1 = 4$）
- `"GTA" -> {'TAC': 3, 'TAT': 1, 'TAA': 1}`（高丰度菌分支权重为 3，低丰度菌分支权重为 1，测序错误 Tip 权重也为 1）

> **宏基因组组装的核心挑战**：低丰度菌的真实分支（权重 1）与高丰度菌的测序错误（权重 1）具有相同的局部覆盖度！因此不能简单一刀切删除所有 `weight == 1` 的边，而必须结合**拓扑长度（Tip 长度限制）**进行精细化剪枝——这正是下一章的主题。

---

## 练习

### 练习 1｜计算带权图的总入度与总出度
基于上述 `w_dbg`（结构为 `dict[u][v] = weight`），编写函数 `compute_weighted_degrees(w_graph)`，计算每个节点的加权入度和加权出度。

```python
# 参考答案与解析
from collections import defaultdict

def compute_weighted_degrees(w_graph):
    in_w = defaultdict(int)
    out_w = defaultdict(int)
    nodes = set(w_graph.keys())

    for u, targets in w_graph.items():
        for v, weight in targets.items():
            out_w[u] += weight
            in_w[v] += weight
            nodes.add(v)

    for n in nodes:
        _ = in_w[n]
        _ = out_w[n]

    return dict(in_w), dict(out_w)

in_w, out_w = compute_weighted_degrees(w_dbg)
print("GTA 的加权入度:", in_w["GTA"], "加权出度:", out_w["GTA"])
# 解析: "GTA" 接收来自 "CGT" 的边权重为 5，发出到 TAC(3)、TAT(1)、TAA(1) 的总权重也为 5，满足流量守恒。
```

输出：

```text
GTA 的加权入度: 5 加权出度: 5
```

### 练习 2｜识别图中的分叉点（Branching Nodes）与死胡同（Dead Ends）
编写函数 `classify_nodes(graph)`，传入普通邻接表 `dict[u] = [v1, v2, ...]`，返回三类节点集合：
1. `sources`：入度为 0 的起点节点；
2. `sinks`：出度为 0 的终点节点（Dead Ends）；
3. `branches`：出度大于 1 或入度大于 1 的复杂节点。

```python
# 参考答案与解析
def classify_nodes(graph):
    in_deg, out_deg = compute_degrees(graph)
    sources = {n for n in in_deg if in_deg[n] == 0}
    sinks = {n for n in out_deg if out_deg[n] == 0}
    branches = {n for n in in_deg if in_deg[n] > 1 or out_deg[n] > 1}
    return sources, sinks, branches

sources, sinks, branches = classify_nodes(dbg)
print("起点:", sources, "终点:", sinks, "分叉/汇聚点:", branches)
# 解析: 在无错无分支的简单路径 ATGCG -> TGCGT -> GCGTA 中，sources={'ATG'}, sinks={'GTA'}, branches=set()。
```

输出：

```text
起点: {'ATG'} 终点: {'GTA'} 分叉/汇聚点: {'CGT', 'GCG', 'TGC'}
```

---

---

# 第 22 章　Genome Assembly：Eulerian path、图简化与序列重建

在 第 21 章 中，我们成功把 Reads 转化成了 De Bruijn Graph。现在的核心问题是：**如何顺着图中的有向边走一遍，把碎片重新还原成连续的基因组序列（Contigs）？**

这一章我们将先实现经典的 **Hierholzer 算法** 解决理想单基因组的欧拉路径重建，随后引入宏基因组组装中最核心的**图简化（Tip 剪切与 Bubble 压平）**以及**无歧义路径（Unitig / Contig）提取**。

---

## 22.1 Eulerian Cycle 与 Eulerian Path 的存在条件

![图 9 Eulerian path：每条边恰好走一次，k-mer 串回序列](public/figures/fig09.svg)


在 De Bruijn Graph 中，每一条边代表一个原始 k-mer。如果我们要完整重建基因组，就需要找到一条经过图中**每一条有向边恰好一次**的路径：
- **Eulerian Cycle（欧拉回路）**：起点和终点相同的欧拉路径（常见于细菌环状染色体或质粒）。
  - **存在充要条件**：图连通，且**所有节点**均满足 $\text{in\_degree}(v) == \text{out\_degree}(v)$。
- **Eulerian Path（欧拉路径）**：起点和终点不同的欧拉路径（常见于线性基因组片段）。
  - **存在充要条件**：图连通，**至多存在 1 个起点**满足 $\text{out\_degree}(u) - \text{in\_degree}(u) == 1$，**至多存在 1 个终点**满足 $\text{in\_degree}(w) - \text{out\_degree}(w) == 1$，其余所有节点均满足入度等于出度。

---

## 22.2 Hierholzer 算法实现：从图路径重建完整序列

如果图中存在环路（由重复序列引起），盲目向前走可能会提前回到起点而漏掉其他分支。**Hierholzer 算法**通过“栈（Stack）回溯”优雅地解决了这个问题：当走到无路可走时，将当前节点压入结果路径，回退到上一个仍有未访问出边的节点继续探索绕行环路。

### 2.1 寻找欧拉路径并拼接 DNA 序列

**`find_eulerian_path` 用来在满足欧拉条件的 De Bruijn Graph 中按顺序走完所有边，并返回节点序列。**

```python
from collections import defaultdict

def find_eulerian_path(graph):
    # 深拷贝邻接表，因为遍历过程中会消耗（弹出）边
    adj = {u: list(vs) for u, vs in graph.items()}
    in_deg, out_deg = compute_degrees(adj)

    # 寻找合法起点：优先找 out_degree - in_degree == 1 的节点
    start_node = None
    for node in out_deg:
        if out_deg[node] - in_deg[node] == 1:
            start_node = node
            break
    # 若为欧拉回路，则任选一个有出边的节点作为起点
    if start_node is None:
        start_node = next(u for u, vs in adj.items() if len(vs) > 0)

    stack = [start_node]
    path = []

    while stack:
        curr = stack[-1]
        if adj.get(curr):
            next_node = adj[curr].pop()
            stack.append(next_node)
        else:
            path.append(stack.pop())

    # 栈弹出顺序是逆序的，需要反转
    return path[::-1]

def reconstruct_sequence(path):
    if not path:
        return ""
    # 第一个节点保留完整 (k-1)-mer，后续每个节点只取最后一个新增碱基
    seq = path[0]
    for node in path[1:]:
        seq += node[-1]
    return seq

# 测试带有重复环路的序列重建：原始序列 "ATGCGATGCGTA" (k=4)
test_seq = "ATGCGATGCGTA"
k = 4
kmers = [test_seq[i:i+k] for i in range(len(test_seq) - k + 1)]
dbg_loop = build_debruijn_graph(kmers, k)

euler_path = find_eulerian_path(dbg_loop)
assembled = reconstruct_sequence(euler_path)
print("欧拉路径节点:", euler_path)
print("重建序列:", assembled)
print("是否完全还原:", assembled == test_seq)
```

---

## 22.3 宏基因组图简化（Graph Simplification）：剪切 Tip 与压平 Bubble

![图 10 图简化：剪掉 tip、压平 bubble](public/figures/fig10.svg)


在真实宏基因组数据中，直接寻找全局欧拉路径几乎不可能成功——因为图是不连通的（包含成百上千个物种），且充满了测序错误和菌株变异造成的分支。

现代宏基因组组装器（如 MEGAHIT）在提取 Contig 之前，必须执行两步核心图简化操作：

### 3.1 剪切 Tip（Tip Removal）

**`remove_tips` 用来删除长度不超过阈值且覆盖度极低的盲端分支（死胡同），消除 Read 末端测序错误。**

```python
def remove_tips(w_graph, max_cov=1):
    # 构建入度表以识别终端节点（出度为0）
    in_deg = defaultdict(int)
    for u, targets in w_graph.items():
        for v in targets:
            in_deg[v] += 1

    # 寻找所有出度为 0 的末端节点，检查指向它的低覆盖前驱边
    tips_to_remove = []
    all_nodes = set(w_graph.keys()) | set(in_deg.keys())

    for node in all_nodes:
        if len(w_graph.get(node, {})) == 0:  # 终端节点
            for u, targets in w_graph.items():
                # 只有当起点 u 本身还有其他高覆盖分支时，该末端才被判定为测序错误 Tip
                if node in targets and targets[node] <= max_cov and len(targets) > 1:
                    tips_to_remove.append((u, node))

    for u, v in tips_to_remove:
        del w_graph[u][v]

    return w_graph
```

### 3.2 压平 Bubble（Bubble Popping）

当两条路径从同一个节点 $u$ 分叉，经过相同长度的中间节点后，又重新汇聚到同一个节点 $v$ 时，就形成了一个 **Bubble**。

**`pop_bubbles` 用来比较两条平行路径的覆盖度权重，保留高覆盖度的主干路径，移除低覆盖度的次要变异/错误路径。**

```python
def pop_bubbles(w_graph):
    # 检测简单的 2-step 气泡: u -> m1 -> v 与 u -> m2 -> v
    for u in list(w_graph.keys()):
        targets = w_graph[u]
        if len(targets) < 2:
            continue

        # 记录从 u 出发两步能到达的汇聚节点 v: v -> [(中间节点 m, 总权重), ...]
        two_step_paths = defaultdict(list)
        for m, w1 in targets.items():
            for v, w2 in w_graph.get(m, {}).items():
                two_step_paths[v].append((m, w1 + w2))

        for v, paths in two_step_paths.items():
            if len(paths) >= 2:
                # 按路径总覆盖度降序排列，保留权重最高的一条，删除其余气泡分支
                paths.sort(key=lambda x: x[1], reverse=True)
                for m_lose, _ in paths[1:]:
                    if m_lose in w_graph[u]:
                        del w_graph[u][m_lose]
                    if v in w_graph.get(m_lose, {}):
                        del w_graph[m_lose][v]

    return w_graph
```

---

## 22.4 从 Unambiguous Path 提取 Contig

经过图简化后，宏基因组图中依然会保留跨物种共享的保守序列分叉点（`in_degree > 1` 或 `out_degree > 1`）。组装器不会强行猜测跨越这些分叉点（否则会产生嵌合体错误 Chimera），而是保守地在所有分叉点处断开，提取出每一段**最大无歧义路径（Maximal Non-branching Path，即 Unitig / Contig）**。

### 4.1 提取所有 Contigs

**`extract_contigs` 用来在 De Bruijn Graph 中遍历所有内部节点均为 1-in-1-out 的无分叉路径，输出组装后的 Contig 列表。**

```python
def extract_contigs(w_graph):
    in_deg = defaultdict(int)
    out_deg = defaultdict(int)
    nodes = set(w_graph.keys())

    for u, targets in w_graph.items():
        for v, w in targets.items():
            if w > 0:
                out_deg[u] += 1
                in_deg[v] += 1
                nodes.add(v)

    contigs = []
    # 从所有非 1-in-1-out 节点出发，延伸每条出边直到下一个非 1-in-1-out 节点
    for u in nodes:
        if not (in_deg[u] == 1 and out_deg[u] == 1):
            if out_deg[u] > 0:
                for v, w in w_graph.get(u, {}).items():
                    if w <= 0:
                        continue
                    path = [u, v]
                    curr = v
                    while in_deg[curr] == 1 and out_deg[curr] == 1:
                        next_node = next(
                            nxt for nxt, nw in w_graph[curr].items() if nw > 0
                        )
                        path.append(next_node)
                        curr = next_node
                    contigs.append(reconstruct_sequence(path))

    return contigs

# 演示从模拟宏基因组图中提取 Contigs
reads_sim = [
    "AAATGCGTACCC", "AAATGCGTACCC", "AAATGCGTACCC",  # 菌株 A (3x)
    "GGGCGTATTT",                                      # 菌株 B (1x)
    "AAATGCGTACCA"                                     # 菌株 A 末端测序错误 (1x)
]
sim_graph = build_weighted_metagenome_dbg(reads_sim, k=4)
sim_graph = remove_tips(sim_graph, max_cov=1)

contigs = extract_contigs(sim_graph)
for idx, c in enumerate(contigs, 1):
    print(f"Contig_{idx} (len={len(c)}): {c}")
```

输出结果清晰展示了宏基因组组装的真实逻辑：在共享保守区 `"CGTA"` 处，图自动断开，输出了**上游特异片段**、**中间共享保守片段**和**下游特异片段**，有效避免了跨物种错误拼接。

---

## 练习

### 练习 1｜完善孤立环路（Isolated Cycle）的 Contig 提取
在 `extract_contigs` 函数中，如果宏基因组中存在一个完全独立的环状小质粒（所有节点均满足 `in_deg == 1` 且 `out_deg == 1`，没有任何分叉点），上述 `if not (in_deg[u] == 1 and out_deg[u] == 1)` 逻辑会跳过它。请补充处理孤立环路的代码逻辑。

```python
# 参考答案与解析
def extract_contigs_with_cycles(w_graph):
    in_deg = defaultdict(int)
    out_deg = defaultdict(int)
    nodes = set(w_graph.keys())
    visited_edges = set()

    for u, targets in w_graph.items():
        for v, w in targets.items():
            if w > 0:
                out_deg[u] += 1
                in_deg[v] += 1
                nodes.add(v)

    contigs = []
    # 第一步：提取所有非孤立环路径
    for u in nodes:
        if not (in_deg[u] == 1 and out_deg[u] == 1) and out_deg[u] > 0:
            for v, w in w_graph.get(u, {}).items():
                if w <= 0:
                    continue
                visited_edges.add((u, v))
                path = [u, v]
                curr = v
                while in_deg[curr] == 1 and out_deg[curr] == 1:
                    nxt = next(k for k, nw in w_graph[curr].items() if nw > 0)
                    visited_edges.add((curr, nxt))
                    path.append(nxt)
                    curr = nxt
                contigs.append(reconstruct_sequence(path))

    # 第二步：检查尚未被访问的 1-in-1-out 节点，它们必然构成孤立环（如小型质粒）
    for u in nodes:
        if in_deg[u] == 1 and out_deg[u] == 1:
            nxt = next(k for k, nw in w_graph[u].items() if nw > 0)
            if (u, nxt) not in visited_edges:
                path = [u, nxt]
                visited_edges.add((u, nxt))
                curr = nxt
                while curr != u:
                    nnxt = next(k for k, nw in w_graph[curr].items() if nw > 0)
                    visited_edges.add((curr, nnxt))
                    path.append(nnxt)
                    curr = nnxt
                contigs.append(reconstruct_sequence(path))

    return contigs

# 解析: 通过维护 visited_edges 集合，第二步专门捕获所有未访问过的纯 1-in-1-out 闭环，完整保留质粒序列。
```

### 练习 2｜为什么宏基因组组装通常采用 Multi-k 策略？
在单基因组组装中我们往往选定一个固定的 $k$（如 $k=31$），而 MEGAHIT 等宏基因组组装器会依次使用 $k = 21, 29, 39, 59, \dots$ 进行多轮迭代组装。结合本章知识，简述较小 $k$ 与较大 $k$ 在高低丰度菌群中的权衡。

```text
参考答案与解析：
1. 较小 k（如 k=21）：对低丰度菌株友好。低丰度菌株测序深度浅，Reads 之间重叠区较短；使用较小的 k 更容易让相邻 Reads 形成连通路径，避免低丰度基因组碎片化。但缺点是容易在短重复序列处产生大量分叉。
2. 较大 k（如 k=59）：对高丰度菌株和解开重复序列友好。高丰度菌株覆盖度充足，较大的 k 能够跨越短的跨物种保守序列和重复区，直接拼出更长的连续 Contig。
3. Multi-k 策略：先用小 k 拼出低丰度菌的初步 Contigs，将其作为“伪长读长（Pseudo-reads）”加入下一轮大 k 的图中，从而兼顾低丰度菌的敏感度与高丰度菌的连续性。
```

---

---

# 第 23 章　组装评估与分箱特征：Biopython、pysam 与 TNF

通过 第 21–22 章，你已经理解了组装器底层的图算法。在实际科研项目中，我们通常使用成熟工具（如 MEGAHIT / metaSPAdes）完成海量数据的组装，然后用 Python 进行**组装质量评估（N50/L50）**以及**宏基因组分箱（Metagenomic Binning）的特征矩阵构建**。

这一章我们将把重点放在工业级 Python 生信工具链（`Biopython`、`pysam`）与 NumPy / Pandas 数据分析的实战衔接上。

---

## 23.1 轻量化 Biopython：何时手写 Parser，何时调用 `SeqIO`

在 第 10–12 章 中，我们用 `yield` 手写了流式 FASTA/FASTQ 解析器。这种底层能力在自定义特殊格式或极简依赖脚本中非常宝贵；但在处理标准格式（尤其是包含复杂元数据的 GenBank、压缩 FASTQ 或需要快速序列操作）时，`Biopython` 的 `Bio.SeqIO` 是最稳健的选择。

### 1.1 使用 `SeqIO.parse` 流式读取 FASTA

**`SeqIO.parse` 用来以生成器（Generator）方式逐条读取序列文件，返回包含 `.id`、`.seq` 和 `.description` 的 `SeqRecord` 对象。**

```python
from Bio import SeqIO
from Bio.Seq import Seq

# 1. Seq 对象自带生信常用方法
dna = Seq("ATGCGTACGT")
print("反向互补:", dna.reverse_complement())
print("翻译蛋白:", dna.translate())

# 2. 流式读取 FASTA 文件（内存占用极低，适合大型宏基因组 Contig 文件）
# 示例用法（假设存在 contigs.fa）：
# for record in SeqIO.parse("contigs.fa", "fasta"):
#     seq_id = record.id
#     seq_str = str(record.seq)
#     gc = (seq_str.count("G") + seq_str.count("C")) / len(seq_str)
```

> **工程取舍原则**：
> - **手写 Generator**：当需要极致的解析速度、极简依赖，或处理非标准自定义格式（如特殊拼接图 GFA 文件）时；
> - **调用 `SeqIO.parse`**：当需要标准 FASTA/FASTQ/GenBank 读写、格式转换（如 `SeqIO.convert`）或安全处理多行折行与复杂描述头时。

---

## 23.2 宏基因组组装评估核心指标：N50、L50 与长度分布统计

![图 11 N50/L50：contig 从长到短排序后的累计长度曲线](public/figures/fig11.svg)


拿到组装后的 `contigs.fa` 后，首要任务是评估组装连续性。除了总碱基数（Total Length）和最长 Contig（Max Length）外，最核心的两个指标是：
- **N50**：将所有 Contig 按长度从大到小排序并累加，当累加长度达到**总组装长度的 50%** 时，当前那条 Contig 的长度。
- **L50**：达到 N50 时所累加的 Contig **条数**（L50 越小，说明少数几条大 Contig 就撑起了半壁江山，组装越好）。

### 2.1 计算 N50 与 L50

**`calculate_assembly_stats` 用来接收 Contig 长度列表，计算总长度、N50、L50 及大于特定阈值（如 $\ge 1000\text{ bp}$）的 Contig 统计量。**

```python
import numpy as np

def calculate_assembly_stats(lengths, min_len=1000):
    # 过滤掉过短的碎片
    arr = np.array([l for l in lengths if l >= min_len], dtype=np.int64)
    if arr.size == 0:
        return {}

    # 按长度降序排列
    sorted_lens = np.sort(arr)[::-1]
    total_bp = int(np.sum(sorted_lens))
    cumsum_bp = np.cumsum(sorted_lens)

    # 找到第一个累加长度 >= 总长度 50% 的索引（0-based）
    half_bp = total_bp * 0.5
    n50_idx = int(np.searchsorted(cumsum_bp, half_bp))

    n50 = int(sorted_lens[n50_idx])
    l50 = n50_idx + 1

    return {
        "contig_count": int(arr.size),
        "total_bp": total_bp,
        "max_len": int(sorted_lens[0]),
        "N50": n50,
        "L50": l50
    }

mock_lengths = [500, 1200, 3500, 8200, 15000, 2400, 4100]
print(calculate_assembly_stats(mock_lengths, min_len=1000))
```

输出：

```text
{'contig_count': 6, 'total_bp': 34400, 'max_len': 15000, 'N50': 8200, 'L50': 2}
```

---

## 23.3 `pysam` 实战：从 BAM 文件计算 Contig 覆盖度深度

在宏基因组分箱（Binning）中，来自同一个微生物基因组的 Contig 在同一样本中的**测序覆盖度深度（Coverage Depth）**应该高度一致，且在不同样本间呈现协同变化（Co-abundance）。

将原始 Reads 回帖（Mapping，如使用 Bowtie2 / Minimap2）到组装好的 Contig 上并生成排序后的 `.bam` 文件后，我们可以使用 `pysam` 直接读取比对信息。

### 3.1 计算每条 Contig 的平均覆盖度

**`compute_bam_coverage` 用来遍历 BAM 文件中的每条参考序列（Contig），统计比对上的总碱基数并除以 Contig 长度得到平均深度。**

```python
import pysam

def compute_bam_coverage(bam_path, min_mapq=20):
    coverage_dict = {}
    with pysam.AlignmentFile(bam_path, "rb") as bam:
        # bam.references 保存所有 Contig 名称，bam.lengths 保存对应长度
        for contig, length in zip(bam.references, bam.lengths):
            aligned_bases = 0
            # fetch() 需要 BAM 文件已建立索引 (.bai)
            for read in bam.fetch(contig):
                if read.is_unmapped or read.is_secondary or read.mapping_quality < min_mapq:
                    continue
                # query_alignment_length 为实际比对到参考序列上的碱基长度
                aligned_bases += read.query_alignment_length

            coverage_dict[contig] = aligned_bases / length if length > 0 else 0.0

    return coverage_dict
```

> **性能提示**：当宏基因组包含数十万条 Contig 时，逐条调用 `bam.fetch()` 仍有一定开销。进阶优化中，可直接使用 `bam.count_coverage(contig)` 返回四行（A/C/G/T）NumPy 数组并沿 `axis=0` 求和，速度更快。

---

## 23.4 宏基因组分箱（Binning）特征矩阵：TNF + Coverage 构建

![图 12 TNF + coverage 分箱特征：同一 genome 的 contig 聚成一簇](public/figures/fig12.svg)


现代宏基因组分箱软件（如 MetaBAT2、SemiBin）将杂乱的 Contigs 聚类还原成单个微生物基因组（MAGs），依赖两大核心信号：
1. **序列组成特征（Sequence Composition）**：不同物种的基因组具有独特的 **四核苷酸频率（Tetranucleotide Frequency, TNF，即 $4^4 = 256$ 种 4-mer 的归一化频率）**。由于 DNA 是双链的，通常将互补 4-mer 合并（共 136 个独立特征），或直接计算 256 维向量。
2. **丰度特征（Abundance / Coverage）**：每条 Contig 在一个或多个样本中的平均覆盖度深度（通常做对数变换 `np.log1p` 以缓解极高丰度菌的偏态分布）。

### 4.1 构建用于分箱聚类的特征矩阵（Pandas + NumPy）

**`extract_tnf_vector` 用来计算单条 Contig 的 256 维规范化四核苷酸频率向量，并与覆盖度合并为完整的特征表。**

```python
import itertools
import numpy as np
import pandas as pd

# 预生成所有 256 种标准 4-mer 及其固定列索引
ALL_4MERS = ["".join(p) for p in itertools.product("ACGT", repeat=4)]
KMER_TO_IDX = {kmer: idx for idx, kmer in enumerate(ALL_4MERS)}

def extract_tnf_vector(seq):
    seq = seq.upper()
    counts = np.zeros(256, dtype=np.float64)
    for i in range(len(seq) - 3):
        kmer = seq[i:i + 4]
        idx = KMER_TO_IDX.get(kmer)
        if idx is not None:
            counts[idx] += 1.0

    total = counts.sum()
    return counts / total if total > 0 else counts

def build_binning_feature_table(contigs_dict, coverage_df):
    """
    contigs_dict: {contig_id: seq_str}
    coverage_df: DataFrame, index 为 contig_id, 列为各样本的覆盖度深度
    """
    tnf_records = {}
    for cid, seq in contigs_dict.items():
        tnf_records[cid] = extract_tnf_vector(seq)

    tnf_df = pd.DataFrame.from_dict(tnf_records, orient="index", columns=ALL_4MERS)
    # 覆盖度对数平滑处理
    log_cov_df = np.log1p(coverage_df)
    log_cov_df.columns = [f"log_cov_{c}" for c in log_cov_df.columns]

    # 按 contig_id 对齐拼接，形成 (N_contigs, 256 + N_samples) 特征矩阵
    feature_matrix = tnf_df.join(log_cov_df, how="inner")
    return feature_matrix

# 模拟测试
mock_contigs = {
    "contig_1": "ATGCGTACGTAGCTAGCTAGCATCGATCGATCG",
    "contig_2": "GCGCGCGCATATATATGCGCGCGCATATATGCG"
}
mock_cov = pd.DataFrame({
    "sample1": [45.2, 3.1],
    "sample2": [12.0, 28.5]
}, index=["contig_1", "contig_2"])

binning_features = build_binning_feature_table(mock_contigs, mock_cov)
print("Binning 特征矩阵维度:", binning_features.shape)
print(binning_features[["AAAA", "ATGC", "log_cov_sample1", "log_cov_sample2"]])
```

输出：

```text
Binning 特征矩阵维度: (2, 258)
          AAAA      ATGC  log_cov_sample1  log_cov_sample2
contig_1   0.0  0.033333         3.832980         2.564949
contig_2   0.0  0.066667         1.410987         3.384390
```

---

## 23.5 常见组学格式（BED / GFF / VCF）坐标与解析速查

在宏基因组功能注释（如 Prodigal 预测基因输出 GFF、耐药基因定位输出 BED）中，准确区分不同格式的坐标规范至关重要，否则极易出现 **1 bp 偏移错误（Off-by-one Error）**。

| 格式 | 坐标基准（Base） | 区间开闭（End） | Python 切片提取方式 | 核心字段（制表符分隔 `\t`） |
| :--- | :--- | :--- | :--- | :--- |
| **BED** | **0-based** | **半开 `[start, end)`** | `seq[start:end]`（直接对应） | `chrom`, `start`, `end`, `name`, `score`, `strand` |
| **GFF3 / GTF** | **1-based** | **闭区间 `[start, end]`** | `seq[start - 1 : end]` | `seqid`, `source`, `type`, `start`, `end`, `score`, `strand`, `phase`, `attributes` |
| **VCF** | **1-based** | 起始位点 `POS` | `seq[pos - 1]` | `CHROM`, `POS`, `ID`, `REF`, `ALT`, `QUAL`, `FILTER`, `INFO` |

### 5.1 结合正负链提取 GFF 注释的基因序列

**`extract_gff_gene` 用来根据 GFF3 的 1-based 闭区间坐标和链方向（`+` 或 `-`），从 Contig 中准确切出编码序列。**

```python
from Bio.Seq import Seq

def extract_gff_gene(contig_seq, start_1based, end_1based, strand):
    # 将 1-based 闭区间转换为 Python 0-based 半开切片
    sub_seq = Seq(contig_seq[start_1based - 1 : end_1based])
    if strand == "-":
        return str(sub_seq.reverse_complement())
    return str(sub_seq)

contig = "AAATGCGTACGTAA"  # 假设基因在 1-based [3, 11]，负链
print("提取的基因序列:", extract_gff_gene(contig, 3, 11, "-"))
```

---

## 练习

### 练习 1｜合并互补的四核苷酸频率（Canonical 4-mer TNF）
在双链 DNA 中，一条序列与其反向互补序列（Reverse Complement）代表同一段双链区域。因此，`"AAAA"` 与 `"TTTT"` 的频率在随机采样正负链时应该合并计算。请修改 `extract_tnf_vector`，使其将每个 4-mer 与其反向互补 4-mer 合并（保留字典序较小者作为代表），将特征维度从 256 维压缩至 136 维。

```python
# 参考答案与解析
from Bio.Seq import Seq

def get_canonical_4mers():
    canonical_set = set()
    for kmer in ALL_4MERS:
        rc = str(Seq(kmer).reverse_complement())
        canonical_set.add(min(kmer, rc))
    return sorted(canonical_set)

CANONICAL_4MERS = get_canonical_4mers()
CANONICAL_IDX = {k: i for i, k in enumerate(CANONICAL_4MERS)}

def extract_canonical_tnf(seq):
    seq = seq.upper()
    counts = np.zeros(len(CANONICAL_4MERS), dtype=np.float64)
    for i in range(len(seq) - 3):
        kmer = seq[i:i + 4]
        if set(kmer) <= {"A", "C", "G", "T"}:
            rc = str(Seq(kmer).reverse_complement())
            canon = min(kmer, rc)
            counts[CANONICAL_IDX[canon]] += 1.0
    total = counts.sum()
    return counts / total if total > 0 else counts

print("规范化 TNF 维度:", len(CANONICAL_4MERS))  # 输出: 136
# 解析: 4^4 = 256 种 4-mer 中，有 16 种回文序列（如 ACGT，自身等于反向互补），
# 其余 240 种两两配对形成 120 对，16 + 120 = 136 维。这正是 MetaBAT2 的标准序列特征维度。
```

### 练习 2｜解析 GFF3 文件中的 `attributes` 字段
GFF3 第 9 列通常形如 `"ID=gene_001;product=beta-lactamase;evalue=1e-50"`。请编写函数 `parse_gff_attributes(attr_str)`，将其解析为 Python 字典。

```python
# 参考答案与解析
def parse_gff_attributes(attr_str):
    attrs = {}
    for item in attr_str.strip().split(";"):
        if "=" in item:
            key, val = item.split("=", 1)
            attrs[key] = val
    return attrs

sample_attr = "ID=gene_001;product=beta-lactamase;evalue=1e-50"
print(parse_gff_attributes(sample_attr))
# 解析: 使用 split("=", 1) 可以防止某些注释值本身包含等号时发生拆分开裂。
```

输出：

```text
{'ID': 'gene_001', 'product': 'beta-lactamase', 'evalue': '1e-50'}
```

---

---

# 第 24 章　NumPy → PyTorch：Tensor、序列编码与 DataLoader

完成宏基因组组装（第 21–22 章）与特征提取（第 23 章）后，许多复杂的生物学问题（例如：**识别哪些 Contig 来自噬菌体/病毒，哪些来自细菌染色体；或预测序列中的抗生素耐药基因 ARG**）很难仅靠简单的阈值规则解决，需要引入**深度学习**。

这一章我们将完成从科学计算（NumPy）到深度学习框架（PyTorch）的关键跨越，构建面向宏基因组序列的标准化数据输入管道。

---

## 24.1 PyTorch Tensor 与 NumPy `ndarray` 的无缝迁移

![图 13 one-hot 编码与 Conv1d 的维度约定](public/figures/fig13.svg)


PyTorch 的核心数据结构是 **`torch.Tensor`**。对于已经掌握 NumPy 的你来说，Tensor 的索引、切片、形状（`.shape`）、广播机制（Broadcasting）几乎完全一致，它额外增加了两大核心能力：
1. **GPU 硬件加速**（通过 `.to(device)` 在 CPU 与 CUDA GPU 之间切换）；
2. **自动微分（Autograd）**（自动记录计算图并求梯度，支撑神经网络反向传播）。

### 1.1 NumPy 与 Tensor 的互转及设备管理

**`torch.from_numpy` 用来将 NumPy 数组零拷贝转换为 Tensor，`.to(device)` 用来将数据迁移至计算设备。**

```python
import numpy as np
import torch

# 自动选择计算设备（优先使用 NVIDIA GPU，其次 Apple Silicon MPS，否则 CPU）
device = torch.device(
    "cuda" if torch.cuda.is_available()
    else "mps" if torch.backends.mps.is_available()
    else "cpu"
)
print("当前计算设备:", device)

# NumPy 数组转 PyTorch Tensor（深度学习模型权重默认使用 float32）
np_arr = np.array([[1.0, 0.0, 0.0, 0.0],
                   [0.0, 1.0, 0.0, 0.0]], dtype=np.float32)

tensor_x = torch.from_numpy(np_arr).to(device)
print("Tensor 形状:", tensor_x.shape, "数据类型:", tensor_x.dtype, "所在设备:", tensor_x.device)

# 转回 NumPy（必须先移回 CPU 并切断梯度追踪）
back_to_np = tensor_x.detach().cpu().numpy()
```

输出：

```text
当前计算设备: cpu
Tensor 形状: torch.Size([2, 4]) 数据类型: torch.float32 所在设备: cpu
```

---

## 24.2 宏基因组 Contig 切片与序列编码

宏基因组组装出的 Contig 长度极不均一（从几百 bp 到几十万 bp 不等）。而神经网络（尤其是 1D-CNN 和标准 Transformer）在按批次（Batch）并行训练时，通常要求输入张量具有**统一的序列长度（`window_size`，例如 500 bp 或 1000 bp）**。

因此，标准预处理流程是：
1. **滑动窗口切片（Sliding Window Slicing）**：将长 Contig 切分为多个定长片段（短于 `window_size` 的片段可用全零向量 Padding 补齐）；
2. **One-hot 编码**：将 `A, C, G, T` 映射为 4 维正交向量，未知碱基 `N` 映射为全零向量 `[0, 0, 0, 0]`。

### 2.1 高效矢量化 One-hot 编码实现

**`one_hot_encode_seq` 用来利用 NumPy 查表索引一次性将 DNA 字符串转化为 `(seq_len, 4)` 的浮点矩阵，避免慢速 Python 循环。**

```python
import numpy as np

# 构建 ASCII 查表矩阵：将字符 ASCII 码直接映射到 0~4 的索引
LOOKUP_TABLE = np.full(128, 4, dtype=np.int64)
LOOKUP_TABLE[ord("A")] = 0
LOOKUP_TABLE[ord("C")] = 1
LOOKUP_TABLE[ord("G")] = 2
LOOKUP_TABLE[ord("T")] = 3

# 5 行 4 列编码矩阵：前 4 行为 A/C/G/T，第 5 行为 N（全零）
ONE_HOT_BASIS = np.array([
    [1.0, 0.0, 0.0, 0.0],
    [0.0, 1.0, 0.0, 0.0],
    [0.0, 0.0, 1.0, 0.0],
    [0.0, 0.0, 0.0, 1.0],
    [0.0, 0.0, 0.0, 0.0]
], dtype=np.float32)

def one_hot_encode_seq(seq):
    # 将字符串转为字节 ASCII 整数数组
    ascii_codes = np.frombuffer(seq.upper().encode("ascii"), dtype=np.uint8)
    indices = LOOKUP_TABLE[ascii_codes]
    return ONE_HOT_BASIS[indices]

encoded = one_hot_encode_seq("ACGTN")
print("编码结果形状:", encoded.shape)
print(encoded)
```

输出：

```text
编码结果形状: (5, 4)
[[1. 0. 0. 0.]
 [0. 1. 0. 0.]
 [0. 0. 1. 0.]
 [0. 0. 0. 1.]
 [0. 0. 0. 0.]]
```

---

## 24.3 自定义 `Dataset` 与 `DataLoader`：批量喂入序列窗口

当宏基因组数据包含数百万个序列窗口时，不可能一次性将所有 One-hot 矩阵全部加载进内存。PyTorch 提供了 `Dataset` 与 `DataLoader` 机制（思想类似于 第 10–12 章 的生成器流式加载）：
- **`Dataset`**：定义数据集总长度（`__len__`）以及如何根据索引 `idx` 实时切片并编码单条样本（`__getitem__`）；
- **`DataLoader`**：自动将单条样本打包成 Mini-batch，支持多进程并行预取（`num_workers`）与每轮打乱顺序（`shuffle=True`）。

### 3.1 构建 `MetagenomeWindowDataset`

**`MetagenomeWindowDataset` 用来将变长的宏基因组 Contig 切分为定长窗口，并在训练读取时动态转化为 PyTorch Tensor。**

```python
import torch
from torch.utils.data import Dataset, DataLoader

class MetagenomeWindowDataset(Dataset):
    def __init__(self, contigs_with_labels, window_size=500, step_size=250):
        """
        contigs_with_labels: 列表 [(seq_str, label_int), ...]
        label_int: 例如 0 代表细菌染色体 (Bacteria), 1 代表病毒/噬菌体 (Viral)
        """
        self.samples = []
        self.window_size = window_size

        for seq, label in contigs_with_labels:
            seq = seq.upper()
            if len(seq) < window_size:
                # 不足一个窗口的短 Contig 右侧补 'N'（One-hot 后为全零 padding）
                padded = seq + "N" * (window_size - len(seq))
                self.samples.append((padded, label))
            else:
                for start in range(0, len(seq) - window_size + 1, step_size):
                    window_seq = seq[start : start + window_size]
                    self.samples.append((window_seq, label))

    def __len__(self):
        return len(self.samples)

    def __getitem__(self, idx):
        seq_str, label = self.samples[idx]
        # 1. 得到 (window_size, 4) 的 NumPy 数组
        one_hot = one_hot_encode_seq(seq_str)
        # 2. 转为 Tensor 并转置为 (4, window_size) 以适配 PyTorch Conv1d
        x_tensor = torch.from_numpy(one_hot).transpose(0, 1)
        y_tensor = torch.tensor(label, dtype=torch.long)
        return x_tensor, y_tensor

# 模拟数据集测试
mock_data = [
    ("ATGC" * 300, 0),   # 1200 bp 细菌序列
    ("GGCC" * 200, 1),   # 800 bp 病毒序列
    ("ATAT" * 80,  1)    # 320 bp 短病毒 Contig（触发自动 padding）
]

dataset = MetagenomeWindowDataset(mock_data, window_size=500, step_size=250)
loader = DataLoader(dataset, batch_size=4, shuffle=True)

for batch_x, batch_y in loader:
    print("Batch X 维度:", batch_x.shape)  # 预期: torch.Size([4, 4, 500])
    print("Batch Y 维度:", batch_y.shape, "标签:", batch_y)
    break
```

输出：

```text
Batch X 维度: torch.Size([4, 4, 500])
Batch Y 维度: torch.Size([4]) 标签: tensor([1, 0, 1, 1])
```

---

## 24.4 维度对齐核心陷阱：NumPy vs PyTorch `Conv1d`

在生物信息学深度学习中，**张量维度顺序错误（Shape Mismatch）**是最常见的报错来源。请务必牢记以下对照关系：

| 框架 / 层类型 | 维度排列规范 | 500 bp DNA 序列（Batch=32）的形状 |
| :--- | :--- | :--- |
| **NumPy 常规思维** | `(batch_size, seq_len, channels)` | `(32, 500, 4)` |
| **PyTorch `nn.Conv1d`** | `(batch_size, channels, seq_len)` | **`(32, 4, 500)`**（通道维在中间！） |
| **PyTorch `nn.TransformerEncoder` (`batch_first=True`)** | `(batch_size, seq_len, d_model)` | `(32, 500, d_model)`（序列长度在中间！） |

> **关键操作**：在 `Dataset.__getitem__` 中，通过 `.transpose(0, 1)` 将 `(seq_len, 4)` 转换为 `(4, seq_len)`，即可直接喂入 `nn.Conv1d(in_channels=4, ...)`；如果后续要将卷积特征送入 Transformer，再使用 `.transpose(1, 2)` 换回 `(batch_size, seq_len, channels)`。

---

## 练习

### 练习 1｜添加反向互补数据增强（Reverse Complement Augmentation）
在宏基因组测序中，组装出的 Contig 随机来自双链 DNA 的正链或负链。在深度学习训练时，以 50% 的概率将窗口序列随机替换为它的反向互补序列，是一种极其有效的**生物学数据增强（Data Augmentation）**手段，能防止模型过拟合特定链方向。请在 `MetagenomeWindowDataset.__getitem__` 中实现这一机制。

```python
# 参考答案与解析
import random

COMPLEMENT_MAP = str.maketrans("ACGTN", "TGCAN")

def reverse_complement_fast(seq):
    return seq.translate(COMPLEMENT_MAP)[::-1]

class AugmentedMetagenomeDataset(MetagenomeWindowDataset):
    def __init__(self, contigs_with_labels, window_size=500, step_size=250, augment=True):
        super().__init__(contigs_with_labels, window_size, step_size)
        self.augment = augment

    def __getitem__(self, idx):
        seq_str, label = self.samples[idx]
        if self.augment and random.random() < 0.5:
            seq_str = reverse_complement_fast(seq_str)

        one_hot = one_hot_encode_seq(seq_str)
        x_tensor = torch.from_numpy(one_hot).transpose(0, 1)
        y_tensor = torch.tensor(label, dtype=torch.long)
        return x_tensor, y_tensor

# 解析: 训练集开启 augment=True，验证集/测试集务必设置 augment=False 以保证评估结果确定可复现。
```

### 练习 2｜追踪多步张量维度变换
给定一个形状为 `(batch=16, channels=4, seq_len=1000)` 的 DNA 输入张量 `x`，经过以下操作后，输出张量的 `shape` 分别是什么？
1. `conv = nn.Conv1d(in_channels=4, out_channels=64, kernel_size=7, padding=3)` $\rightarrow$ `h1 = conv(x)`
2. `pool = nn.MaxPool1d(kernel_size=2)` $\rightarrow$ `h2 = pool(h1)`
3. `h3 = h2.transpose(1, 2)`

```text
参考答案与解析：
1. h1.shape 为 (16, 64, 1000)：
   输入通道 4 变为输出通道 64；由于 kernel_size=7 且 padding=3（满足 padding = (kernel_size - 1) // 2），序列长度保持 1000 不变。
2. h2.shape 为 (16, 64, 500)：
   MaxPool1d(kernel_size=2) 将序列长度下采样减半（1000 / 2 = 500），通道数 64 不变。
3. h3.shape 为 (16, 500, 64)：
   交换第 1 维（channels）与第 2 维（seq_len），转化为 Transformer Encoder（batch_first=True）所需的 (batch, seq_len, embedding_dim) 格式。
```

---

---

# 第 25 章　Genomic Deep Learning：CNN、Transformer 与端到端项目

这是整套课程的最后一课。我们将把前面 19 课积累的所有知识——从基础数据结构、De Bruijn Graph 组装、序列特征编码，到 PyTorch 张量与数据流——汇聚成一个完整的**宏基因组深度学习实战项目**。

在这一章中，你将掌握序列深度学习最核心的两大架构（**1D-CNN** 与 **Transformer**），走通标准训练与验证循环，并构建一个从模拟宏基因组 Reads 组装到病毒/质粒 Contig 识别的端到端流水线。

---

## 25.1 1D-CNN 模型构建：用卷积核捕捉局部序列 Motif

![图 14 CNN + Transformer 架构与端到端流水线](public/figures/fig14.svg)


在基因组学中，一维卷积核（1D Convolutional Filter）在数学上等价于一个**可学习的 Position Weight Matrix（PWM，位置权重矩阵）**。当宽度为 $k$（如 `kernel_size=7`）的卷积核沿 DNA 序列滑动时，它能够自动识别特定的**功能 Motif、起始密码子上下文、核糖体结合位点或病毒特征寡核苷酸模式**。

### 1.1 构建 `GenomeCNN` 分类器

**`GenomeCNN` 用来通过多层一维卷积与全局池化提取 DNA 序列的多尺度局部特征，输出各类别的预测概率得分（Logits）。**

```python
import torch
import torch.nn as nn

class GenomeCNN(nn.Module):
    def __init__(self, num_classes=2):
        super().__init__()
        self.conv_block = nn.Sequential(
            # 第一层卷积：捕捉 7-mer 局部序列 Motif
            nn.Conv1d(in_channels=4, out_channels=64, kernel_size=7, padding=3),
            nn.BatchNorm1d(64),
            nn.ReLU(),
            nn.MaxPool1d(kernel_size=2),

            # 第二层卷积：组合低层 Motif 为更高级的序列结构特征
            nn.Conv1d(in_channels=64, out_channels=128, kernel_size=5, padding=2),
            nn.BatchNorm1d(128),
            nn.ReLU(),
            # 全局自适应平均池化：无论输入序列多长，均压缩为 (batch, 128, 1)
            nn.AdaptiveAvgPool1d(1)
        )
        self.classifier = nn.Sequential(
            nn.Flatten(),
            nn.Dropout(0.3),
            nn.Linear(128, num_classes)
        )

    def forward(self, x):
        # x 形状: (batch, 4, seq_len)
        features = self.conv_block(x)
        logits = self.classifier(features)
        return logits

model_cnn = GenomeCNN(num_classes=2)
dummy_input = torch.randn(8, 4, 500)
print("CNN 输出 Logits 维度:", model_cnn(dummy_input).shape)  # torch.Size([8, 2])
```

输出：

```text
CNN 输出 Logits 维度: torch.Size([8, 2])
```

---

## 25.2 Self-Attention 与轻量级 Transformer Encoder：捕捉长程依赖

CNN 擅长捕捉局部相邻的 Motif，但基因调控元件、操纵子结构或病毒衣壳蛋白编码区往往存在**跨越数百个碱基的长程上下文依赖（Long-range Dependencies）**。

**Transformer** 通过**自注意力机制（Self-Attention）**，允许序列中任意两个位置的碱基直接计算相关性权重。在现代基因组大模型（如 DNABERT、Nucleotide Transformer）中，通常会先用 **1D-CNN 对序列进行局部下采样（Tokenizer / Stem）**，再送入 Transformer Encoder，从而大幅降低注意力机制的 $O(L^2)$ 计算复杂度。

### 2.1 构建 CNN + Transformer 混合架构（`GenomeHybridTransformer`）

**`GenomeHybridTransformer` 用来先通过一维卷积压缩序列长度并提取局部特征，再利用 Transformer Encoder 建模全窗口范围内的长程依赖。**

```python
class GenomeHybridTransformer(nn.Module):
    def __init__(self, num_classes=2, d_model=64, nhead=4, num_layers=2, max_len=1000):
        super().__init__()
        # 1. CNN Stem：提取局部特征并将序列长度压缩为原来的 1/4（降采样）
        self.stem = nn.Sequential(
            nn.Conv1d(4, d_model, kernel_size=7, stride=4, padding=3),
            nn.BatchNorm1d(d_model),
            nn.GELU()
        )
        # 2. 可学习的位置编码（Positional Embedding）：让模型感知碱基的相对位置
        self.pos_embedding = nn.Parameter(torch.randn(1, max_len, d_model) * 0.02)

        # 3. Transformer Encoder
        encoder_layer = nn.TransformerEncoderLayer(
            d_model=d_model,
            nhead=nhead,
            dim_feedforward=d_model * 4,
            dropout=0.2,
            activation="gelu",
            batch_first=True  # 关键参数：输入形状为 (batch, seq_len, d_model)
        )
        self.transformer = nn.TransformerEncoder(encoder_layer, num_layers=num_layers)
        self.fc = nn.Linear(d_model, num_classes)

    def forward(self, x):
        # x: (batch, 4, seq_len) -> stem 后变为 (batch, d_model, reduced_len)
        h = self.stem(x)
        # 转置为 Transformer 要求的 (batch, reduced_len, d_model)
        h = h.transpose(1, 2)
        seq_l = h.size(1)
        h = h + self.pos_embedding[:, :seq_l, :]

        # 自注意力特征交互
        h = self.transformer(h)
        # 对所有位置取平均池化得到整条窗口的表示
        pooled = h.mean(dim=1)
        return self.fc(pooled)

model_tf = GenomeHybridTransformer(num_classes=2)
print("Transformer 输出 Logits 维度:", model_tf(dummy_input).shape)  # torch.Size([8, 2])
```

输出：

```text
Transformer 输出 Logits 维度: torch.Size([8, 2])
```

---

## 25.3 PyTorch 标准训练与验证循环

PyTorch 的模型训练遵循高度统一的四步循环范式：
1. **前向传播（Forward）**：`logits = model(x)`；
2. **计算损失（Loss）**：分类任务使用交叉熵损失 `criterion(logits, y)`；
3. **反向传播（Backward）**：先清空历史梯度 `optimizer.zero_grad()`，再自动求导 `loss.backward()`；
4. **参数更新（Step）**：`optimizer.step()`。

### 3.1 封装可复用的训练与评估函数

**`train_one_epoch` 与 `evaluate` 用来执行单轮模型参数更新与无梯度验证集准确率评估。**

```python
def train_one_epoch(model, dataloader, criterion, optimizer, device):
    model.train()  # 开启 Dropout 和 BatchNorm 训练模式
    total_loss = 0.0
    correct = 0
    total = 0

    for x, y in dataloader:
        x, y = x.to(device), y.to(device)

        optimizer.zero_grad()
        logits = model(x)
        loss = criterion(logits, y)
        loss.backward()
        optimizer.step()

        total_loss += loss.item() * x.size(0)
        preds = logits.argmax(dim=1)
        correct += (preds == y).sum().item()
        total += x.size(0)

    return total_loss / total, correct / total

@torch.no_grad()  # 评估阶段关闭梯度计算，大幅节省显存并加速
def evaluate(model, dataloader, criterion, device):
    model.eval()  # 切换为评估模式（固定 BatchNorm 统计量，关闭 Dropout）
    total_loss = 0.0
    correct = 0
    total = 0

    for x, y in dataloader:
        x, y = x.to(device), y.to(device)
        logits = model(x)
        loss = criterion(logits, y)

        total_loss += loss.item() * x.size(0)
        preds = logits.argmax(dim=1)
        correct += (preds == y).sum().item()
        total += x.size(0)

    return total_loss / total, correct / total
```

---

## 25.4 综合毕业项目：从模拟宏基因组组装到病毒 Contig 深度学习识别

现在，我们将**第 IV 阶段（图构建与组装）**与**第 V 阶段（PyTorch 深度学习）**完整串联，运行一个可直接在本地执行的端到端微型宏基因组分析流程：
1. **数据生成与组装**：模拟混合了细菌与噬菌体的测序 Reads，构建带权 De Bruijn Graph 并重建 Contigs；
2. **模型训练**：在已知参考基因组切片上训练 `GenomeHybridTransformer`；
3. **Contig 级推理（Inference）**：将新组装出的变长 Contig 切分为多个窗口送入模型预测，通过对所有窗口概率取平均，给出整条 Contig 属于病毒（Viral）的概率得分。

### 4.1 端到端完整可运行流水线

```python
import random
import numpy as np
import torch
import torch.nn as nn
from torch.utils.data import DataLoader

# 固定随机种子保证可复现性
random.seed(42)
np.random.seed(42)
torch.manual_seed(42)

# --- 步骤 1：模拟已知参考序列用于训练（细菌富含 AT/GC 均衡，病毒模拟特定富含 Motif） ---
def generate_mock_genomes():
    train_records = []
    # 生成 40 条模拟细菌片段 (label = 0)
    for _ in range(40):
        seq = "".join(random.choices(["A", "C", "G", "T"], weights=[0.3, 0.2, 0.2, 0.3], k=600))
        train_records.append((seq, 0))
    # 生成 40 条模拟噬菌体片段 (label = 1)，植入特征 Motif "CGCGTA"
    for _ in range(40):
        bases = random.choices(["A", "C", "G", "T"], k=600)
        for pos in range(20, 580, 60):
            bases[pos:pos+6] = list("CGCGTA")
        train_records.append(("".join(bases), 1))
    return train_records

train_records = generate_mock_genomes()
train_ds = MetagenomeWindowDataset(train_records[:60], window_size=200, step_size=100)
val_ds = MetagenomeWindowDataset(train_records[60:], window_size=200, step_size=100)

train_loader = DataLoader(train_ds, batch_size=16, shuffle=True)
val_loader = DataLoader(val_ds, batch_size=16, shuffle=False)

# --- 步骤 2：初始化模型并训练 5 个 Epoch ---
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
model = GenomeHybridTransformer(num_classes=2, d_model=32, nhead=4, num_layers=1).to(device)
criterion = nn.CrossEntropyLoss()
optimizer = torch.optim.AdamW(model.parameters(), lr=1e-3)

for epoch in range(1, 6):
    tr_loss, tr_acc = train_one_epoch(model, train_loader, criterion, optimizer, device)
    va_loss, va_acc = evaluate(model, val_loader, criterion, device)
    print(f"Epoch {epoch:02d} | Train Loss: {tr_loss:.4f}, Acc: {tr_acc:.2%} | Val Loss: {va_loss:.4f}, Acc: {va_acc:.2%}")

# --- 步骤 3：模拟宏基因组 Reads 组装出未知 Contig 并进行推理预测 ---
# 构造一条未知噬菌体基因组并打碎为 Reads
unknown_phage = "".join(random.choices(["A", "C", "G", "T"], k=350))
unknown_phage = unknown_phage[:50] + "CGCGTA" + unknown_phage[56:180] + "CGCGTA" + unknown_phage[186:]
sim_reads = [unknown_phage[i:i+30] for i in range(0, len(unknown_phage) - 29, 5)]

# 使用 第 21–22 章 的 De Bruijn Graph 重建 Contig
dbg_test = build_weighted_metagenome_dbg(sim_reads, k=15)
assembled_contigs = extract_contigs(dbg_test)

# --- 步骤 4：对组装出的每条 Contig 进行滑动窗口投票预测 ---
@torch.no_grad()
def predict_contig_viral_prob(model, contig_seq, window_size=200, step_size=50, device="cpu"):
    model.eval()
    # 借用 Dataset 切分定长窗口
    temp_ds = MetagenomeWindowDataset([(contig_seq, 0)], window_size=window_size, step_size=step_size)
    windows = torch.stack([temp_ds[i][0] for i in range(len(temp_ds))]).to(device)

    logits = model(windows)
    # 使用 Softmax 将 Logits 转换为类别概率，取第 1 类（Viral）的平均概率
    probs = torch.softmax(logits, dim=1)[:, 1]
    return float(probs.mean().item())

for idx, contig in enumerate(assembled_contigs, 1):
    viral_score = predict_contig_viral_prob(model, contig, window_size=200, step_size=50, device=device)
    pred_label = "Viral/Phage" if viral_score >= 0.5 else "Bacterial"
    print(f"\n组装 Contig_{idx} (长度={len(contig)} bp) -> 病毒概率: {viral_score:.4f} | 判定结果: {pred_label}")
```

输出：

```text
Epoch 01 | Train Loss: 0.6243, Acc: 62.67% | Val Loss: 1.0241, Acc: 0.00%
Epoch 02 | Train Loss: 0.4309, Acc: 85.00% | Val Loss: 0.6925, Acc: 54.00%
Epoch 03 | Train Loss: 0.2687, Acc: 90.00% | Val Loss: 0.2925, Acc: 90.00%
Epoch 04 | Train Loss: 0.1427, Acc: 95.33% | Val Loss: 0.0889, Acc: 97.00%
Epoch 05 | Train Loss: 0.0889, Acc: 97.00% | Val Loss: 0.1275, Acc: 94.00%

组装 Contig_1 (长度=350 bp) -> 病毒概率: 0.8134 | 判定结果: Viral/Phage
```

---

## 练习

### 练习 1｜添加模型最优权重保存（Model Checkpointing）
在实际训练中，最后一个 Epoch 的模型未必是验证集上表现最好的。请修改上述训练循环，使其在每次验证集准确率（`va_acc`）创新高时，自动保存模型参数到 `best_genome_model.pt`，并在推理前重新加载该权重。

```python
# 参考答案与解析
best_val_acc = 0.0
save_path = "best_genome_model.pt"

for epoch in range(1, 6):
    tr_loss, tr_acc = train_one_epoch(model, train_loader, criterion, optimizer, device)
    va_loss, va_acc = evaluate(model, val_loader, criterion, device)

    if va_acc >= best_val_acc:
        best_val_acc = va_acc
        # 推荐只保存 state_dict()（权重字典），而不是保存整个模型对象
        torch.save(model.state_dict(), save_path)

# 推理前加载最优权重
model.load_state_dict(torch.load(save_path, map_location=device))
model.eval()
# 解析: torch.save(model.state_dict(), ...) 是 PyTorch 官方推荐的模型序列化标准做法，跨设备加载时配合 map_location 可避免 GPU/CPU 冲突。
```

输出：

```text
GenomeHybridTransformer(
  (stem): Sequential(
    (0): Conv1d(4, 32, kernel_size=(7,), stride=(4,), padding=(3,))
    (1): BatchNorm1d(32, eps=1e-05, momentum=0.1, affine=True, bias=True, track_running_stats=True)
    (2): GELU(approximate='none')
  )
  (transformer): TransformerEncoder(
    (layers): ModuleList(
      (0): TransformerEncoderLayer(
        (self_attn): MultiheadAttention(
          (out_proj): NonDynamicallyQuantizableLinear(in_features=32, out_features=32, bias=True)
        )
        (linear1): Linear(in_features=32, out_features=128, bias=True)
        (dropout): Dropout(p=0.2, inplace=False)
        (linear2): Linear(in_features=128, out_features=32, bias=True)
        (norm1): LayerNorm((32,), eps=1e-05, elementwise_affine=True, bias=True)
        (norm2): LayerNorm((32,), eps=1e-05, elementwise_affine=True, bias=True)
        (dropout1): Dropout(p=0.2, inplace=False)
        (dropout2): Dropout(p=0.2, inplace=False)
      )
…（截断）
```

### 练习 2｜处理宏基因组分类中的类别不平衡（Class Imbalance）
在真实宏基因组样本中，细菌 Contig 的数量往往远多于病毒或质粒 Contig（例如比例为 $10:1$）。如果直接使用默认的 `nn.CrossEntropyLoss()`，模型很容易把所有样本都预测为细菌，从而获得 90% 的虚假高准确率，却完全漏掉病毒。请写出如何使用 `weight` 参数给少数类（病毒）赋予更高的损失权重。

```python
# 参考答案与解析
# 假设训练集中细菌 (class 0) 与病毒 (class 1) 样本比例为 10 : 1
# 给少数类赋予 10 倍的惩罚权重
class_weights = torch.tensor([1.0, 10.0], dtype=torch.float32).to(device)
weighted_criterion = nn.CrossEntropyLoss(weight=class_weights)

# 在后续评估中，除了准确率 (Accuracy)，更应关注少数类的召回率 (Recall) 和 F1-score / AUROC：
# from sklearn.metrics import classification_report, roc_auc_score
# 解析: 当模型将一条真实病毒误判为细菌时，weighted_criterion 会产生 10 倍的梯度惩罚，迫使模型学习区分病毒的序列特征。
```

---

## 25.6 全书结语：从 R 用户到宏基因组 Python 开发者

至此，你已经走完了整套 20 课的学习路径：
1. **第 I–II 阶段（第 2–14 章）**：完成了从 R 向量思维到 Python 对象引用、生成器流式解析（FASTA/FASTQ）及模块化科研项目架构的迁移；
2. **第 III 阶段（第 16–18 章）**：掌握了 NumPy 多维张量运算与 Pandas 组学表格处理；
3. **第 IV 阶段（第 19–23 章）**：亲手实现了序列算法、带权重宏基因组 De Bruijn Graph 组装、图简化剪枝，并衔接了 `Biopython`、`pysam` 与分箱特征工程（TNF + Coverage）；
4. **第 V 阶段（第 24–25 章）**：打通了从变长 Contig 切片、矢量化 One-hot 编码到 1D-CNN 与 Transformer 序列分类模型的完整深度学习管线。

建议接下来直接将第 20 课的毕业项目代码保存为独立模块，替换为你课题组真实的宏基因组组装 `contigs.fa` 与参考数据库进行微调实验。

---

# 附录　速查表、标准库、术语与常见问题

本附录把全书反复用到的写法、模块和概念压缩成可以随时翻查的条目。A 节是语法与组学代码速查，B 节是标准库最小示例，C 节解释术语，D 节处理环境与工具问题。示例默认使用 Python 3.10 及以上版本，涉及第三方库的地方会单独注明。

## A 速查表

A 节的代码都可以直接运行；需要 NumPy、Pandas 的示例要先安装这两个库。

### A.1 基础语法与类型

变量不需要声明类型，赋值即创建。名字用 `snake_case`，不要覆盖 `list`、`dict`、`str` 这类内置名。

```python
sample = "NA12878"
reads = 1_234_567
gc = 0.4123

print(sample, reads, gc)
print(f"{sample}: {reads:,} reads, GC = {gc:.1%}")
```

`1_234_567` 只是为了易读，值仍是 `1234567`。常用格式说明符如下：

| 写法 | 结果示例 | 用途 |
| --- | --- | --- |
| `f"{gc:.2f}"` | `0.41` | 保留两位小数 |
| `f"{gc:.1%}"` | `41.2%` | 百分比，保留一位小数 |
| `f"{reads:,}"` | `1,234,567` | 千位分隔 |
| `f"{sample:_>10}"` | `___NA12878` | 右对齐，宽度 10 |
| `f"{gc=}"` | `gc=0.4123` | 调试时显示变量名（3.8+） |

类型转换要记住“字符串转数字”和“数字转字符串”的方向：

| 表达式 | 结果 | 说明 |
| --- | --- | --- |
| `int("42")` | `42` | 整数字符串转整数 |
| `float("3.14")` | `3.14` | 字符串转浮点数 |
| `int(3.9)` | `3` | 向零截断，不是四舍五入 |
| `int("3.9")` | 抛出 `ValueError` | 整数字符串不能带小数点 |
| `str(42)` | `"42"` | 转成字符串 |
| `round(3.14159, 2)` | `3.14` | 保留两位小数 |
| `bool("")` | `False` | 空字符串为假 |
| `bool("0")` | `True` | 非空字符串为真，哪怕内容是 0 |

布尔运算用 `and`、`or`、`not`，比较可以连写，例如 `20 <= q < 40` 等价于 `20 <= q and q < 40`。`and` 与 `or` 会短路，并返回参与运算的对象而不是固定的 `bool`；判断“没有值”用 `is None`，不要用 `== None`。

### A.2 字符串与序列方法

字符串不可变，所有“修改”都会返回新字符串。索引从 0 开始，负索引从末尾数。

```python
seq = "ATGCGTACG"

print(seq[0], seq[-1])      # A G
print(seq[2:5])             # GCG，含头不含尾
print(seq[:3], seq[-3:])    # ATG ACG
print(seq[::2])             # AGGAG
print(seq[::-1])            # GCATGCGTA
```

| 操作 | 写法 | 说明 |
| --- | --- | --- |
| 切片 | `s[start:stop:step]` | 含 start，不含 stop；省略表示到头 |
| 分割 | `s.split(",")`、`s.split()` | 无参数时按任意空白分割并丢弃空串 |
| 合并 | `",".join(parts)` | 元素必须都是 `str` |
| 去空白 | `s.strip()`、`s.rstrip("\n")` | `strip` 不是删前缀，别用它删后缀 |
| 替换 | `s.replace("T", "U")` | 默认全部替换，第三个参数限制次数 |
| 查找 | `s.find("ATG")` | 找不到返回 `-1`；`index` 找不到会抛 `ValueError` |
| 计数 | `s.count("G")` | 统计不重叠出现次数 |
| 前后缀 | `s.startswith("ATG")`、`s.endswith("TAA")` | 可传 tuple 一次判断多个 |
| 大小写 | `s.upper()`、`s.lower()` | 返回新字符串 |
| 包含 | `"ATG" in s` | 返回 `bool` |

```python
line = "chr1\t100\t200\n"
fields = line.rstrip("\n").split("\t")
print(fields)                    # ['chr1', '100', '200']
print("\t".join(fields))         # 用制表符重新连接

print("  chr1   100  ".split())  # ['chr1', '100']
print("ATGC".replace("T", "U"))  # AUGC
```

`split()` 与 `split(" ")` 不同：后者会保留连续空格产生的空串。拼接大量字符串时不要用 `+`，用 `join` 更高效。

### A.3 list / tuple / dict / set 常用操作对照表

| 类型 | 可变 | 有序 | 重复元素 | 典型用途 |
| --- | --- | --- | --- | --- |
| `list` | 是 | 是 | 允许 | 保存会增删的结果 |
| `tuple` | 否 | 是 | 允许 | 固定记录、函数返回多个值 |
| `dict` | 是 | 插入有序 | key 不重复 | 按 key 快速查找 |
| `set` | 是 | 否 | 不重复 | 去重、集合运算、成员判断 |

| 目的 | `list` | `tuple` | `dict` | `set` |
| --- | --- | --- | --- | --- |
| 创建 | `[1, 2]` | `(1, 2)`、`(1,)` | `{"a": 1}` | `{1, 2}`、`set()` |
| 取元素 | `x[0]` | `x[0]` | `d["a"]` | 不能索引 |
| 长度 | `len(x)` | `len(x)` | `len(d)` | `len(s)` |
| 添加 | `x.append(v)` | 不能 | `d["b"] = 2` | `s.add(v)` |
| 合并 | `x + y` | `x + y` | `{**a, **b}`、`a \| b` | `s \| t` |
| 删除 | `x.pop()`、`x.remove(v)` | 不能 | `del d[k]`、`d.pop(k)` | `s.remove(v)`、`s.discard(v)` |
| 成员判断 | `v in x` | `v in x` | `k in d` | `v in s` |
| 遍历 | `for v in x` | `for v in x` | `for k, v in d.items()` | `for v in s` |
| 排序 | `sorted(x)`、`x.sort()` | `sorted(x)` | `sorted(d.items())` | `sorted(s)` |
| 复制 | `x.copy()` | 不需要 | `dict(d)` | `s.copy()` |
| 推导式 | `[f(v) for v in x]` | `tuple(f(v) for v in x)` | `{k: f(v) for k, v in d.items()}` | `{f(v) for v in x}` |

`dict` 的 `|` 合并需要 Python 3.9+；空集合必须写 `set()`，`{}` 是空字典。`list.remove(v)` 与 `set.remove(v)` 在元素不存在时会抛异常，`set.discard(v)` 不会。

```python
a = [1, 2]
b = a
b.append(3)
print(a)                   # [1, 2, 3]，b 改的是同一个 list

d = {"chr1": 100}
print(d.get("chr2", 0))    # 0
```

### A.4 文件与路径

用 `with` 打开文件，退出代码块时自动关闭；文本模式要显式写 `encoding="utf-8"`，否则会使用平台默认编码。`pathlib` 把路径当对象，拼接和取后缀都比字符串安全。

```python
from pathlib import Path

path = Path("data") / "reads.fastq"
with open(path, "r", encoding="utf-8") as handle:
    for line in handle:
        line = line.rstrip("\n")
        if line.startswith("@"):
            print(line)
```

| 需求 | 写法 |
| --- | --- |
| 创建路径 | `Path("data") / "reads.fq"` |
| 文件名与后缀 | `p.name`、`p.stem`、`p.suffix` |
| 上级目录 | `p.parent` |
| 判断存在与类型 | `p.exists()`、`p.is_file()`、`p.is_dir()` |
| 建目录 | `p.mkdir(parents=True, exist_ok=True)` |
| 查找文件 | `p.glob("*.fastq")`、`p.rglob("*.fastq")` |
| 读写小文件 | `p.read_text(encoding="utf-8")`、`p.write_text(text, encoding="utf-8")` |
| 绝对路径与大小 | `p.resolve()`、`p.stat().st_size` |
| 换后缀 | `p.with_suffix(".tsv")` |

读写 TSV 用 `csv` 模块最稳，字段里有制表符、引号或换行也不会错位：

```python
import csv

with open("samples.tsv", encoding="utf-8", newline="") as handle:
    rows = list(csv.DictReader(handle, delimiter="\t"))

with open("gc.tsv", "w", encoding="utf-8", newline="") as handle:
    writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
    writer.writerow(["sample", "gc"])
    writer.writerow(["S1", "0.41"])
```

FASTA 读取的要点是“标题行开新记录，序列行累加”；写回时先写标题，再写序列：

```python
genome = {}
name = None

with open("genome.fa", encoding="utf-8") as handle:
    for line in handle:
        line = line.strip()
        if line.startswith(">"):
            name = line[1:].split()[0]
            genome[name] = []
        elif line and name:
            genome[name].append(line)

genome = {key: "".join(chunks) for key, chunks in genome.items()}

with open("out.fa", "w", encoding="utf-8") as handle:
    for name, seq in genome.items():
        handle.write(f">{name}\n")
        handle.write(f"{seq}\n")
```

这段代码会把整个基因组建在内存里。基因组很大时改用逐条 `yield` 的生成器，写法见 A.7。

### A.5 函数与异常

函数用 `def` 定义；返回值用 `return`，没有 `return` 时返回 `None`。默认参数只在定义时求值一次，所以不要用可变对象当默认值。

```python
def gc_content(seq, *, ignore_n=True):
    """返回 GC 比例；ignore_n 为 True 时从分母中去掉 N。"""
    seq = seq.upper()
    if ignore_n:
        seq = seq.replace("N", "")
    if not seq:
        return 0.0
    return (seq.count("G") + seq.count("C")) / len(seq)

print(gc_content("ATGC"))
print(gc_content("ATGN", ignore_n=False))
```

`*` 后面的参数只能按关键字传，能避免调用处把布尔值传错位置。可变默认值的正确写法：

```python
def add_sample(name, samples=None):
    if samples is None:
        samples = []
    samples.append(name)
    return samples
```

异常处理只捕获你真正能处理的类型，其余让它带着栈信息失败：

| 异常 | 典型触发 |
| --- | --- |
| `ValueError` | `int("abc")`、值不在允许范围 |
| `TypeError` | `"a" + 1`、参数类型不对 |
| `KeyError` | `d["missing"]` |
| `IndexError` | `seq[100]` 越界 |
| `FileNotFoundError` | 路径不存在 |
| `ZeroDivisionError` | 除以 0 |
| `UnicodeDecodeError` | 用错编码读文件 |

```python
def parse_depth(text):
    try:
        depth = int(text)
    except ValueError as exc:
        raise ValueError(f"深度必须是整数，收到：{text!r}") from exc
    if depth < 0:
        raise ValueError("深度不能为负数")
    return depth

try:
    depth = parse_depth("30")
except ValueError as exc:
    print(f"跳过：{exc}")
else:
    print(f"深度：{depth}")
```

`raise ... from exc` 会保留原始异常链；`else` 只在 `try` 没有异常时执行；需要无论如何都执行的清理放 `finally`。

### A.6 NumPy / Pandas 最常用 30 个操作

NumPy 处理同类型数组与向量化计算，Pandas 处理带列名的表格。下面各 15 条，覆盖日常八成的读写、筛选与聚合。

| 目的 | NumPy 写法 | 说明 |
| --- | --- | --- |
| 创建数组 | `np.array([[1, 2], [3, 4]])` | 由 list 创建，元素类型自动推断 |
| 等差序列 | `np.arange(0, 10, 2)` | 不含终点，结果为 0、2、4、6、8 |
| 等距数字 | `np.linspace(0, 1, 5)` | 含终点，返回 5 个数 |
| 形状与类型 | `arr.shape`、`arr.dtype` | 维度元组与元素类型 |
| 全零与全一 | `np.zeros((2, 3))`、`np.ones(5)` | 默认 `float64`，可用 `dtype=int` |
| 变形 | `arr.reshape(2, -1)` | `-1` 表示自动推断该维长度 |
| 索引与切片 | `arr[0]`、`arr[:, 1:3]` | 多维切片用逗号分隔各维 |
| 布尔筛选 | `arr[arr > 0]` | 返回满足条件的一维数组 |
| 向量运算 | `arr * 2`、`a + b`、`np.sqrt(arr)` | 逐元素计算，不写循环 |
| 广播 | 形状 `(3, 1)` 与 `(1, 4)` 相加 | 结果为 `(3, 4)` |
| 聚合 | `arr.sum()`、`arr.mean(axis=0)` | `axis=0` 沿行方向聚合，得到每列统计量 |
| 条件选择 | `np.where(arr > 0, arr, 0)` | 条件为真取第二个参数，否则取第三个 |
| 去重计数 | `np.unique(arr, return_counts=True)` | 返回去重值与各自次数 |
| 缺失值 | `np.isnan(arr)`、`np.nanmean(arr)` | 浮点缺失用 `np.nan` 表示 |
| 文本读写 | `np.loadtxt("x.tsv", delimiter="\t")`、`np.savetxt("y.tsv", arr, delimiter="\t", fmt="%.4f")` | 适合纯数值矩阵 |

| 目的 | Pandas 写法 | 说明 |
| --- | --- | --- |
| 构造表 | `pd.DataFrame({"sample": ["S1"], "gc": [0.41]})` | 列名到列值的映射 |
| 读取 TSV | `pd.read_csv("x.tsv", sep="\t")` | 默认第一行是表头 |
| 写出 TSV | `df.to_csv("out.tsv", sep="\t", index=False)` | 不写行号 |
| 预览 | `df.head()`、`df.tail()` | 默认 5 行 |
| 结构 | `df.shape`、`df.columns`、`df.dtypes`、`df.describe()` | 行数列数、列名、类型与统计摘要 |
| 选列 | `df["gc"]`、`df[["sample", "gc"]]` | 单列是 Series，多列是 DataFrame |
| 选行列 | `df.loc[0, "gc"]`、`df.iloc[0, 1]` | `loc` 按标签，`iloc` 按位置 |
| 布尔筛选 | `df[df["gc"] > 0.4]` | 条件产生布尔 Series |
| 多条件 | `df[(df["gc"] > 0.4) & (df["len"] > 100)]` | 每个条件加括号，用 `&`、`\|`、`~` |
| 排序 | `df.sort_values("gc", ascending=False)` | 返回新表，不修改原表 |
| 新增列 | `df["gc_pct"] = df["gc"] * 100` | 按列整体运算 |
| 分组聚合 | `df.groupby("chrom")["depth"].mean()` | 每个染色体一个平均值 |
| 缺失值 | `df.isna().sum()`、`df.dropna()`、`df.fillna(0)` | 先统计，再决定删还是填 |
| 合并 | `pd.concat([a, b], ignore_index=True)`、`a.merge(b, on="sample", how="left")` | 纵向拼接与按键连接 |
| 计数与映射 | `df["chrom"].value_counts()`、`df["chrom"].map(mapping)` | 频数统计与按字典替换 |

### A.7 常用生物信息学代码片段

GC 含量：

```python
def gc_content(seq):
    seq = seq.upper().replace("N", "")
    if not seq:
        return 0.0
    return (seq.count("G") + seq.count("C")) / len(seq)

print(gc_content("ATGCGTACG"))
```

反向互补：

```python
COMPLEMENT = str.maketrans("ACGTacgt", "TGCAtgca")

def reverse_complement(seq):
    return seq.translate(COMPLEMENT)[::-1]

print(reverse_complement("ATGCGTACG"))   # CGTACGCAT
```

k-mer 计数：

```python
from collections import Counter

def count_kmers(seq, k):
    if k <= 0:
        raise ValueError("k 必须为正整数")
    seq = seq.upper()
    return Counter(seq[i:i + k] for i in range(len(seq) - k + 1))

print(count_kmers("ATGCGTACG", 3).most_common(3))
```

FASTA 生成器逐条读取，适合大文件：

```python
def read_fasta(path):
    name, chunks = None, []
    with open(path, encoding="utf-8") as handle:
        for line in handle:
            line = line.strip()
            if not line:
                continue
            if line.startswith(">"):
                if name is not None:
                    yield name, "".join(chunks)
                name = line[1:].split()[0]
                chunks = []
            else:
                chunks.append(line)
    if name is not None:
        yield name, "".join(chunks)
```

FASTQ 每条记录固定四行，质量值按 Phred+33 转换：

```python
def read_fastq(path):
    with open(path, encoding="utf-8") as handle:
        while True:
            header = handle.readline()
            if not header:
                break
            seq = handle.readline().strip()
            handle.readline()              # 跳过 "+" 行
            qual = handle.readline().strip()
            yield header[1:].strip(), seq, qual

def mean_quality(qual):
    return sum(ord(ch) - 33 for ch in qual) / len(qual)
```

以上片段只处理本书常见的 ACGT 与规范 FASTQ；遇到简并碱基、空行，或序列与质量串长度不等时，要先校验再分析。

## B 标准库速查

下面十个模块随 Python 一起安装，不需要 `pip install`。示例只保留核心调用，真实脚本还要加异常处理和参数校验。

### B.1 os：目录、路径与环境变量

`os` 提供与操作系统交互的接口，用来遍历目录、拼接路径、读写环境变量；组学场景中常用来批量扫描样本输出，或用环境变量限制线程数。

```python
import os
print(os.getcwd())
os.makedirs("results/qc", exist_ok=True)
for name in os.listdir("results/qc"):
    path = os.path.join("results/qc", name)
    if os.path.isfile(path):
        print(name, os.path.getsize(path))
```

### B.2 sys：命令行参数与解释器信息

`sys` 暴露解释器状态与命令行参数，适合写小脚本时接收输入文件；组学场景中常把样本路径与 k 值从命令行传给脚本。

```python
import sys
if len(sys.argv) != 3:
    sys.exit("用法：python gc.py <fasta> <k>")

fasta_path = sys.argv[1]
k = int(sys.argv[2])
print(f"读取 {fasta_path}，k={k}", file=sys.stderr)
```

### B.3 pathlib：面向对象的路径操作

`pathlib` 用对象表示路径，跨平台处理分隔符、后缀和目录创建；组学场景中常按样本建输出目录、批量查找 FASTQ 或 BAM。

```python
from pathlib import Path
run_dir = Path("results") / "run_001"
run_dir.mkdir(parents=True, exist_ok=True)

for bam in sorted(run_dir.glob("*.bam"), key=lambda path: path.name):
    print(bam.name, bam.stat().st_size)
(run_dir / "done.txt").write_text("ok\n", encoding="utf-8")
```

### B.4 json：读写配置与结构化结果

`json` 读写配置、参数和结构化结果；组学场景中常存流程配置、样本清单或工具的统计指标。它不支持注释，键必须用双引号。

```python
import json
config = {"sample": "S1", "threads": 8, "kmers": [21, 25, 31]}

with open("config.json", "w", encoding="utf-8") as handle:
    json.dump(config, handle, ensure_ascii=False, indent=2)
with open("config.json", encoding="utf-8") as handle:
    print(json.load(handle)["kmers"])
```

### B.5 re：文本模式匹配

`re` 用正则表达式匹配、查找和替换文本；组学场景中常解析 `chr7:55019017-55211628` 这类区域字符串、从文件名提取样本名，或检查 read 标题。固定 DNA 字面量优先用 `in` 与 `find`，正则是给模式用的。

```python
import re
region = "chr7:55019017-55211628"
match = re.search(r"chr(\w+):(\d+)-(\d+)", region)

if match:
    chrom, start, end = match.groups()
    print(chrom, int(start), int(end))
```

### B.6 datetime：日期与时间

`datetime` 处理日期、时间与时间差；组学场景中常给结果目录加时间戳、计算流程运行时长或解析样本采集日期。

```python
from datetime import datetime, timedelta
start = datetime.now()
print(start.strftime("%Y-%m-%d %H:%M:%S"))
deadline = start + timedelta(days=7)
print(deadline.date())
```

### B.7 logging：可控制的运行日志

`logging` 按级别记录运行信息，比 `print` 更容易开关和统一格式；组学场景中常把长流程的进度、跳过样本和警告写入日志文件。

```python
import logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)
logger = logging.getLogger(__name__)
logger.info("开始处理 %s", "S1")
logger.warning("样本 %s 的 reads 数偏低", "S1")
```

### B.8 subprocess：调用外部程序

`subprocess` 启动外部程序并读取返回值；组学场景中常用它调用 samtools、bcftools、bwa 等命令行工具。参数用列表传入，可以避免空格和通配符被 shell 解释。

```python
import subprocess
result = subprocess.run(
    ["samtools", "index", "alignments.bam"],
    check=True,
    capture_output=True,
    text=True,
)
print(result.returncode)
```

### B.9 csv：读写表格数据

`csv` 读写逗号或制表符分隔的表格，自动处理引号与换行；组学场景中常处理样本表、表达矩阵和注释表。

```python
import csv
with open("samples.tsv", encoding="utf-8", newline="") as handle:
    rows = list(csv.DictReader(handle, delimiter="\t"))
print(rows[0]["sample"])
with open("summary.tsv", "w", encoding="utf-8", newline="") as handle:
    writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
    writer.writerow(["sample", "reads"])
    writer.writerow(["S1", 1200])
```

### B.10 collections：Counter、defaultdict 与 deque

`collections` 提供针对常见数据结构的高效实现；组学场景中常用 `Counter` 数 k-mer、`defaultdict` 按染色体聚合覆盖度、`deque` 维护滑动窗口。

```python
from collections import Counter, defaultdict, deque
counts = Counter(["ATG", "ATG", "CGT"])
print(counts.most_common(1))
by_chrom = defaultdict(list)
by_chrom["chr1"].append(120)
print(dict(by_chrom))
window = deque(maxlen=3)
for base in "ACGT":
    window.append(base)
print("".join(window))
```

## C 术语表

表中英文按书中常见写法给出；不同工具对同一概念可能有细微差异，以工具文档为准。

| 中文术语 | English | 一句话解释 |
| --- | --- | --- |
| 测序读段 | read | 测序仪一次产出的一段连续碱基序列，长度从几十 bp 到数万 bp。 |
| 碱基 | base | DNA 或 RNA 序列中的单个字母，常见为 A、T、G、C，RNA 中用 U 代替 T。 |
| 基因组 | genome | 一个生物体或细胞全部遗传物质的总和。 |
| 染色体 | chromosome | 基因组中由 DNA 与蛋白质组成、独立复制和分配的单元。 |
| 重叠群 | contig | 组装得到的、内部没有 gap 的连续序列。 |
| 支架 | scaffold | 把 contig 按顺序与方向连接、中间用 gap 占位得到的更长序列。 |
| k-mer | k-mer | 长度为 k 的连续子串；长度 L 的序列有 L−k+1 个 k-mer。 |
| de Bruijn 图 | de Bruijn graph | 以 k-mer 为边或节点构建的有向图，是短读长组装的常用模型。 |
| 欧拉路径 | Eulerian path | 恰好经过图中每条边一次的路径，de Bruijn 图组装的目标就是找它。 |
| 覆盖度 | coverage | 读段总碱基数与基因组大小的比值，表示平均每个碱基被测了多少次。 |
| 测序深度 | sequencing depth | 某个位点被 read 覆盖的次数；全基因组平均值等于总碱基数除以基因组长度。 |
| N50 | N50 | 把组装片段按长度降序累加，累计长度首次达到总长一半时的片段长度。 |
| 分箱 | binning | 把混合测序数据中的序列按来源物种或基因组分组的过程。 |
| 四核苷酸频率 | TNF（tetranucleotide frequency） | 统计所有 4-mer 出现频率得到的 256 维向量，常用作序列组成特征。 |
| 独热编码 | one-hot encoding | 把离散类别编码成只有一个分量是 1、其余为 0 的向量。 |
| 高保真长读长 | HiFi（High-fidelity long reads） | PacBio 平台产生的高准确率长读长数据。 |
| FASTA | FASTA | 以 `>` 开头的标题行加多行序列组成的文本格式。 |
| FASTQ | FASTQ | 每条记录四行的文本格式，依次为标题、序列、加号行和逐碱基质量字符串。 |
| GFF | GFF（General Feature Format） | 用制表符分隔、描述基因组特征区间的注释格式，GFF3 是常用版本。 |
| GTF | GTF（Gene Transfer Format） | 基因注释常用的区间格式，与 GFF 类似，列含义有固定约定。 |
| VCF | VCF（Variant Call Format） | 记录变异位置、参考与替代碱基、基因型及过滤信息的文本格式。 |
| BED | BED（Browser Extensible Data） | 用 0-based 起点和半开区间终点描述基因组区间的文本格式。 |
| SAM | SAM（Sequence Alignment/Map） | 逐行记录 read 比对情况的文本格式，含位置、CIGAR、序列与质量。 |
| BAM | BAM（Binary Alignment/Map） | SAM 的压缩二进制格式，需 samtools 等工具读写。 |
| Phred 质量值 | Phred quality score | 用 Q = −10 × log10(P) 表示碱基判读错误概率，Q20 约 1%，Q30 约 0.1%。 |
| 接头 | adapter | 建库时连接在 DNA 片段两端的已知短序列，分析前通常需要去除。 |
| 参考基因组 | reference genome | 用于比对、注释与变异检测的物种标准序列。 |
| 比对 | alignment | 把 read 或序列与参考序列对应起来，并处理错配、插入和缺失。 |
| 变异检测 | variant calling | 从比对结果中识别 SNP、indel 等变异并给出基因型的流程。 |
| 单核苷酸多态性 | SNP | 单个碱基位置上的变异，通常要求在群体中达到一定频率。 |
| 插入缺失 | indel | 插入或删除一个或多个碱基的变异。 |
| 开放阅读框 | ORF | 从起始密码子开始、到终止密码子结束且中间无终止密码子的阅读框。 |
| 密码子 | codon | mRNA 上连续三个碱基组成、对应一个氨基酸或终止信号的单位。 |
| 模体 | motif | 序列中反复出现、可能具有调控或结合功能的短模式。 |
| 反向互补 | reverse complement | 把序列反向，再逐个碱基取互补：A 对 T，C 对 G。 |
| GC 含量 | GC content | 序列中 G 与 C 所占的比例，分母是否包含 N 要在方法中说明。 |
| 双端测序 | paired-end sequencing | 同一 DNA 片段两端各测一条 read，方向与间距提供额外信息。 |
| 质量控制 | quality control | 检查 read 长度、质量值、接头与污染，并决定是否过滤。 |
| 注释 | annotation | 给基因组序列标注基因、外显子、调控元件等特征的过程与结果。 |
| 转录组 | transcriptome | 一个样本或细胞中全部 RNA 转录本的总和。 |
| 表达矩阵 | expression matrix | 行是基因、列是样本、值为表达量的表格，也可以转置。 |
| 归一化 | normalization | 消除测序深度、基因长度、批次等系统差异，使样本之间可比。 |
| 组装 | assembly | 把 read 拼接成 contig、scaffold 或完整基因组的过程。 |
| 主成分分析 | PCA | 把高维数据投影到少数互不相关的主成分上，用于降维与可视化。 |
| 聚类 | clustering | 按相似性把样本、序列或基因分成若干组。 |
| 过拟合 | overfitting | 模型在训练集上表现好、在新数据上表现差的现象。 |
| 批次效应 | batch effect | 因实验批次、操作者、测序时间等非生物学因素造成的系统性差异。 |
| 特征 | feature | 描述样本或用于预测的输入变量，如 GC 含量、表达量。 |
| 标签 | label | 监督学习中样本的目标值或类别，如是否患病、物种名。 |
| 训练集 | training set | 用于拟合模型参数的数据子集。 |
| 测试集 | test set | 不参与训练、用于评估模型泛化能力的数据子集。 |
| 坐标体系 | coordinate system | 位置从 0 还是从 1 开始、终点是否包含的约定；BED 用 0-based 半开区间，GFF 用 1-based 闭区间。 |

## D 常见问题

下面八条覆盖安装、导入、编码、路径、Jupyter、包管理、绘图与引用。

| 问题 | 症状 | 原因 | 解决 |
| --- | --- | --- | --- |
| D.1 安装包失败 | `pip install` 报错退出，或停在下载；常见提示 `Could not find a version that satisfies the requirement`。 | 包名拼错、Python 版本不兼容、网络不可达、缺少编译工具，或没有权限写系统目录。 | 升级 pip（`python -m pip install --upgrade pip`）；核对包名与 Python 版本；网络慢时用镜像，例如 `python -m pip install -i https://pypi.tuna.tsinghua.edu.cn/simple 包名`；Windows 上遇到 C 编译错误优先找预编译 wheel 或改用 conda；权限不足时用虚拟环境或 `--user`。 |
| D.2 ModuleNotFoundError | `ModuleNotFoundError: No module named 'numpy'`；或在终端能导入，在 Jupyter 里不能。 | 包装进了另一个解释器；包名与导入名不同（`biopython` 对应 `Bio`，`scikit-learn` 对应 `sklearn`）；虚拟环境没有激活。 | 用 `python -c "import sys; print(sys.executable)"` 核对解释器；统一用 `python -m pip install 包名`；Jupyter 里用 `%pip install 包名` 后重启内核；导入名以官方文档为准。 |
| D.3 编码错误 | `UnicodeDecodeError: 'gbk' codec can't decode byte ...`；中文变乱码；导出的 CSV 用 Excel 打开乱码。 | Windows 默认编码不一定是 UTF-8；读写双方编码不一致；Excel 需要 BOM 才能识别 UTF-8。 | `open(..., encoding="utf-8")`；给 Excel 用时写 `encoding="utf-8-sig"`；终端输出异常时设 `PYTHONUTF8=1`（Python 3.7+）或调用 `sys.stdout.reconfigure(encoding="utf-8")`；不要用 `errors="ignore"` 掩盖问题。 |
| D.4 路径中有空格或反斜杠 | `FileNotFoundError`，路径在空格处被截断；或 `\t`、`\n` 被当成转义字符。 | 命令行参数没加引号；Python 普通字符串把反斜杠当转义；shell 把空格当分隔符。 | Python 里用原始字符串 `r"D:\data\chr 1.fa"` 或 `pathlib.Path("D:/data/chr 1.fa")`；命令行参数加引号；`subprocess.run([...])` 用列表传参，不要把路径拼进一个字符串。 |
| D.5 Jupyter 内核不对 | Jupyter 能打开，但 `import` 失败；内核菜单里没有刚创建的环境。 | Notebook 指向另一个 Python；目标环境没装 `ipykernel`；内核注册名与显示名混淆。 | 在目标环境安装 `ipykernel`（`python -m pip install ipykernel`），执行 `python -m ipykernel install --user --name bio --display-name "Python (bio)"`，重启 Jupyter 后在 Kernel 菜单选择对应内核；用 `import sys; print(sys.executable)` 核对。 |
| D.6 pip 与 conda 混用 | `conda list` 与 `pip list` 显示的版本不一致；装完一个包后另一个包坏掉；环境越来越大。 | pip 不读取 conda 的依赖约束，conda 也可能覆盖 pip 安装的文件；两个包管理器互不知道对方装了什么。 | 一个项目一个环境；优先 `conda install`，conda 没有时再用 pip；不要用管理员权限全局安装；混用后出现冲突就重建环境，不要在生产环境里反复修补。 |
| D.7 matplotlib 中文显示成方框 | 图中中文变成方框或空白，警告 `Glyph ... missing from font`；负号也显示异常。 | matplotlib 默认字体 DejaVu Sans 不含中文字形；所选字体没有安装。 | 在绘图脚本开头设置 `plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei", "PingFang SC", "Noto Sans CJK SC"]` 与 `plt.rcParams["axes.unicode_minus"] = False`；仍不行就确认字体已安装，或改用英文标签。 |
| D.8 如何引用本书代码 | 论文或报告里不知道如何标注代码来源，担心格式不规范。 | 本书代码是教学示例，正式引用需要书名、作者、版本与章节；直接复制长段代码还涉及许可。 | 在方法或致谢中注明“分析代码改编自本书第 X 章与附录 A.7（2026-11-29 版本）”，并按版权页补齐作者、书名、出版社与年份；查看版权页的许可范围，商用或大规模转载先联系作者；保留自己修改后的脚本与版本记录。 |

---
