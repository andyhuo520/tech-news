#!/usr/bin/env python3
"""
Z-Image-Turbo 直接API调用
绕过ModelScope SDK依赖问题
"""

import os
import sys
import json
import base64
import requests
from datetime import datetime
from PIL import Image
from io import BytesIO

# 配置
TOKEN = 'ms-68e62f4e-cdc0-444a-baac-0a32c5820ebf'
API_URL = 'https://api-inference.modelscope.cn/v1/images/generations'

def generate_image(prompt: str, size: str = "1024x1024", num_images: int = 1) -> dict:
    """直接调用API生成图片"""
    
    headers = {
        'Authorization': f'Bearer {TOKEN}',
        'Content-Type': 'application/json',
    }
    
    # 解析尺寸
    width, height = map(int, size.split('x'))
    
    data = {
        'model': 'Tongyi-MAI/Z-Image-Turbo',
        'prompt': prompt,
        'n': num_images,
        'size': f'{width}x{height}'
    }
    
    print(f"📡 正在调用ModelScope API...")
    print(f"📝 提示词: {prompt}")
    
    try:
        response = requests.post(
            API_URL,
            headers=headers,
            json=data,
            timeout=120
        )
        
        print(f"📊 响应状态: {response.status_code}")
        
        if response.status_code == 200:
            result = response.json()
            print(f"✅ API调用成功!")
            return {
                'success': True,
                'data': result.get('data', []),
                'created': datetime.now().isoformat()
            }
        else:
            error_msg = f"API错误 {response.status_code}: {response.text[:200]}"
            print(f"❌ {error_msg}")
            return {'success': False, 'error': error_msg}
            
    except Exception as e:
        error_msg = f"请求失败: {str(e)}"
        print(f"❌ {error_msg}")
        return {'success': False, 'error': error_msg}

def save_images(result: dict, output_dir: str = "./output") -> list:
    """保存图片到文件"""
    if not result.get('success'):
        return []
    
    os.makedirs(output_dir, exist_ok=True)
    saved_files = []
    
    for i, img_data in enumerate(result.get('data', [])):
        try:
            if 'url' in img_data:
                # 如果返回的是URL，下载图片
                img_response = requests.get(img_data['url'])
                img = Image.open(BytesIO(img_response.content))
            elif 'b64_json' in img_data:
                # 如果返回的是base64，解码
                img_data_bytes = base64.b64decode(img_data['b64_json'])
                img = Image.open(BytesIO(img_data_bytes))
            else:
                print(f"⚠️ 未知图片格式: {img_data.keys()}")
                continue
            
            # 保存图片
            timestamp = result['created'].replace(':', '-').replace('.', '-')
            filename = f"{output_dir}/z_image_{timestamp}_{i+1}.png"
            img.save(filename, 'PNG')
            saved_files.append(filename)
            print(f"💾 已保存: {filename}")
            
        except Exception as e:
            print(f"❌ 保存图片失败: {e}")
    
    return saved_files

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("""
Z-Image-Turbo 直接API调用

用法:
  python direct_api.py "<提示词>" [--size <尺寸>] [--num <数量>]

示例:
  python direct_api.py "一只在草地上奔跑的白色小猫"
  python direct_api.py "未来城市" --size 512x512 --num 4
        """)
        sys.exit(1)
    
    # 解析参数
    prompt = sys.argv[1]
    size = "1024x1024"
    num = 1
    
    i = 2
    while i < len(sys.argv):
        if sys.argv[i] == "--size" and i+1 < len(sys.argv):
            size = sys.argv[i+1]
            i += 2
        elif sys.argv[i] == "--num" and i+1 < len(sys.argv):
            num = int(sys.argv[i+1])
            i += 2
        else:
            i += 1
    
    # 生成图片
    result = generate_image(prompt, size, num)
    
    if result['success']:
        # 保存图片
        saved = save_images(result)
        print(f"\n🎉 完成! 生成了 {len(saved)} 张图片")
    else:
        print(f"\n❌ 生成失败")
        sys.exit(1)
