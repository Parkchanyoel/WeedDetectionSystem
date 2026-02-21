import gradio as gr
import numpy as np
import os
import time
from utils.detection import WeedDetector
from utils.database import init_db, insert_record, get_recent_records

# 初始化数据库
init_db()

# 初始化检测器（这里用模拟版本，后续可替换为真实模型）
detector = WeedDetector()

def process_image(image, area):
    """
    处理上传图像
    image: numpy array
    area: 用户输入的实地面积（平方米）
    """
    if image is None:
        return None, "请先上传图像", ""
    
    # 复制一份，避免修改原图
    img_copy = image.copy()
    
    # 检测
    annotated_img, weed_count, density = detector.detect(img_copy)
    
    # 根据用户输入的实地面积重新计算密度
    if area > 0:
        density = weed_count / area
    else:
        density = 0
    
    # 生成统计信息文本
    stats = f"杂草数量: {weed_count} 株\n密度: {density:.2f} 株/m²"
    
    # 插入数据库记录（图片名用时间戳）
    img_name = f"img_{int(time.time())}.jpg"
    insert_record(img_name, weed_count, density)
    
    # 获取最近历史
    history = get_recent_records()
    history_text = "\n".join([f"{h[0]}: {h[1]} weeds, {h[2]:.2f}/m² at {h[3]}" for h in history])
    
    return annotated_img, stats, history_text

# 构建Gradio界面
with gr.Blocks(title="农作物杂草检测系统", theme=gr.themes.Soft()) as demo:
    gr.Markdown("# 🌾 基于YOLOv8的农作物杂草检测系统")
    gr.Markdown("上传农田图像，系统自动识别杂草并统计数量与密度。")
    
    with gr.Row():
        with gr.Column(scale=1):
            # 输入区域
            image_input = gr.Image(type="numpy", label="上传图像")
            area_input = gr.Number(value=10.0, label="实地面积（平方米）", info="请输入图像对应的实际面积")
            model_choice = gr.Dropdown(
                choices=["YOLOv8n (轻量)", "YOLOv8s (标准)", "YOLOv8m (高精度)"],
                value="YOLOv8s (标准)",
                label="选择模型版本"
            )
            detect_btn = gr.Button("开始检测", variant="primary", size="lg")
        
        with gr.Column(scale=1):
            # 输出区域
            image_output = gr.Image(type="numpy", label="检测结果")
            stats_output = gr.Textbox(label="统计信息", lines=3)
    
    gr.Markdown("### 📋 最近检测记录")
    history_output = gr.Textbox(label="历史记录", lines=6, interactive=False)
    
    # 绑定按钮点击事件
    detect_btn.click(
        fn=process_image,
        inputs=[image_input, area_input],
        outputs=[image_output, stats_output, history_output]
    )
    
    gr.Markdown("---")
    gr.Markdown("📌 提示：当前为演示版本，检测结果为模拟数据。正式版本将集成真实YOLOv8模型。")

if __name__ == "__main__":
    demo.launch(server_name="127.0.0.1", server_port=7860, share=False)