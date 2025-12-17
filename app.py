
import streamlit as st
import time
import random

# 设置网页配置（标题、图标等）
st.set_page_config(
    page_title="Python 圣诞树",
    page_icon="🎄",
    layout="centered"
)

# 自定义 CSS 样式，让背景变黑，树居中，并增加发光效果
st.markdown(
    """
    <style>
    .stApp {
        background-color: #0e1117;
    }
    .tree-container {
        font-family: 'Courier New', Courier, monospace;
        white-space: pre;
        text-align: center;
        font-weight: bold;
        line-height: 1.2;
        font-size: 20px;
    }
    .star {
        color: #FFD700;
        text-shadow: 0 0 10px #FFD700;
        font-size: 40px;
    }
    .leaf {
        color: #2E8B57;
        text-shadow: 0 0 5px #2E8B57;
    }
    .trunk {
        color: #8B4513;
    }
    /* 彩灯样式 */
    .red-light { color: #FF0000; text-shadow: 0 0 8px #FF0000; }
    .yellow-light { color: #FFFF00; text-shadow: 0 0 8px #FFFF00; }
    .blue-light { color: #00FFFF; text-shadow: 0 0 8px #00FFFF; }
    .purple-light { color: #FF00FF; text-shadow: 0 0 8px #FF00FF; }
    </style>
    """,
    unsafe_allow_html=True
)

def generate_tree_html(height=15):
    """
    生成圣诞树的 HTML 字符串
    """
    html = '<div class="tree-container">'
    
    # 1. 树顶的星星
    html += '<div class="star">★</div>'
    
    # 2. 树叶部分
    lights = ['red-light', 'yellow-light', 'blue-light', 'purple-light']
    symbols = ['o', '*', '+', '•']
    
    for i in range(height):
        # 每一层的宽度
        width = i * 2 + 1
        line_content = ""
        
        for _ in range(width):
            # 随机决定是画叶子还是画彩灯 (15% 概率是灯)
            if random.random() < 0.15:
                color_class = random.choice(lights)
                symbol = random.choice(symbols)
                line_content += f'<span class="{color_class}">{symbol}</span>'
            else:
                # 不同的绿色字符增加层次感
                leaf_char = random.choice(['#', '&', '@'])
                line_content += f'<span class="leaf">{leaf_char}</span>'
        
        html += f'<div>{line_content}</div>'
    
    # 3. 树干部分
    trunk_width = 3
    trunk_height = 4
    for _ in range(trunk_height):
        trunk_line = '<span class="trunk">' + '|' * trunk_width + '</span>'
        html += f'<div>{trunk_line}</div>'
        
    html += '<div style="color:white; margin-top:20px;">🎄 Merry Christmas! 🎄</div>'
    html += '</div>'
    
    return html

# --- 主程序逻辑 ---

st.title("🎄 你的专属 Web 圣诞树")

# 侧边栏控制器
st.sidebar.header("设置")
tree_height = st.sidebar.slider("树的高度", 10, 25, 18)
speed = st.sidebar.slider("闪烁速度 (秒)", 0.1, 1.0, 0.5)
run_animation = st.sidebar.checkbox("开启闪烁动画", value=True)

# 开启飘雪特效
st.snow()

# 创建一个空容器用于持续更新动画
placeholder = st.empty()

if run_animation:
    # 动画循环
    while True:
        tree_html = generate_tree_html(height=tree_height)
        placeholder.markdown(tree_html, unsafe_allow_html=True)
        time.sleep(speed)
else:
    # 静态展示
    tree_html = generate_tree_html(height=tree_height)
    placeholder.markdown(tree_html, unsafe_allow_html=True)