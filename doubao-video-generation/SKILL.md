---
name: doubao-video-generation
description: 集成豆包视频生成API，支持文生视频、图生视频、有声视频生成、任务查询等功能。使用时当用户需要调用豆包seedance模型生成视频，或者需要查询视频生成任务结果时触发。
---

# Doubao Video Generation

## Overview

This skill provides integration with the Doubao Seedance video generation API, enabling text-to-video, image-to-video, audio-enabled video generation, and async task status querying. It supports multiple models from Doubao with different capabilities.

## Supported Capabilities

### 1. Create Video Generation Task
Supports multiple generation modes:
- **Text-to-Video**: Generate video from text prompt
- **Image-to-Video (First Frame)**: Generate video starting from a provided first frame image
- **Image-to-Video (First + Last Frame)**: Generate video transitioning between two provided frames (supported by select models)
- **Audio-enabled Video**: Generate video with automatically matched environmental audio (supported by doubao-seedance-1-5-pro-251215)
- **Draft Mode**: Fast low-resolution preview before generating high-quality final video
- **Offline Flex Tier**: Lower cost batch processing for non-urgent tasks

### 2. Query Video Generation Task
Check the status of an async generation task and retrieve the finished video URL when complete.

## Configuration

Before using this API:
1. Replace `api.xxx.com` with your actual API domain
2. Replace `sk-xxx` with your API key obtained from the Doubao console

## Model Selection

| Model | Resolution | Text to Video | Image to Video (1 frame) | Image to Video (2 frames) | Audio |
|-------|------------|---------------|---------------------------|----------------------------|-------|
| `doubao-seedance-1-0-pro-250528` | 480p/720p/1080p | ✅ | ✅ | ✅ | ❌ |
| `doubao-seedance-1-0-pro-fast-251015` | 480p/720p/1080p | ✅ | ✅ | ❌ | ❌ |
| `doubao-seedance-1-5-pro-251215` | 480p/720p/1080p | ✅ | ✅ | ✅ | ✅ |

## Resources

### references/
- [api-doc.md](references/api-doc.md) - Complete API documentation with request/response examples and full parameter reference
