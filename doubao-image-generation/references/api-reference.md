# Doubao Seedream Image Generation API Reference

## Supported Models
| Model | Description |
|-------|-------------|
| doubao-seedream-4-0-250828 | Basic image generation model |
| doubao-seedream-4-5-251128 | Enhanced image generation model |
| doubao-seedream-5-0-260128 | Latest image creation model, accurately parses complex instructions |

## Request Endpoint
`POST https://{api-domain}/v1/images/generations`

## Authentication
Use Bearer token authentication:
`Authorization: Bearer {api-key}`

## Common Parameters
| Parameter | Type | Required | Description | Default/Options |
|-----------|------|----------|-------------|-----------------|
| model | string | ✅ | Model name | `doubao-seedream-4-0-250828`, `doubao-seedream-4-5-251128`, `doubao-seedream-5-0-260128` |
| prompt | string | ✅ | Text prompt | Supports Chinese/English, ≤300 Chinese characters or 600 English words |
| image | string/array | ❌ | Input image URL(s) | Used for image-to-image / multi-image fusion, supports URL or Base64 |
| size | string | ✅ | Image size | `2K`, `4K`, or custom like `2048x2048` |
| sequential_image_generation | string | ❌ | Sequential image generation mode | `disabled` (off), `auto` (on), default: `disabled` |
| sequential_image_generation_options | object | ❌ | Group image configuration | `max_images`: max number of images (1-15), default 15 |
| stream | boolean | ❌ | Stream response | `true`/`false`, default: `false` |
| response_format | string | ❌ | Response format | `url` (link), `b64_json` (Base64), default: `url` |
| watermark | boolean | ❌ | Add watermark | `true`/`false`, default: `false` |

## Recommended Aspect Ratios
| Aspect Ratio | Resolution |
|---------------|------------|
| 1:1 | 2048x2048 |
| 4:3 | 2304x1728 |
| 3:4 | 1728x2304 |
| 16:9 | 2560x1440 |
| 9:16 | 1440x2560 |
| 3:2 | 2496x1664 |
| 2:3 | 1664x2496 |
| 21:9 | 3024x1296 |

## Features

### 1. Text-to-Image
Generate images from text description.

Example cURL:
```bash
curl -X POST https://api.xxx.com/v1/images/generations \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer sk-xxx" \
  -d '{
    "model": "doubao-seedream-4-0-250828",
    "prompt": "星际穿越,黑洞,黑洞里冲出一辆快支离破碎的复古列车,强视觉冲击力,电影大片,末日既视感,动感,对比色,oc渲染,光线追踪,动态模糊,景深,超现实主义,深蓝,画面通过细腻的丰富的色彩层次塑造主体与场景,质感真实,暗黑风背景的光影效果营造出氛围,整体兼具艺术幻想感,夸张的广角透视效果,耀光,反射,极致的光影,强引力,吞噬",
    "size": "2K",
    "sequential_image_generation": "disabled",
    "stream": false,
    "response_format": "url",
    "watermark": false
  }'
```

### 2. Image-to-Image
Generate new images based on an input image.

Example:
```json
{
  "model": "doubao-seedream-4-0-250828",
  "prompt": "生成狗狗趴在草地上的近景画面",
  "image": "https://ark-project.tos-cn-beijing.volces.com/doc_image/seedream4_imageToimage.png",
  "size": "2K",
  "sequential_image_generation": "disabled",
  "stream": false,
  "response_format": "url",
  "watermark": false
}
```

### 3. Image-to-Group (Sequential Generation)
Generate a group of sequential images based on input images.

Example:
```json
{
  "model": "doubao-seedream-4-0-250828",
  "prompt": "生成3张女孩和奶牛玩偶在游乐园开心地坐过山车的图片,涵盖早晨、中午、晚上",
  "image": [
    "https://ark-project.tos-cn-beijing.volces.com/doc_image/seedream4_imagesToimages_1.png",
    "https://ark-project.tos-cn-beijing.volces.com/doc_image/seedream4_imagesToimages_2.png"
  ],
  "sequential_image_generation": "auto",
  "sequential_image_generation_options": {
    "max_images": 3
  },
  "size": "2K"
}
```

### 4. Multi-Image Fusion
Fuse features from multiple images to generate a new image.

Example:
```json
{
  "model": "doubao-seedream-4-0-250828",
  "prompt": "将图1的服装换为图2的服装",
  "image": [
    "https://ark-project.tos-cn-beijing.volces.com/doc_image/seedream4_imagesToimage_1.png",
    "https://ark-project.tos-cn-beijing.volces.com/doc_image/seedream4_imagesToimage_2.png"
  ],
  "sequential_image_generation": "disabled",
  "size": "2K"
}
```

## Response Format
```json
{
  "model": "doubao-seedream-4-0-250828",
  "created": 1765251003,
  "data": [
    {
      "url": "https://ark-content-generation-v2-cn-beijing.tos-cn-beijing.volces.com/..._0.jpeg",
      "size": "2848x1600"
    },
    {
      "url": "https://ark-content-generation-v2-cn-beijing.tos-cn-beijing.volces.com/..._1.jpeg",
      "size": "2848x1600"
    }
  ],
  "usage": {
    "generated_images": 3,
    "output_tokens": 53400,
    "total_tokens": 53400
  }
}
```

## Notes
- Returned image URLs are typically valid for **24 hours**, please download and save them promptly.
