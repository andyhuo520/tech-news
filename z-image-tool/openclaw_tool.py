#!/usr/bin/env python3
"""
OpenClaw Z-Image Tool 工具定义
"""

TOOL_DEFINITION = {
    "name": "z_image",
    "description": "使用ModelScope的Z-Image-Turbo模型根据文字描述生成图片",
    "parameters": {
        "type": "object",
        "properties": {
            "prompt": {
                "type": "string",
                "description": "图片描述提示词，用详细的中文描述你想要的图片内容，包括场景、风格、色彩等"
            },
            "size": {
                "type": "string",
                "description": "图片尺寸，可选值: 1024x1024, 512x512, 768x768",
                "default": "1024x1024"
            },
            "num_images": {
                "type": "integer",
                "description": "生成图片数量",
                "default": 1
            },
            "save_path": {
                "type": "string",
                "description": "保存路径（可选）",
                "default": "./output"
            }
        },
        "required": ["prompt"]
    },
    "examples": [
        "生成一张日落海滩的图片",
        "画一个穿着西装的猫咪在办公室工作",
        "创作一幅赛博朋克风格的城市夜景",
        "画一幅中国水墨风格的山水画"
    ],
    "notes": [
        "提示词越详细，生成效果越好",
        "可以指定艺术风格（如：油画风格、水墨风格、卡通风格等）",
        "可以描述光线、色彩、构图等细节",
        "生成的图片保存在指定路径或默认的output目录"
    ]
}

if __name__ == '__main__':
    import sys
    import json
    
    # 测试输出工具定义
    print(json.dumps(TOOL_DEFINITION, ensure_ascii=False, indent=2))
