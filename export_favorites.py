#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
微信收藏批量导出工具
使用 WeChatFerry 框架访问微信收藏数据

依赖：
    pip install wcferry pandas openpyxl

使用前：
    1. 安装 WeChatFerry (https://github.com/lich0821/WeChatFerry)
    2. 启动微信 PC 版并登录
    3. 确保 WeChatFerry DLL 已注入
"""

import os
import json
import time
from datetime import datetime
from pathlib import Path

try:
    from wcferry import Wcf
except ImportError:
    print("❌ 未找到 wcferry 模块，请先安装：pip install wcferry")
    exit(1)

try:
    import pandas as pd
except ImportError:
    print("❌ 未找到 pandas 模块，请先安装：pip install pandas")
    exit(1)


class WeChatFavoritesExporter:
    """微信收藏导出器"""
    
    def __init__(self, output_dir: str = "output"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.wcf = None
        self.favorites = []
        
    def connect(self) -> bool:
        """连接微信"""
        try:
            print("🔌 正在连接微信...")
            self.wcf = Wcf()
            
            # 检查是否已登录
            if not self.wcf.is_login():
                print("❌ 微信未登录，请先登录微信")
                return False
            
            user = self.wcf.get_self_wxid()
            print(f"✅ 已连接到微信：{user}")
            return True
            
        except Exception as e:
            print(f"❌ 连接失败：{e}")
            print("\n💡 提示：")
            print("   1. 确保已安装 WeChatFerry 并注入 DLL")
            print("   2. 确保微信 PC 版已启动并登录")
            print("   3. 检查微信版本是否与 WeChatFerry 兼容")
            return False
    
    def get_favorites(self) -> list:
        """获取收藏列表"""
        print("📚 正在获取收藏列表...")
        
        try:
            # 使用 wcferry 获取收藏
            # 注意：wcferry 的收藏 API 可能因版本而异
            favorites = self.wcf.get_favorites()
            
            if not favorites:
                print("⚠️ 未获取到收藏数据")
                return []
            
            print(f"✅ 获取到 {len(favorites)} 条收藏")
            return favorites
            
        except Exception as e:
            print(f"❌ 获取收藏失败：{e}")
            print("\n💡 如果 wcferry 不支持获取收藏，可以尝试以下替代方案：")
            print("   1. 使用 manual_export.py 半自动导出")
            print("   2. 手动从微信收藏逐条复制")
            return []
    
    def parse_favorite(self, fav: dict) -> dict:
        """解析单条收藏数据"""
        try:
            return {
                "id": fav.get("id", ""),
                "type": fav.get("type", ""),
                "title": fav.get("title", ""),
                "content": fav.get("content", ""),
                "create_time": fav.get("create_time", ""),
                "update_time": fav.get("update_time", ""),
                "source": fav.get("source", ""),
                "url": fav.get("url", ""),
            }
        except Exception as e:
            print(f"⚠️ 解析收藏失败：{e}")
            return {}
    
    def export_json(self, data: list, filename: str = "favorites.json"):
        """导出为 JSON"""
        filepath = self.output_dir / filename
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        print(f"✅ 已导出 JSON: {filepath}")
    
    def export_csv(self, data: list, filename: str = "favorites.csv"):
        """导出为 CSV"""
        filepath = self.output_dir / filename
        df = pd.DataFrame(data)
        df.to_csv(filepath, index=False, encoding="utf-8-sig")
        print(f"✅ 已导出 CSV: {filepath}")
    
    def export_excel(self, data: list, filename: str = "favorites.xlsx"):
        """导出为 Excel"""
        filepath = self.output_dir / filename
        df = pd.DataFrame(data)
        df.to_excel(filepath, index=False, engine="openpyxl")
        print(f"✅ 已导出 Excel: {filepath}")
    
    def export_markdown(self, data: list, filename: str = "favorites.md"):
        """导出为 Markdown"""
        filepath = self.output_dir / filename
        with open(filepath, "w", encoding="utf-8") as f:
            f.write("# 微信收藏导出\n\n")
            f.write(f"导出时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            f.write(f"共 {len(data)} 条收藏\n\n")
            f.write("---\n\n")
            
            for i, item in enumerate(data, 1):
                f.write(f"## {i}. {item.get('title', '无标题')}\n\n")
                f.write(f"- 类型：{item.get('type', '')}\n")
                f.write(f"- 时间：{item.get('create_time', '')}\n")
                if item.get('url'):
                    f.write(f"- 链接：{item.get('url')}\n")
                f.write(f"\n**内容：**\n\n{item.get('content', '')}\n\n")
                f.write("---\n\n")
        
        print(f"✅ 已导出 Markdown: {filepath}")
    
    def close(self):
        """关闭连接"""
        if self.wcf:
            self.wcf.close()
            print("👋 已断开微信连接")


def main():
    """主函数"""
    print("=" * 60)
    print("微信收藏批量导出工具")
    print("=" * 60)
    print()
    
    exporter = WeChatFavoritesExporter()
    
    # 连接微信
    if not exporter.connect():
        return
    
    try:
        # 获取收藏
        favorites_raw = exporter.get_favorites()
        
        if not favorites_raw:
            print("\n⚠️ 没有收藏数据可导出")
            return
        
        # 解析收藏数据
        favorites = []
        for fav in favorites_raw:
            parsed = exporter.parse_favorite(fav)
            if parsed:
                favorites.append(parsed)
        
        # 导出为不同格式
        print("\n📥 开始导出...")
        exporter.export_json(favorites)
        exporter.export_csv(favorites)
        exporter.export_excel(favorites)
        exporter.export_markdown(favorites)
        
        print("\n" + "=" * 60)
        print("✅ 导出完成！")
        print(f"📁 输出目录：{exporter.output_dir.absolute()}")
        print("=" * 60)
        
    except KeyboardInterrupt:
        print("\n⚠️ 用户中断")
    except Exception as e:
        print(f"\n❌ 导出失败：{e}")
    finally:
        exporter.close()


if __name__ == "__main__":
    main()
