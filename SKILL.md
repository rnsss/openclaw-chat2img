---
name: chat2img
description: 通过对话直接生成 AI 图片。当用户发送图片生成提示词（如"画一只猫"、"生成一张风景图"等）时触发。使用 Replicate 的 prunaai/z-image-turbo 模型实现快速图像生成。
---

# 对话生图 (Chat2Img)

通过简单的对话即可生成 AI 图片，无需打开其他软件。

## 触发条件

当用户发送以下类型的消息时触发此技能：
- "画一只在月亮上的兔子"
- "生成一张赛博朋克风格的城市夜景"
- "Create an image of..."
- 任何包含明确图像生成意图的描述

## 使用方法

### 1. 提取提示词

从用户输入中提取图片生成提示词（prompt）。如果用户说：
- "画一只猫" → prompt = "一只可爱的猫"
- "生成风景图" → prompt = "美丽的风景图"

### 2. 生成图片

使用提供的脚本调用 Replicate API：

```bash
export REPLICATE_API_TOKEN="your_token_here"
python3 /root/.openclaw/workspace/skills/chat2img/scripts/generate_image.py "提示词"
```

脚本会返回生成图片的 URL。

### 3. 展示结果

将生成的图片 URL 发送给用户。

## 环境配置

需要设置 Replicate API Token：
```bash
export REPLICATE_API_TOKEN="r8_xxxxxxxxxxxxxxxx"
```

Token 可以从 https://replicate.com/account/api-tokens 获取。

## 模型参数

- **模型**: black-forest-labs/flux-schnell (高清版)
- **尺寸**: 1024x1024 (1:1 正方形)
- **输出格式**: JPG (最高质量)

## 示例对话

**用户**: 画一只穿着宇航服的猫在火星上

**助手**: 正在生成图片，请稍候...
[调用脚本生成图片]

图片已生成！
[显示图片]
