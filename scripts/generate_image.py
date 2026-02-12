#!/usr/bin/env python3
"""
通过 Replicate API 生成图片
使用模型: prunaai/z-image-turbo
"""

import sys
import os
import requests

def generate_image(prompt: str, api_token: str = None) -> str:
    """
    使用 Replicate API 生成图片
    
    Args:
        prompt: 图片生成提示词
        api_token: Replicate API Token（可选，优先使用环境变量）
    
    Returns:
        生成图片的 URL
    """
    # 获取 API Token
    token = api_token or os.environ.get('REPLICATE_API_TOKEN')
    if not token:
        raise ValueError("请设置 REPLICATE_API_TOKEN 环境变量或传入 api_token")
    
    # Replicate API 端点
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
        "Prefer": "wait"
    }
    
    # 智能检测比例要求
    width, height = 1024, 768  # 默认 4:3
    if "1:1" in prompt or "正方形" in prompt or "square" in prompt.lower():
        width, height = 1024, 1024
        # 从提示词中移除比例关键词
        prompt = prompt.replace("1:1", "").replace("正方形", "").replace("square", "").strip()
    elif "16:9" in prompt or " widescreen" in prompt.lower():
        width, height = 1024, 576
        prompt = prompt.replace("16:9", "").replace("widescreen", "").strip()
    elif "9:16" in prompt or "竖屏" in prompt or "portrait" in prompt.lower():
        width, height = 576, 1024
        prompt = prompt.replace("9:16", "").replace("竖屏", "").replace("portrait", "").strip()
    
    # 创建预测请求 - z-image-turbo 高清参数
    data = {
        "input": {
            "width": width,
            "height": height,
            "prompt": prompt,
            "go_fast": False,
            "output_format": "jpg",
            "guidance_scale": 0,
            "output_quality": 80,
            "num_inference_steps": 8
        }
    }
    
    # 提交生成任务 - 使用 z-image-turbo 模型 (同步等待模式)
    url = "https://api.replicate.com/v1/models/prunaai/z-image-turbo/predictions"
    response = requests.post(url, headers=headers, json=data)
    response.raise_for_status()
    prediction = response.json()
    
    # Prefer: wait 模式下直接返回结果
    if prediction.get("status") == "succeeded":
        output = prediction["output"]
        if isinstance(output, list) and len(output) > 0:
            return output[0]
        return output
    else:
        raise RuntimeError(f"生成失败: {prediction.get('error', 'Unknown error')}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("用法: python generate_image.py '提示词' [api_token]", file=sys.stderr)
        sys.exit(1)
    
    prompt = sys.argv[1]
    api_token = sys.argv[2] if len(sys.argv) > 2 else None
    
    try:
        image_url = generate_image(prompt, api_token)
        sys.stdout.write(image_url + "\n")
        sys.stdout.flush()
    except Exception as e:
        print(f"错误: {e}", file=sys.stderr)
        sys.exit(1)
