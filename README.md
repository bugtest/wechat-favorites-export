# 微信收藏批量导出工具

## 前置条件

### 1. 安装 WeChatFerry

```bash
# 下载 WeChatFerry
# 访问：https://github.com/lich0821/WeChatFerry/releases
# 下载最新版本的 ZIP 文件并解压
```

### 2. 确认微信版本

WeChatFerry 需要特定版本的微信（通常是最新版或指定版本）
- 打开微信 PC 版 → 设置 → 关于微信
- 查看版本号，对照 WeChatFerry 支持的版本

### 3. 安装 Python 依赖

```bash
cd wechat-favorites-export
pip install -r requirements.txt
```

## 使用方法

```bash
# 1. 先启动微信 PC 版并登录
# 2. 确保 WeChatFerry 的 DLL 已注入（按 WeChatFerry 说明操作）
# 3. 运行导出脚本
python export_favorites.py

# 导出结果保存在 ./output/ 目录
```

## 输出格式

- `favorites.json` - 完整的收藏数据（JSON 格式）
- `favorites.csv` - 表格格式，方便导入其他工具
- `output/` - 附件文件（图片、文件等）

## 注意事项

⚠️ **风险提示：**
- 使用第三方工具存在账号风险，请谨慎使用
- 建议先小号测试
- 不要频繁操作，避免被风控

⚠️ **兼容性：**
- 仅支持 Windows 版微信
- 需要特定微信版本
- macOS/Linux 无法使用此方案

## 替代方案

如果 WeChatFerry 不可用，参考 `manual_export.py` 使用半自动方式。
