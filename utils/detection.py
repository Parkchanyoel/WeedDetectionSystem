import numpy as np
import cv2
import random

class WeedDetector:
    def __init__(self, model_path=None):
        # 真实模型可在这里加载
        self.model_path = model_path
        print("模拟检测器已初始化，将返回随机结果")
    
    def detect(self, image):
        """
        输入：numpy 数组 (H, W, 3)
        输出：带标注的图像，杂草数量，密度（假设面积为10平方米）
        """
        # 模拟检测框（随机生成一些框）
        h, w = image.shape[:2]
        num_weeds = random.randint(0, 20)
        for _ in range(num_weeds):
            x1 = random.randint(0, w-50)
            y1 = random.randint(0, h-50)
            x2 = x1 + random.randint(30, 80)
            y2 = y1 + random.randint(30, 80)
            cv2.rectangle(image, (x1, y1), (x2, y2), (0, 255, 0), 2)
            cv2.putText(image, f"weed", (x1, y1-5), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)
        
        # 计算密度（假设图像对应实地面积10平方米，可改为参数）
        area = 10.0  # 平方米
        density = num_weeds / area
        
        return image, num_weeds, density