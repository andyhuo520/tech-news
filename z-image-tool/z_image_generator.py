#!/usr/bin/env python3
"""
Z-Image-Turbo 模型调用脚本
用于OpenClaw集成
"""

import os
import sys
import json
import base64
import requests
from datetime import datetime

# 配置
MODELSCOPE_TOKEN = os.environ.get('MODELSCOPE_API_TOKEN', 'ms-68e62f4e-cdc0-444a-baac-0a32c5820ebf')
MODEL_ID = 'Tongyi-MAI/Z-Image-Turbo'
API_BASE = 'https://api-inference.modelscope.cn/v1'

def generate_image(prompt: str, **kwargs) -> dict:
    """
    调用Z-Image-Turbo生成图片
    
    参数:
        prompt: 图片描述提示词
        **kwargs: 其他参数（如size, num_images等）
    
    返回:
        dict: 包含图片URL或base64数据的字典
    """
    
    headers = {
        'Authorization': f'Bearer {MODELSCOPE_TOKEN}',
        'Content-Type': 'application/json',
    }
    
    # 构建请求数据
    data = {
        'model': MODEL_ID,
        'prompt': prompt,
        **kwargs
    }
    
    try:
        response = requests.post(
            f'{API_BASE}/images/generations',
            headers=headers,
            json=data,
            timeout=120
        )
        
        if response.status_code == 200:
            result = response.json()
            return {
                'success': True,
                'images': result.get('data', []),
                'created': datetime.now().isoformat()
            }
        else:
            return {
                'success': False,
                'error': f'API错误: {response.status_code} - {response.text}'
            }
            
    except Exception as e:
        return {
            'success': False,
            'error': f'请求失败: {str(e)}'
        }

def main():
    """测试调用"""
    if len(sys.argv) < 2:
        print("用法: python z_image_generator.py <prompt>")
        print("示例: python z_image_generator.py '一只在草地上奔跑的白色小猫'")
        sys.exit(1)
    
    prompt = sys.argv[1]
    print(f"正在生成图片: {prompt}")
    
    result = generate_image(prompt)
    
    if result['success']:
        print("✅ 生成成功!")
        if 'images' in result:
            for i, img in enumerate(result['images']):
                if isinstance(img, dict):
                    print(f"图片 {i+1}: {img.get('url', img.get('b64_json', 'Unknown'))}")
                else:
                    print(f"图片 {i+1}: {img}")
    else:
        print(f"❌ 生成失败: {result['error']}")

if __name__ == '__main__':
    main()
