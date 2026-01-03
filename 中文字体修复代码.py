#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
matplotlib中文字体设置和检测工具
"""

import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import pandas as pd
import numpy as np
import warnings
warnings.filterwarnings('ignore')

def check_system_fonts():
    """检查系统可用字体"""
    print("=== 系统中文字体检测 ===")
    
    # 获取所有字体
    all_fonts = [f.name for f in fm.fontManager.ttflist]
    
    # 常见中文字体
    chinese_fonts = [
        'SimHei',           # 黑体
        'Microsoft YaHei', # 微软雅黑
        'SimSun',           # 宋体
        'KaiTi',            # 楷体
        'FangSong',         # 仿宋
        'Arial Unicode MS',
        'DejaVu Sans',
        'Noto Sans CJK SC',
        'WenQuanYi Micro Hei',
        'PingFang SC',      # 苹果系统
        'Hiragino Sans GB'  # 苹果系统
    ]
    
    available_chinese = []
    for font in chinese_fonts:
        if font in all_fonts:
            available_chinese.append(font)
            print(f"✓ {font}")
        else:
            print(f"✗ {font}")
    
    print(f"\n找到可用中文字体: {len(available_chinese)}个")
    return available_chinese

def setup_matplotlib_font():
    """设置matplotlib中文字体"""
    print("\n=== 设置matplotlib中文字体 ===")
    
    # 方法1: 尝试使用TTF字体文件
    font_path = setup_font_from_file()
    if font_path:
        return font_path
    
    # 方法2: 检查可用字体
    available_fonts = check_system_fonts()
    
    if not available_fonts:
        print("警告: 未找到中文字体，尝试下载...")
        download_path = download_chinese_font()
        if download_path:
            return setup_font_from_file(download_path)
        return None
    
    # 选择最佳字体
    font_preferences = [
        'Microsoft YaHei',  # Windows首选
        'SimHei',          # 黑体
        'PingFang SC',     # macOS
        'Noto Sans CJK SC', # Linux
        'SimSun',          # 宋体
        'DejaVu Sans'      # 备用
    ]
    
    selected_font = None
    for font in font_preferences:
        if font in available_fonts:
            selected_font = font
            break
    
    if not selected_font:
        selected_font = available_fonts[0]
    
    print(f"选择字体: {selected_font}")
    
    # 设置matplotlib参数
    plt.rcParams['font.sans-serif'] = [selected_font] + [f for f in font_preferences if f != selected_font]
    plt.rcParams['axes.unicode_minus'] = False
    plt.rcParams['font.family'] = ['sans-serif']
    
    return selected_font

def setup_font_from_file(font_path=None):
    """从TTF/OTF字体文件设置字体"""
    import os
    
    if not font_path:
        # 检查常见字体位置
        possible_paths = [
            # Windows
            'C:/Windows/Fonts/msyh.ttc',      # 微软雅黑
            'C:/Windows/Fonts/simhei.ttf',     # 黑体
            'C:/Windows/Fonts/simsun.ttc',     # 宋体
            # 用户字体目录
            os.path.expanduser('~/.matplotlib/fonts/SimHei.ttf'),
            os.path.expanduser('~/.matplotlib/fonts/SourceHanSansSC.otf'),
            # macOS
            '/System/Library/Fonts/PingFang.ttc',
            '/System/Library/Fonts/STHeiti Light.ttc',
            # Linux
            '/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc',
            '/usr/share/fonts/truetype/wqy/wqy-microhei.ttc',
        ]
        
        for path in possible_paths:
            if os.path.exists(path):
                font_path = path
                print(f"找到字体文件: {font_path}")
                break
    
    if font_path and os.path.exists(font_path):
        try:
            # 创建字体属性
            font_prop = fm.FontProperties(fname=font_path)
            
            # 设置为默认字体
            plt.rcParams['font.family'] = [font_prop.get_name()]
            plt.rcParams['axes.unicode_minus'] = False
            
            print(f"已加载字体文件: {os.path.basename(font_path)}")
            return font_path
            
        except Exception as e:
            print(f"加载字体文件失败: {e}")
            return None
    
    return None

def download_chinese_font():
    """下载中文字体（备选方案）"""
    try:
        import requests
        import os
        import shutil
        
        # 多个字体源
        font_sources = [
            {
                'url': "https://github.com/StellarCN/scp_zh/blob/master/fonts/SimHei.ttf?raw=true",
                'name': 'SimHei'
            },
            {
                'url': "https://gitee.com/mirrors/simhei/raw/master/SimHei.ttf",
                'name': 'SimHei_Gitee'
            },
            {
                'url': "https://github.com/adobe-fonts/source-han-sans/raw/release/OTF/SimplifiedChinese/SourceHanSansSC-Regular.otf",
                'name': 'SourceHanSansSC'
            }
        ]
        
        font_dir = os.path.expanduser("~/.matplotlib/fonts")
        os.makedirs(font_dir, exist_ok=True)
        
        for font_source in font_sources:
            try:
                font_path = os.path.join(font_dir, f"{font_source['name']}.{'otf' if font_source['name'] == 'SourceHanSansSC' else 'ttf'}")
                
                if not os.path.exists(font_path):
                    print(f"正在下载{font_source['name']}字体...")
                    response = requests.get(font_source['url'], stream=True, timeout=30)
                    response.raise_for_status()
                    
                    with open(font_path, 'wb') as f:
                        shutil.copyfileobj(response.raw, f)
                    
                    print(f"字体{font_source['name']}下载完成!")
                
                # 重建字体缓存
                fm._rebuild()
                return font_path
                
            except Exception as e:
                print(f"下载{font_source['name']}失败: {e}")
                continue
        
        print("所有字体源都下载失败")
        return None
        
    except Exception as e:
        print(f"字体下载失败: {e}")
        return None

def test_chinese_display():
    """测试中文显示效果"""
    print("\n=== 测试中文显示 ===")
    
    try:
        fig, axes = plt.subplots(2, 2, figsize=(12, 10))
        
        # 检查是否有字体文件路径
        font_path = setup_font_from_file()
        font_prop = fm.FontProperties(fname=font_path) if font_path else None
        
        # 测试1: 简单标题
        if font_prop:
            axes[0, 0].text(0.5, 0.5, '中文测试', ha='center', va='center', fontsize=20, fontproperties=font_prop)
            axes[0, 0].set_title('标题测试：中文显示', fontproperties=font_prop)
        else:
            axes[0, 0].text(0.5, 0.5, '中文测试', ha='center', va='center', fontsize=20)
            axes[0, 0].set_title('标题测试：中文显示')
        axes[0, 0].grid(True)
        
        # 测试2: 柱状图
        categories = ['环翠区', '文登区', '荣成市', '乳山市', '临港区']
        values = [120, 85, 95, 70, 45]
        axes[0, 1].bar(categories, values, color='skyblue')
        axes[0, 1].set_title('各区域业务量对比', fontproperties=font_prop if font_prop else None)
        axes[0, 1].tick_params(axis='x', rotation=45)
        
        # 为x轴标签设置字体
        if font_prop:
            axes[0, 1].set_xticklabels(categories, fontproperties=font_prop)
        
        # 测试3: 饼图
        labels = ['22-25岁', '26-30岁', '31-35岁', '36-40岁', '40岁以上']
        sizes = [15, 35, 25, 15, 10]
        axes[1, 0].pie(sizes, labels=labels, autopct='%1.1f%%', startangle=90)
        axes[1, 0].set_title('年龄分布占比', fontproperties=font_prop if font_prop else None)
        
        # 为饼图标签设置字体
        if font_prop:
            for text in axes[1, 0].texts[1:]:  # 跳过百分比标签
                text.set_fontproperties(font_prop)
        
        # 测试4: 时间序列
        dates = pd.date_range('2024-01-01', periods=30, freq='D')
        values = np.random.randint(50, 150, 30)
        axes[1, 1].plot(dates, values, 'b-', linewidth=2)
        axes[1, 1].set_title('业务量时间序列', fontproperties=font_prop if font_prop else None)
        axes[1, 1].set_ylabel('业务量（件）', fontproperties=font_prop if font_prop else None)
        axes[1, 1].grid(True)
        
        plt.tight_layout()
        plt.savefig('中文字体测试.png', dpi=100, bbox_inches='tight')
        plt.show()
        
        print("✓ 中文显示测试完成！")
        print("✓ 已保存测试图片: 中文字体测试.png")
        if font_path:
            print(f"✓ 使用字体文件: {font_path}")
        
    except Exception as e:
        print(f"✗ 中文显示测试失败: {e}")
        print("请尝试以下解决方案:")
        print("1. 重启Jupyter内核")
        print("2. 手动下载并放置TTF字体文件")
        print("3. 检查字体文件路径是否正确")

def create_font_setup_code():
    """生成字体设置代码"""
    code = '''
# ===== matplotlib中文字体TTF字体文件设置代码 =====
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import os

# 方法1: 使用TTF字体文件（最可靠）
def setup_chinese_font_with_file(font_path=None):
    """使用TTF字体文件设置中文字体"""
    import os
    
    if not font_path:
        # 自动查找字体文件
        possible_paths = [
            # Windows
            'C:/Windows/Fonts/msyh.ttc',      # 微软雅黑
            'C:/Windows/Fonts/simhei.ttf',     # 黑体
            'C:/Windows/Fonts/simsun.ttc',     # 宋体
            # 用户字体目录
            os.path.expanduser('~/.matplotlib/fonts/SimHei.ttf'),
            os.path.expanduser('~/.matplotlib/fonts/SourceHanSansSC.otf'),
            # macOS
            '/System/Library/Fonts/PingFang.ttc',
            '/System/Library/Fonts/STHeiti Light.ttc',
            # Linux
            '/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc',
            '/usr/share/fonts/truetype/wqy/wqy-microhei.ttc',
        ]
        
        for path in possible_paths:
            if os.path.exists(path):
                font_path = path
                break
    
    if font_path and os.path.exists(font_path):
        try:
            font_prop = fm.FontProperties(fname=font_path)
            plt.rcParams['font.family'] = [font_prop.get_name()]
            plt.rcParams['axes.unicode_minus'] = False
            print(f"已加载字体文件: {os.path.basename(font_path)}")
            return font_prop
        except Exception as e:
            print(f"加载字体文件失败: {e}")
            return None
    else:
        print("未找到字体文件，请指定font_path参数")
        return None

# 方法2: 系统字体设置
def setup_chinese_font():
    """设置系统中文字体"""
    plt.rcParams['font.sans-serif'] = [
        'Microsoft YaHei',  # Windows
        'PingFang SC',      # macOS  
        'Noto Sans CJK SC', # Linux
        'SimHei',          # 黑体
        'SimSun',          # 宋体
        'DejaVu Sans'      # 备用
    ]
    plt.rcParams['axes.unicode_minus'] = False
    plt.rcParams['font.family'] = ['sans-serif']
    print("系统中文字体设置完成！")

# 方法3: 在绘图时使用字体属性
def plot_with_chinese_font():
    """绘图时使用中文字体"""
    font_prop = setup_chinese_font_with_file()
    
    if font_prop:
        plt.figure(figsize=(10, 6))
        plt.title('中文标题测试', fontproperties=font_prop, fontsize=16)
        plt.xlabel('中文X轴标签', fontproperties=font_prop)
        plt.ylabel('中文Y轴标签', fontproperties=font_prop)
        
        # 测试数据
        x = ['一月', '二月', '三月', '四月', '五月']
        y = [20, 35, 30, 45, 40]
        plt.bar(x, y)
        
        # 为x轴标签设置字体
        plt.xticks(fontproperties=font_prop)
        
        plt.text(0.5, 25, '中文文本测试', fontproperties=font_prop, fontsize=12)
        plt.show()
    else:
        print("字体设置失败，使用系统默认设置")
        setup_chinese_font()

# 使用示例:
# 选项1: 使用TTF文件（推荐）
font_prop = setup_chinese_font_with_file()

# 选项2: 使用系统字体
# setup_chinese_font()

# 选项3: 完整测试
# plot_with_chinese_font()
'''
    
    with open('matplotlib中文字体设置代码.py', 'w', encoding='utf-8') as f:
        f.write(code)
    
    print("✓ 已生成字体设置代码文件: matplotlib中文字体设置代码.py")

if __name__ == "__main__":
    print("matplotlib中文字体TTF字体修复工具")
    print("=" * 50)
    
    # 设置中文字体
    selected_font = setup_matplotlib_font()
    
    if selected_font:
        # 测试显示效果
        test_chinese_display()
        
        # 生成设置代码
        create_font_setup_code()
        
        print(f"\n=== 使用说明 ===")
        if os.path.exists(selected_font):
            print(f"1. 已加载字体文件: {selected_font}")
            print(f"2. 在Jupyter Notebook中运行: font_prop = setup_chinese_font_with_file('{selected_font}')")
        else:
            print(f"1. 已选择系统字体: {selected_font}")
            print(f"2. 在Jupyter Notebook中运行: setup_chinese_font()")
        print(f"3. 如果仍有问题，查看生成的设置代码文件")
    else:
        print("字体设置失败，请手动下载TTF字体文件")
        print("推荐字体下载地址:")
        print("- https://github.com/adobe-fonts/source-han-sans")
        print("- https://github.com/StellarCN/scp_zh")