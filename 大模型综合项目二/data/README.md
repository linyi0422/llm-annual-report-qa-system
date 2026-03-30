# Data Directory Note

本目录在公开仓库中默认不提交原始数据、模型权重和中间产物。

公开版仓库会排除以下内容：

- 原始年报 PDF
- 预训练模型
- 训练输出和 checkpoint
- 中间生成文件与日志

如果需要本地复现，请自行准备并放入对应目录，例如：

- `data/pdf_docs/`
- `data/pretrained_models/`
- `data/test/`

同时根据本机环境调整 `config/cfg.py` 中的路径配置。
