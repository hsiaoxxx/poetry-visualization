import streamlit as st
import streamlit.components.v1 as components
import os

# 1. 配置
st.set_page_config(page_title="中国诗歌可视化", layout="wide")

# 2. 侧边栏
st.sidebar.title("导航")
selection = st.sidebar.radio(
    "去往",
    ["首页", "分布图", "文脉图", "意象图", "大唐气象", "宋朝主题", "桑基图"]
)

# 3. 文件路径配置（使用英文文件名）
file_paths = {
    "分布图": "visualization/poet_distribution.html",
    "文脉图": "visualization/emotion_timeline.html",
    "意象图": "visualization/imagery_network.html",
    "大唐气象": "visualization/tang_poetry.html",
    "宋朝主题": "visualization/song_dynasty.svg",
    "桑基图": "visualization/sankey.html"
}

# 4. 显示逻辑
if selection == "首页":
    st.title("中国诗歌可视化平台")
    st.markdown("""
    这是一个综合性的中国诗歌数据分析可视化平台，包含以下模块：

    - **分布图**：历代诗人地理分布变迁
    - **文脉图**：诗歌情感基调的历史演变  
    - **意象图**：诗词核心意象的关联网络
    - **大唐气象**：唐代诗歌词频特征分析
    - **宋朝主题**：宋代诗歌主题分布（SVG矢量图）
    - **桑基图**：数据流向关系图谱
    """)
elif selection == "宋朝主题":
    # SVG 文件特殊处理
    file_path = file_paths[selection]
    if os.path.exists(file_path):
        with open(file_path, 'r', encoding='utf-8') as f:
            svg_content = f.read()
            # 使用 st.components.v1.html 嵌入 SVG
            components.html(svg_content, height=800, scrolling=True)
    else:
        st.error(f"❌ 文件未找到: {file_path}")
        st.info(f"当前工作目录: {os.getcwd()}")
else:
    # 处理 HTML 文件
    file_path = file_paths[selection]
    if os.path.exists(file_path):
        with open(file_path, 'r', encoding='utf-8') as f:
            html_content = f.read()
            components.html(html_content, height=800, scrolling=True)
    else:
        st.error(f"❌ 文件未找到: {file_path}")
        st.info(f"当前工作目录: {os.getcwd()}")

# 5. 页脚信息
st.sidebar.markdown("---")
st.sidebar.caption("© 中国诗歌可视化平台")
st.sidebar.caption("基于历代诗词数据分析")