# 快速开始指南

## 🚀 5 分钟上手

### 步骤 1: 安装依赖

```bash
cd wechat-favorites-export
pip install -r requirements.txt
```

### 步骤 2: 选择方案

| 方案 | 文件 | 适用场景 | 难度 |
|------|------|----------|------|
| **WeChatFerry** | `export_favorites.py` | 技术用户，想要完整自动化 | ⭐⭐⭐ |
| **剪贴板监听** | `manual_export.py` | 简单可靠，半自动 | ⭐ |
| **GUI 自动化** | `batch_export.py` | 不想手动复制 | ⭐⭐ |

### 步骤 3: 执行导出

#### 方案 A: WeChatFerry（推荐，如果可用）

```bash
# 1. 下载 WeChatFerry: https://github.com/lich0821/WeChatFerry/releases
# 2. 按说明注入 DLL 到微信
# 3. 运行导出
python export_favorites.py
```

#### 方案 B: 剪贴板监听（最简单）

```bash
# 安装额外依赖
pip install pyperclip keyboard

# 运行
python manual_export.py

# 然后在微信中逐条复制收藏内容
# 按 Ctrl+Q 完成导出
```

#### 方案 C: GUI 自动化

```bash
# 安装额外依赖
pip install pyautogui pygetwindow pillow

# 运行
python batch_export.py --max 50
```

### 步骤 4: 导入 IMA

```bash
# 安装依赖
pip install pyperclip

# 交互式导入
python import_to_ima.py --input output/favorites.json

# 然后打开 IMA (https://ima.qq.com) 逐条粘贴
```

## 📁 输出文件说明

```
output/
├── favorites.json      # 完整 JSON 数据
├── favorites.csv       # Excel 可打开的表格
├── favorites.xlsx      # Excel 格式
├── favorites.md        # Markdown 文档
└── item_0001.txt       # 单条内容文件
```

## ⚠️ 常见问题

### Q: WeChatFerry 连接失败？
A: 检查微信版本是否与 WeChatFerry 兼容，可能需要降级/升级微信。

### Q: 导出的内容是乱码？
A: 确保使用 UTF-8 编码打开文件。

### Q: 只想导出部分收藏？
A: 导出后手动筛选 JSON 文件，或修改脚本添加过滤条件。

### Q: 如何在 macOS 上使用？
A: WeChatFerry 仅支持 Windows。macOS 用户建议使用剪贴板方案或手动导出。

## 📞 需要帮助？

如果遇到问题，可以：
1. 查看各脚本的注释说明
2. 检查依赖是否安装完整
3. 确保微信 PC 版已登录
