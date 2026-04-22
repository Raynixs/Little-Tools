# Bilibili BV号和AV号互转工具

一个简单的Python工具，用于在Bilibili的BV号和AV号之间进行相互转换。

## 功能特性

- ✅ BV号转AV号
- ✅ AV号转BV号
- ✅ 支持命令行参数模式
- ✅ 支持交互式输入模式
- ✅ 详细的错误提示

## 安装要求

- Python 3.6+

## 使用方法

### 1. 命令行模式

直接在命令行中传入BV号或AV号作为参数：

```bash
# BV号转AV号
python bilibili_converter.py BV1xx411c7mQ

# AV号转BV号
python bilibili_converter.py av1

# 直接使用数字转换为BV号
python bilibili_converter.py 12345678
```

### 2. 交互模式

不传入参数时，进入交互模式：

```bash
python bilibili_converter.py
```

在交互模式中，您可以：

- 输入BV号（如 `BV1xx411c7mQ`）
- 输入AV号（如 `av1` 或直接输入数字 `1`）
- 输入 `exit` 退出程序

## 示例

### BV号转AV号

```
$ python bilibili_converter.py BV1xx411c7mQ
av1
```

### AV号转BV号

```
$ python bilibili_converter.py av1
BV1xx411c7mQ
```

### 交互模式示例

```
$ python bilibili_converter.py
Bilibili BV号和AV号互转工具
==============================
输入格式：
  BV号：BV1xx411c7mQ
  AV号：av12345678 或 12345678
输入 'exit' 退出程序
==============================
请输入BV号或AV号：BV1GJ411x7hx
转换结果：av170001

请输入BV号或AV号：av170001
转换结果：BV1GJ411x7hx

请输入BV号或AV号：exit
程序已退出
```

## 许可证

本项目采用 MIT 许可证。详见 LICENSE 文件。
