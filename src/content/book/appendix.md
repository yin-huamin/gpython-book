---
order: 26
label: "附录"
name: "速查表、标准库、术语与常见问题"
part: 9
updated: "2026-11-29"
---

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
