#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
微信收藏半自动导出工具（剪贴板方式）

当 WeChatFerry 不可用时使用此方案。
原理：监听剪贴板，手动在微信中复制收藏内容，自动保存。

使用方法：
    1. 运行此脚本
    2. 在微信中打开收藏，逐条复制 (Ctrl+C)
    3. 脚本会自动检测剪贴板变化并保存
    4. 按 Ctrl+Q 退出
"""

import os
import json
import time
import hashlib
from datetime import datetime
from pathlib import Path

try:
    import pyperclip
except ImportError:
    print("❌ 未找到 pyperclip 模块，请先安装：pip install pyperclip")
    exit(1)

try:
    import keyboard
except ImportError:
    print("❌ 未找到 keyboard 模块，请先安装：pip install keyboard")
    print("💡 或使用替代方案：修改代码使用 keyboard 的其他库")
    exit(1)


class ClipboardExporter:
    """剪贴板监听导出器"""
    
    def __init__(self, output_dir: str = "output_manual"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.items = []
        self.last_content = ""
        self.last_hash = ""
        self.running = True
        
    def get_hash(self, content: str) -> str:
        """计算内容哈希"""
        return hashlib.md5(content.encode()).hexdigest()
    
    def save_item(self, content: str):
        """保存单条内容"""
        item = {
            "index": len(self.items) + 1,
            "content": content,
            "timestamp": datetime.now().isoformat(),
        }
        self.items.append(item)
        
        # 同时保存为单独文件
        filename = f"item_{item['index']:04d}.txt"
        filepath = self.output_dir / filename
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)
        
        print(f"✅ 已保存第 {item['index']} 条 (长度：{len(content)})")
    
    def export_all(self):
        """导出所有内容"""
        if not self.items:
            print("⚠️ 没有保存任何内容")
            return
        
        # 导出为 JSON
        json_path = self.output_dir / "all_favorites.json"
        with open(json_path, "w", encoding="utf-8") as f:
            json.dump(self.items, f, ensure_ascii=False, indent=2)
        print(f"✅ 已导出汇总文件：{json_path}")
        
        # 导出为 Markdown
        md_path = self.output_dir / "all_favorites.md"
        with open(md_path, "w", encoding="utf-8") as f:
            f.write("# 微信收藏导出（剪贴板方式）\n\n")
            f.write(f"导出时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"共 {len(self.items)} 条\n\n")
            f.write("---\n\n")
            
            for item in self.items:
                f.write(f"## {item['index']}. 收藏内容\n\n")
                f.write(f"时间：{item['timestamp']}\n\n")
                f.write(f"```\n{item['content']}\n```\n\n")
                f.write("---\n\n")
        
        print(f"✅ 已导出 Markdown: {md_path}")
    
    def run(self):
        """运行监听"""
        print("=" * 60)
        print("微信收藏半自动导出工具（剪贴板监听）")
        print("=" * 60)
        print()
        print("📋 使用说明：")
        print("   1. 打开微信 PC 版，进入收藏列表")
        print("   2. 逐条打开收藏，按 Ctrl+C 复制")
        print("   3. 脚本会自动检测并保存")
        print("   4. 按 Ctrl+Q 退出并导出")
        print()
        print("🎯 开始监听剪贴板...")
        print()
        
        # 注册退出快捷键
        keyboard.add_hotkey('ctrl+q', self.stop)
        
        try:
            while self.running:
                try:
                    content = pyperclip.paste()
                    
                    if content and content != self.last_content:
                        current_hash = self.get_hash(content)
                        
                        # 避免重复保存相同内容
                        if current_hash != self.last_hash:
                            self.save_item(content)
                            self.last_content = content
                            self.last_hash = current_hash
                    
                    time.sleep(0.5)  # 0.5 秒检查一次
                    
                except Exception as e:
                    print(f"⚠️ 读取剪贴板失败：{e}")
                    time.sleep(1)
                    
        except KeyboardInterrupt:
            print("\n⚠️ 用户中断")
        finally:
            self.export_all()
    
    def stop(self):
        """停止监听"""
        print("\n🛑 正在停止...")
        self.running = False


def main():
    """主函数"""
    exporter = ClipboardExporter()
    exporter.run()


if __name__ == "__main__":
    main()
