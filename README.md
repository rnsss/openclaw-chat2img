# OpenClaw Chat2Img Skill

<div align="center">

🎨 **Chat to Generate Images** | 对话生成图片

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
[![Replicate](https://img.shields.io/badge/Powered%20by-Replicate-ff69b4.svg)](https://replicate.com)

</div>

---

## English

### Overview

A skill for [OpenClaw](https://github.com/openclaw/openclaw) that allows you to generate AI images through natural conversation. No need to open other software - just chat!

### Features

- 🎯 **Natural conversation**: Simply say "draw a cat on the moon" or "generate a cyberpunk city"
- 📐 **Smart aspect ratio detection**: Support for 1:1, 16:9, 9:16, and default 4:3
- ⚡ **High quality**: Uses `z-image-turbo` model with optimized parameters for clear images
- 🔒 **Secure**: API token loaded from environment variables, no hardcoded secrets

### Installation

1. Clone this repository into your OpenClaw workspace:
```bash
cd ~/.openclaw/workspace/skills
git clone https://github.com/rnsss/openclaw-chat2img.git chat2img
```

2. Set your Replicate API token:
```bash
export REPLICATE_API_TOKEN="r8_xxxxxxxxxxxxxxxx"
```

Get your token at: https://replicate.com/account/api-tokens

3. (Optional) Add to your shell profile for persistence:
```bash
echo 'export REPLICATE_API_TOKEN="r8_xxxxxxxxxxxxxxxx"' >> ~/.bashrc
```

### Usage

Once installed, simply chat with your OpenClaw agent:

| Input | Description |
|-------|-------------|
| "画一只在月球上的兔子" | Generate a rabbit on the moon |
| "生成赛博朋克风格的城市夜景" | Cyberpunk city night view |
| "Create a cat wearing sunglasses" | English prompts work too |
| "画一只兔子 1:1" | Specify 1:1 square aspect ratio |
| "生成竖屏风景图" | Portrait orientation (9:16) |

### Supported Aspect Ratios

| Keyword | Resolution | Description |
|---------|------------|-------------|
| 1:1 / 正方形 / square | 1024×1024 | Square |
| 16:9 / widescreen | 1024×576 | Widescreen |
| 9:16 / 竖屏 / portrait | 576×1024 | Portrait |
| (default) | 1024×768 | Standard 4:3 |

### Model Parameters

- **Model**: `prunaai/z-image-turbo` on Replicate
- **Resolution**: Up to 1024×1024
- **Format**: JPG
- **Quality**: High (go_fast: false, 8 inference steps)

---

## 中文

### 简介

这是一个 [OpenClaw](https://github.com/openclaw/openclaw) 技能，让你可以通过自然对话直接生成 AI 图片，无需打开其他软件！

### 特性

- 🎯 **自然对话**: 直接说"画一只月球上的猫"或"生成赛博朋克城市"
- 📐 **智能比例检测**: 支持 1:1、16:9、9:16 和默认 4:3
- ⚡ **高清画质**: 使用 `z-image-turbo` 模型，优化参数确保清晰
- 🔒 **安全**: API token 从环境变量读取，无硬编码敏感信息

### 安装

1. 克隆仓库到 OpenClaw 工作目录：
```bash
cd ~/.openclaw/workspace/skills
git clone https://github.com/rnsss/openclaw-chat2img.git chat2img
```

2. 设置 Replicate API token：
```bash
export REPLICATE_API_TOKEN="r8_xxxxxxxxxxxxxxxx"
```

获取 token: https://replicate.com/account/api-tokens

3. (可选) 添加到 shell 配置文件使其永久生效：
```bash
echo 'export REPLICATE_API_TOKEN="r8_xxxxxxxxxxxxxxxx"' >> ~/.bashrc
```

### 使用方法

安装完成后，直接和 OpenClaw 对话即可：

| 输入 | 说明 |
|------|------|
| "画一只在月球上的兔子" | 生成月球上的兔子 |
| "生成赛博朋克风格的城市夜景" | 赛博朋克城市夜景 |
| "Create a cat wearing sunglasses" | 英文提示词也支持 |
| "画一只兔子 1:1" | 指定 1:1 正方形比例 |
| "生成竖屏风景图" | 竖屏比例 (9:16) |

### 支持的比例

| 关键词 | 分辨率 | 说明 |
|--------|--------|------|
| 1:1 / 正方形 / square | 1024×1024 | 正方形 |
| 16:9 / widescreen | 1024×576 | 宽屏 |
| 9:16 / 竖屏 / portrait | 576×1024 | 竖屏 |
| (默认) | 1024×768 | 标准 4:3 |

### 模型参数

- **模型**: Replicate 上的 `prunaai/z-image-turbo`
- **分辨率**: 最高 1024×1024
- **格式**: JPG
- **质量**: 高 (go_fast: false, 8 步推理)

---

## File Structure

```
chat2img/
├── SKILL.md                    # Skill definition for OpenClaw
├── README.md                   # This file
├── LICENSE                     # MIT License
└── scripts/
    └── generate_image.py       # Image generation script
```

## Requirements

- Python 3.8+
- `requests` library
- Replicate API account & token

## License

MIT License - see [LICENSE](LICENSE) file for details.

---

<div align="center">

Made with ❤️ for OpenClaw

</div>
