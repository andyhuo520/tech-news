# Z-Image-Turbo OpenClaw 集成

## 文件结构

```
z-image-tool/
├── z_image_client.py      # 主客户端脚本
├── z_image_generator.py   # 基础生成脚本
├── openclaw_tool.py       # OpenClaw工具定义
├── tool.json              # 工具配置
└── README.md              # 本文档
```

## 使用方法

### 1. 直接命令行使用

```bash
cd ~/.openclaw/workspace/z-image-tool

# 生成单张图片
python3 z_image_client.py "一只在草地上奔跑的白色小猫"

# 生成多张图片
python3 z_image_client.py "未来城市" --size 1024x1024 --num 4
```

### 2. 作为OpenClaw工具调用

需要在OpenClaw中注册工具，方法取决于OpenClaw的版本。

#### 方法A: 通过配置文件
在OpenClaw配置文件中添加工具路径。

#### 方法B: 通过命令调用
```bash
# 在OpenClaw中调用
!python3 ~/.openclaw/workspace/z-image-tool/z_image_client.py "<你的提示词>"
```

## 环境配置

确保已设置环境变量（如果需要）:
```bash
export MODELSCOPE_API_TOKEN="ms-68e62f4e-cdc0-444a-baac-0a32c5820ebf"
```

## API信息

- **模型**: Tongyi-MAI/Z-Image-Turbo
- **Token**: ms-68e62f4e-cdc0-444a-baac-0a32c5820ebf
- **文档**: https://modelscope.cn/models/Tongyi-MAI/Z-Image-Turbo

## 提示词技巧

好的提示词应该包含：

1. **主体描述** - 画什么
2. **场景/环境** - 在什么环境下
3. **风格** - 什么艺术风格
4. **细节** - 光线、色彩、构图等

示例：
```
"一只穿着宇航服的猫咪站在月球表面，背景是蓝色地球，赛博朋克风格，未来科幻感，强光照射"
```

## 故障排除

### Q: 提示"pipeline初始化失败"
A: 检查网络连接，确保可以访问ModelScope API

### Q: 生成时间太长
A: 首次运行需要下载模型，可能需要1-2分钟

### Q: 图片生成效果不好
A: 尝试更详细、具体的描述，包含风格和细节

## 示例输出

生成成功后会显示:
```
✅ 生成成功!
💾 已保存:
   - ./output/z_image_2026-02-02_1.png
```
