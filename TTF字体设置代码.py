
# ===== TTF字体设置代码 =====
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import os

def setup_chinese_font():
    """设置中文字体"""
    font_path = "C:/Windows/Fonts/msyh.ttc"

    if font_path and os.path.exists(font_path):
        font_prop = fm.FontProperties(fname=font_path)
        plt.rcParams['font.family'] = [font_prop.get_name()]
        plt.rcParams['axes.unicode_minus'] = False
        print(f"已加载字体: {os.path.basename(font_path)}")
        return font_prop
    else:
        print("字体文件不存在")
        return None

# 使用方法:
# font_prop = setup_chinese_font()
# plt.title('中文标题', fontproperties=font_prop)
