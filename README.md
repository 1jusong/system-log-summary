# 系统日志统计小工具

按级别统计文本日志中的 INFO、WARNING 和 ERROR。适合练习读取文件、处理命令行参数和进行分支协作。

## 运行

需要 Python 3.9 或更高版本，无需安装第三方库。进入项目所在文件夹，然后运行：

```sh
python log_summary.py sample.log
```

如果你的电脑把 Python 命令配置为 `python3` 或 `py`，请使用对应命令。

```text
INFO: 2
WARNING: 1
ERROR: 1
SKIPPED: 1
```

### 按级别筛选

使用 `--level` 只输出指定级别的计数，支持 `INFO`、`WARNING` 和 `ERROR`，参数不区分大小写。省略该参数时仍显示全部计数和 `SKIPPED`。

```sh
python log_summary.py sample.log --level ERROR
```

样例输出为 `ERROR: 1`。

## 输入格式

输入是 UTF-8 文本，每行第一个以空白隔开的字段是级别，后面可以跟日志内容。空行会被忽略，级别无法识别的非空行计入 SKIPPED。`sample.log` 使用虚构数据，供运行和测试。

## 运行测试

在项目目录运行标准库自带的测试工具：

```sh
python -m unittest -v
```

测试覆盖正常日志、空白行、未知级别和空文件。
