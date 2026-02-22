#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
微信收藏批量导出（PyAutoGUI 自动化版）

此脚本使用 GUI 自动化模拟操作微信 PC 版。
需要微信 PC 版在运行状态。

依赖：
    pip install pyautogui pygetwindow pillow

注意：
    - 仅适用于 Windows
    - 运行期间不要操作鼠标键盘
    - 可能需要调整坐标以适应你的屏幕分辨率
"""

import os
import time
import json
from datetime import datetime
from pathlib import Path

try:
    import pyautogui
    import pygetwindow as gw
except ImportError:
    print("❌ 缺少依赖，请安装：pip install pyautogui pygetwindow pillow")
    exit(1)


class WeChatAutoExporter:
    """微信收藏自动导出器"""
    
    def __init__(self, output_dir: str = "output_auto"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.items = []
        
        # 配置（可能需要根据你的屏幕调整）
        self.config = {
            "wechat_window_title": "微信",
            "delay_between_ops": 0.5,
            "scroll_per_item": -200,  # 负值向下滚动
        }
        
    def find_wechat_window(self):
        """查找微信窗口"""
        windows = gw.getWindowsWithTitle(self.config["wechat_window_title"])
        if windows:
            return windows[0]
        return None
    
    def open_favorites_panel(self):
        """打开收藏面板"""
        print("📂 正在打开收藏面板...")
        
        # 方法 1: 使用快捷键 Ctrl+6 (微信收藏快捷键)
        pyautogui.hotkey("ctrl", "6")
        time.sleep(1)
        
        # 方法 2: 如果快捷键无效，尝试点击侧边栏收藏图标
        # 需要根据实际位置调整坐标
        # pyautogui.click(x=50, y=200)
        
        print("✅ 请确认收藏面板已打开")
        time.sleep(2)
    
    def export_current_item(self, index: int):
        """导出当前选中的收藏项"""
        # 复制当前内容
        pyautogui.hotkey("ctrl", "a")  # 全选
        time.sleep(0.3)
        pyautogui.hotkey("ctrl", "c")  # 复制
        time.sleep(0.3)
        
        # 这里需要从剪贴板读取内容
        # 由于 pyautogui 不直接支持剪贴板，需要额外库
        try:
            import pyperclip
            content = pyperclip.paste()
            
            item = {
                "index": index,
                "content": content,
                "timestamp": datetime.now().isoformat(),
            }
            self.items.append(item)
            
            # 保存为文件
            filepath = self.output_dir / f"item_{index:04d}.txt"
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(content)
            
            print(f"✅ 已导出第 {index} 条")
            return True
            
        except Exception as e:
            print(f"⚠️ 导出失败：{e}")
            return False
    
    def navigate_to_next(self):
        """导航到下一条收藏"""
        # 按向下箭头
        pyautogui.press("down")
        time.sleep(self.config["delay_between_ops"])
    
    def run(self, max_items: int = 100):
        """运行导出"""
        print("=" * 60)
        print("微信收藏自动导出工具（GUI 自动化）")
        print("=" * 60)
        print()
        print("⚠️  注意事项：")
        print("   - 运行期间不要操作鼠标键盘")
        print("   - 确保微信 PC 版已打开并登录")
        print("   - 按 Ctrl+C 可随时中断")
        print()
        
        # 检查微信窗口
        window = self.find_wechat_window()
        if not window:
            print("❌ 未找到微信窗口，请先打开微信")
            return
        
        print(f"✅ 找到微信窗口：{window.title}")
        window.activate()
        time.sleep(1)
        
        # 打开收藏面板
        self.open_favorites_panel()
        
        # 开始导出
        print()
        print("🚀 开始导出...")
        print()
        
        try:
            for i in range(1, max_items + 1):
                # 导航到 item
                if i > 1:
                    self.navigate_to_next()
                
                # 导出当前 item
                if not self.export_current_item(i):
                    break
                
                time.sleep(self.config["delay_between_ops"])
            
            # 保存汇总
            self.save_summary()
            
        except KeyboardInterrupt:
            print("\n⚠️  用户中断")
            self.save_summary()
        
        print()
        print("=" * 60)
        print(f"✅ 导出完成！共 {len(self.items)} 条")
        print(f"📁 输出目录：{self.output_dir.absolute()}")
        print("=" * 60)
    
    def save_summary(self):
        """保存汇总文件"""
        if not self.items:
            return
        
        summary_path = self.output_dir / "summary.json"
        with open(summary_path, "w", encoding="utf-8") as f:
            json.dump({
                "export_time": datetime.now().isoformat(),
                "total_items": len(self.items),
                "items": self.items
            }, f, ensure_ascii=False, indent=2)
        
        print(f"✅ 已保存汇总：{summary_path}")


def main():
    import argparse
    
    parser = argparse.ArgumentParser(description="微信收藏自动导出工具")
    parser.add_argument("--max", "-m", type=int, default=100, help="最大导出数量")
    parser.add_argument("--output", "-o", default="output_auto", help="输出目录")
    
    args = parser.parse_args()
    
    exporter = WeChatAutoExporter(args.output)
    exporter.run(args.max)


if __name__ == "__main__":
    # 安全提示
    print("⚠️  此脚本将自动控制鼠标键盘，请确保：")
    print("   1. 已关闭其他重要窗口")
    print("   2. 微信 PC 版已登录")
    print("   3. 准备好按 Ctrl+C 中断")
    print()
    
    confirm = input("确认继续？(y/n): ")
    if confirm.lower() != "y":
        print("已取消")
        exit(0)
    
    main()
