# 缤纷智慧学生公寓系统 V4.0

[English](README.md) | [简体中文](README.zh-CN.md)

一个使用 Python 编写的命令行学生公寓管理系统，用于管理学生信息与七类宿舍申请事务。
程序提供彩色终端输出、逐项输入校验，并可在浏览器中打开宿舍公约页面。

本项目是 Java 版
[Colorful Smart Apartment System V4.0](https://github.com/Leo-Li77/Colorful-Smart-Apartment-System-Version-4.0.git)
的 Python 移植版本。包结构、类职责与菜单行为均沿用原 V4.0 架构；按照 Python 惯例，
包名与模块名改为小写。

## 功能特性

- 一步完成"新增学生并开启申请"
- 通过学号为已有学生开启新的申请
- 更新申请状态：撤销、成功或失败
- 显示单个学生的申请列表或全部学生的申请列表
- 在默认浏览器中打开宿舍公约 HTML 页面
- 按学号排序全部学生（选择排序，与原版一致）
- 按学号删除学生记录
- 按姓名搜索学生
- 将全部学生记录保存为 JSON 文件，并可再次加载
- 使用 ANSI 转义序列实现彩色终端输出
- 对姓名、学号、手机号和菜单选项进行严格校验

## 技术栈

- Python 3.10+（使用 `match` 语句，仅依赖标准库，无第三方依赖）
- ANSI 转义序列实现终端颜色
- `webbrowser` 模块打开 HTML 公约页面

## 项目结构

```
colorful_smart_student_apartment_system_v4.0/
├── main.py                  # 入口：python main.py
├── pyproject.toml           # 打包配置与控制台命令
├── README.md                # 英文文档
├── README.zh-CN.md          # 中文文档
├── .gitignore
├── driver/
│   ├── __init__.py
│   └── driver.py            # 主菜单循环与功能分发
├── files/
│   ├── __init__.py
│   └── accommodation_notice.html
├── function_store/
│   ├── __init__.py
│   ├── color_store.py       # ANSI 颜色工具
│   ├── functions.py         # 学生查找工具
│   └── super_driver.py      # 学生仓库与九个功能
├── student/
│   ├── __init__.py
│   └── student_apartment.py # 学生模型与申请状态
└── validations/
    ├── __init__.py
    └── validation.py        # 输入校验规则
```

| Python 模块 | 对应 Java 类 | 职责 |
| --- | --- | --- |
| `driver/driver.py` | `Driver` | 程序入口、主菜单、功能分发 |
| `function_store/super_driver.py` | `SuperDriver` | 学生仓库与全部九个功能 |
| `function_store/functions.py` | `Functions` | 学生列表查找工具 |
| `function_store/color_store.py` | `ColorStore` | 彩色控制台文本 |
| `student/student_apartment.py` | `StudentApartment` | 学生数据与七项申请状态 |
| `validations/validation.py` | `Validation` | 各输入字段的校验 |

## 环境要求

- Python 3.10 或更高版本
- 支持 ANSI 颜色的终端。Windows Terminal、PowerShell 7 和 VS Code 集成终端可直接使用；
  旧版 `cmd.exe` 可能把颜色转义码原样显示出来。

## 快速开始

在项目根目录直接运行：

```bash
python main.py
```

或安装为包后运行：

```bash
pip install -e .
colorful-apartment
```

## 使用说明

启动后在主菜单选择操作。首次使用必须先执行选项 1 添加学生，或用选项 11 加载已有数据，
否则其它功能会提示"请先添加学生"。

| 选项 | 功能 |
| --- | --- |
| `0` | 退出程序 |
| `1` | 新增学生并开启申请 |
| `2` | 为已有学生开启申请 |
| `3` | 更新申请状态 |
| `4` | 显示指定学生的申请列表 |
| `5` | 显示全部学生的申请列表 |
| `6` | 在浏览器中打开宿舍公约 |
| `7` | 按学号排序并显示全部学生 |
| `8` | 从列表中删除学生 |
| `9` | 按姓名搜索学生 |
| `10` | 将全部学生记录保存到 JSON 文件 |
| `11` | 从 JSON 文件加载学生记录 |

所有操作都会在输入非法时给出红色提示并重新询问，直到输入合法为止。

## 申请状态码

每名学生有七项申请，外加一个宿舍公约槽位。状态以整数保存，显示时转换为文字：

| 状态码 | 含义 |
| --- | --- |
| `0` | 未开始（Not in Progress） |
| `1` | 进行中（In Progress） |
| `2` | 办理成功（Processing Succeeded） |
| `3` | 办理失败（Processing Failed） |

新增学生的所有申请默认均为"未开始"；只有处于"进行中"的申请才能被更新。

## 校验规则

| 字段 | 规则 |
| --- | --- |
| 姓名 | 去除首尾空格后至少 2 个字符 |
| 学号 | 恰好 12 位、全部为数字、且未注册过 |
| 手机号 | 恰好 11 位、全部为数字 |
| 菜单选项 | 在提示范围内的整数 |

## 数据持久化

选项 10 和 11 使用标准库 `json` 模块，将学生仓库快照保存到当前工作目录下的
`students.json`，或从该文件恢复。文件内容是一组学生记录：

```json
[
  {
    "name": "Alice Li",
    "studentID": "123456789012",
    "phoneNumber": "13800138000",
    "iterms": [0, 0, 2, 0, 0, 0, 0, 0]
  }
]
```

- 保存会用当前列表覆盖文件。
- 加载会用文件内容整体替换内存中的列表，并提示加载的记录数量。
- 文件不存在、格式错误或记录结构非法时会给出红色提示，且不会改动当前内存数据。

## 移植说明

- 包名改为小写并直接放在项目根目录（`Driver` → `driver`）；类名与方法名保持与 Java 版
  完全一致，便于两份代码逐行对照。
- `Driver.main` 对应 `driver.py` 中的 `main()`，并在根目录提供 `main.py` 作为启动入口。
- 选项 6 直接打开随包分发的 HTML 文件，不再复制到临时目录。
- 提示语、配色、菜单文本、选择排序算法与状态流转规则均保持不变。

## 版本历史

- V1.0：[Smart Apartment System V1.0](https://github.com/Leo-Li77/Smart-Apartment-System-Verion-1.0.git)
- V2.0：[Smart Apartment System V2.0](https://github.com/Leo-Li77/Smart-Apartment-System-Version-2.0.git)
- V2.5：[Smart Apartment System V2.5](https://github.com/Leo-Li77/Smart-Apartment-System-Version-2.5-.git)
- V3.0：[Smart Apartment System V3.0](https://github.com/Leo-Li77/Smart-Apartment-System-Version-3.0.git)
- V4.0（Java 版）：[Colorful Smart Apartment System V4.0](https://github.com/Leo-Li77/Colorful-Smart-Apartment-System-Version-4.0.git)
- V4.0（Python 版）：本仓库

V4.0 的主要变化：全新的底层架构、基于姓名的搜索、用包组织源文件、大量输入校验以保证
稳定性、更丰富的颜色并将错误信息统一为红色、优化继承关系并去除冗余代码。

## 团队分工（Java V4.0）

- **Leo Li**：主题确定、项目结构、代码编写、测试与调试、视频指导、README 编写
- **Janser Zhou**：视频拍摄、程序测试、问题反馈
- **Ethan Tian**：视频剪辑、程序测试、问题反馈

V4.0 发布日期：2025-12-09。
