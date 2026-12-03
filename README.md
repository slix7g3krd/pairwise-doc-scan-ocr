# pairwise-doc-scan-ocr

## 领域

应用开发

## 主题

文档扫描与 OCR 对齐

## 说明

页面按统一画幅、结果按页序号、坐标按提交时快照。

## 目录

- `ai/__init__.py`
- `ai/docscan.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_docscan.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
