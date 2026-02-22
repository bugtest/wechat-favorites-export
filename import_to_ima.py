#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
将导出的微信收藏导入到 IMA

使用方法：
    python import_to_ima.py --input output/favorites.json
"""

import os
import json
import time
import argparse
from pathlib import Path
from datetime import datetime

try:
    import pyperclip
except ImportError:
    print("❌ 未找到 pyperclip 模块，请先安装：pip install pyperclip")
    exit(1)


def load_favorites(input_path: str) -> list:
    """加载导出的收藏数据"""
    path = Path(input_path)
    
    if not path.exists():
        print(f"❌ 文件不存在：{path}")
        return []
    
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    
    print(f"✅ 加载了 {len(data)} 条收藏")
    return data


def copy_to_clipboard(text: str):
    """复制到剪贴板"""
    pyperclip.copy(text)


def import_interactive(favorites: list, delay: float = 2.0):
    """交互式导入（手动粘贴）"""
    print("=" * 60)
    print("微信收藏导入 IMA（交互式）")
    print("=" * 60)
    print()
    print("📋 操作步骤：")
    print("   1. 打开 IMA (https://ima.qq.com)")
    print("   2. 创建新的知识库或笔记")
    print("   3. 按 Enter 开始导入")
    print("   4. 每条内容会自动复制到剪贴板，手动粘贴到 IMA")
    print("   5. 按 Ctrl+C 退出")
    print()
    
    input("按 Enter 开始...")
    print()
    
    for i, item in enumerate(favorites, 1):
        title = item.get("title", f"收藏 {i}")
        content = item.get("content", "")
        
        # 组合内容
        full_content = f"# {title}\n\n{content}"
        
        print(f"[{i}/{len(favorites)}] {title[:50]}...")
        
        # 复制到剪贴板
        copy_to_clipboard(full_content)
        print(f"    ✅ 已复制到剪贴板，请粘贴到 IMA")
        
        # 等待用户确认
        time.sleep(delay)
    
    print()
    print("=" * 60)
    print("✅ 导入完成！")
    print("=" * 60)


def export_ima_format(favorites: list, output_path: str = "ima_import.json"):
    """导出为 IMA 可能的导入格式"""
    # IMA 目前可能不支持直接导入，但保留此函数以备将来使用
    ima_data = {
        "version": "1.0",
        "export_time": datetime.now().isoformat(),
        "source": "wechat_favorites",
        "items": []
    }
    
    for item in favorites:
        ima_item = {
            "type": "note",
            "title": item.get("title", "无标题"),
            "content": item.get("content", ""),
            "tags": ["微信收藏"],
            "created_at": item.get("create_time", ""),
        }
        ima_data["items"].append(ima_item)
    
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(ima_data, f, ensure_ascii=False, indent=2)
    
    print(f"✅ 已导出 IMA 格式：{output_path}")
    print("⚠️ 注意：IMA 目前可能不支持直接导入，需要手动复制粘贴")


def main():
    parser = argparse.ArgumentParser(description="微信收藏导入 IMA 工具")
    parser.add_argument("--input", "-i", required=True, help="输入的收藏 JSON 文件")
    parser.add_argument("--output", "-o", default="ima_import.json", help="输出的 IMA 格式文件")
    parser.add_argument("--mode", "-m", choices=["interactive", "format"], default="interactive",
                       help="导入模式：interactive=交互式，format=仅转换格式")
    parser.add_argument("--delay", "-d", type=float, default=2.0, help="每条之间的延迟（秒）")
    
    args = parser.parse_args()
    
    # 加载数据
    favorites = load_favorites(args.input)
    
    if not favorites:
        return
    
    if args.mode == "format":
        export_ima_format(favorites, args.output)
    else:
        export_ima_format(favorites, args.output)  # 同时生成格式文件
        print()
        import_interactive(favorites, args.delay)


if __name__ == "__main__":
    main()
