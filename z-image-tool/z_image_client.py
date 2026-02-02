#!/usr/bin/env python3
"""
Z-Image-Turbo 客户端 - OpenClaw集成版本
使用ModelScope SDK调用
"""

import os
import sys
import json
from datetime import datetime
from modelscope.pipelines import pipeline
from modelscope.utils.constant import Tasks

# 配置
MODEL_ID = 'Tongyi-MAI/Z-Image-Turbo'

# 全局pipeline实例（避免重复初始化）
_pipeline = None

def get_pipeline():
    """获取或初始化pipeline"""
    global _pipeline
    if _pipeline is None:
        try:
            _pipeline = pipeline(
                task=Tasks.image_generation,
                model=MODEL_ID
            )
        except Exception as e:
            print(f"初始化pipeline失败: {e}")
            return None
    return _pipeline

def generate(prompt: str, size: str = "1024x1024", num_images: int = 1) -> dict:
    """
    生成图片
    
    Args:
        prompt: 图片描述
        size: 图片尺寸
        num_images: 生成数量
    
    Returns:
        dict: 结果
    """
    try:
        pipe = get_pipeline()
        if pipe is None:
            return {'success': False, 'error': 'pipeline初始化失败'}
        
        # 准备输入
        input_data = {
            'prompt': prompt,
        }
        
        # 生成
        output = pipe(input_data)
        
        return {
            'success': True,
            'prompt': prompt,
            'images': output,
            'created': datetime.now().isoformat()
        }
        
    except Exception as e:
        return {'success': False, 'error': str(e)}

def save_images(result: dict, output_dir: str = "./output") -> str:
    """保存生成的图片"""
    if not result.get('success'):
        return None
    
    os.makedirs(output_dir, exist_ok=True)
    saved_files = []
    
    # 处理输出
    if 'images' in result:
        for i, img_data in enumerate(result['images']):
            if hasattr(img_data, 'save'):
                # PIL Image对象
                filename = f"{output_dir}/z_image_{result['created']}_{i+1}.png"
                img_data.save(filename)
                saved_files.append(filename)
    
    return saved_files

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("""
Z-Image-Turbo 图片生成工具

用法:
  python z_image_client.py "<提示词>" [--size <尺寸>] [--num <数量>]

示例:
  python z_image_client.py "一只在草地上奔跑的白色小猫"
  python z_image_client.py "未来城市" --size 512x512 --num 2

参数:
  --size   图片尺寸 (默认: 1024x1024)
  --num    生成数量 (默认: 1)
        """)
        sys.exit(0)
    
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
    
    print(f"🎨 正在生成图片...")
    print(f"📝 提示词: {prompt}")
    print(f"📐 尺寸: {size}")
    print(f"🔢 数量: {num}")
    
    result = generate(prompt, size, num)
    
    if result['success']:
        print("✅ 生成成功!")
        saved = save_images(result)
        if saved:
            print(f"💾 已保存:")
            for f in saved:
                print(f"   - {f}")
    else:
        print(f"❌ 生成失败: {result.get('error')}")
