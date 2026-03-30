# 项目代码说明

这是“上市公司年报问答系统”的代码目录，重点展示项目的主链路、模块划分和复现入口。

## 主链路

```text
年报 PDF
  -> 文本抽取 / 表格抽取
  -> 结构化结果整理
  -> 大宽表构建
  -> 问题分类
  -> 关键词抽取
  -> SQL 生成 / 文本召回
  -> 答案编排
  -> 评测
```

## 关键文件

- `main.py`：全流程入口，串起数据准备、分类、关键词、SQL 和答案生成。
- `generate_answer_with_classify.py`：负责分类、关键词抽取、SQL 生成和不同题型答案调度。
- `preprocess.py` / `pdf_util.py`：负责 PDF 文本与表格抽取。
- `company_table.py`：把多张结构化表合并成便于查询的大宽表。
- `type1.py`：事实查询类问题处理。
- `type2.py`：统计计算类问题处理。
- `test_score.py`：按题型计算最终评测得分。
- `config/cfg.py`：本地路径、checkpoint 和模型目录配置。

## 目录结构

```text
大模型综合项目二/
├── config/
├── image/
├── lora/
├── ptuning/
├── xpdf/
├── main.py
├── preprocess.py
├── generate_answer_with_classify.py
├── company_table.py
├── test_score.py
└── requirements.txt
```

## 环境准备

```bash
pip install -r requirements.txt
```

依赖包括：

- `camelot-py`
- `ghostscript`
- `pdfplumber`
- `transformers`
- `langchain`
- `fastbm25`
- `loguru`

## 配置方式

公开版仓库已把硬编码服务器路径改成“默认相对路径 + 环境变量覆盖”的方式。

如需自定义路径，可以设置：

```bash
export LEGAL_QA_BASE_DIR=/your/project/root
export LEGAL_QA_CLASSIFY_CKPT=/your/checkpoints/classify
export LEGAL_QA_NL2SQL_CKPT=/your/checkpoints/nl2sql
export LEGAL_QA_KEYWORDS_CKPT=/your/checkpoints/keywords
export LEGAL_QA_LLM_MODEL_DIR=/your/models/chatglm2-6b
```

Windows PowerShell 示例：

```powershell
$env:LEGAL_QA_BASE_DIR = "C:\\path\\to\\repo\\大模型综合项目二"
```

## 运行入口

完整流程：

```bash
python main.py
```

评测：

```bash
python test_score.py
```

## 公开仓库未包含的资源

为了保证仓库可推送、可浏览、可维护，以下大体积资源默认不提交：

- 原始年报 PDF
- 预训练模型权重
- P-Tuning / LoRA checkpoint
- 中间输出与日志

如果要完整复现，请自行准备这些资源并放到对应目录。
