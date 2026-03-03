# openclaw-skills
Doubao AI skills for OpenClaw - 豆包图像/视频生成技能

## 可用技能

### 1. doubao-image-generation
调用豆包图像生成 API 生成图片，支持文生图、图生图（图像变化扩图）等功能。

### 功能特性
- ✅ 文生图：通过文本描述生成图片
- ✅ 图生图：基于输入图片进行修改或扩图
- ✅ 支持多种生成比例和尺寸
- ✅ 异步任务查询获取结果

---

### 2. doubao-video-generation
调用豆包 Seedance 模型 API 生成视频，支持文生视频、图生视频、有声视频生成等功能。

### 功能特性
- ✅ 支持多种模型：doubao-seedance-1-0-pro-fast / doubao-seedance-1-0-pro / doubao-seedance-1-5-pro
- ✅ 文生视频：通过文本描述生成视频
- ✅ 图生视频：基于首帧或首尾帧生成视频
- ✅ 有声视频生成：自动生成匹配画面的环境音效（仅 doubao-seedance-1-5-pro 支持）
- ✅ 样片预览：快速生成低分辨率预览，确认后再生成高清成片
- ✅ 离线推理：更低成本批量处理非紧急任务
- ✅ 异步任务查询：轮询获取生成结果

## 安装方式

### 1. 安装依赖
```bash
pip install -r requirements.txt
```

### 2. 配置 API 密钥
创建 `.env` 文件：
```bash
cp .env.example .env
# 编辑 .env 文件，添加你的 API 密钥
```

`.env` 文件内容示例：
```
DOUBBAO_API_KEY=your_api_key_here
DOUBBAO_API_BASE=https://api.cozex.cn/v1/images/generations
DOUBBAO_VIDEO_API_BASE=https://api.cozex.cn/v1/videos/generations
DOUBBAO_VIDEO_QUERY_BASE=https://api.cozex.cn/v1/videos/generations
```

### 3. 安装技能到 OpenClaw（可选）
```bash
# 克隆仓库
git clone https://github.com/aiqachat/openclaw-skill.git
cd openclaw-skill

# 复制技能到 OpenClaw 技能目录
sudo cp -r doubao-image-generation doubao-video-generation /usr/lib/node_modules/openclaw/skills/
```

或通过 skill 包安装：
```bash
# 下载 skill 文件
wget https://github.com/aiqachat/openclaw-skill/releases/download/v1.0.0/doubao-video-generation.skill

# 安装
openclaw skill install doubao-video-generation.skill
```

## 使用方法

### 生成视频
```bash
# 提交生成任务
curl -X POST https://your-api-domain.com/v1/video/generations \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -d '{
    "model": "doubao-seedance-1-5-pro-251215",
    "prompt": "你的视频描述",
    "resolution": "720p",
    "ratio": "16:9",
    "duration": 5,
    "generate_audio": true
  }'
```
返回结果包含 `task_id`，需要用它查询结果。

### 查询任务状态
```bash
curl https://your-api-domain.com/v1/video/generations/{task_id} \
  -H "Authorization: Bearer YOUR_API_KEY"
```
任务完成后会返回 `video_url`，直接下载即可观看。

## 配置说明
- `api.xxx.com`：替换为你的实际 API 域名
- `YOUR_API_KEY`：替换为你从豆包控制台获取的 API 密钥

## 参数说明
| 参数 | 必填 | 说明 |
|------|------|------|
| model | 是 | 模型名称：`doubao-seedance-1-0-pro-fast-251015` / `doubao-seedance-1-0-pro-250528` / `doubao-seedance-1-5-pro-251215` |
| prompt | 是 | 文本提示词，建议 ≤500 字 |
| resolution | 否 | 分辨率：`480p`/`720p`/`1080p`，默认 `1080p` |
| ratio | 否 | 宽高比：`16:9`/`4:3`/`1:1`/`3:4`/`9:16`/`21:9`/`adaptive` |
| duration | 是 | 时长：2~12 秒 |
| generate_audio | 否 | 是否生成音频，仅 1-5-pro 支持 |
| watermark | 否 | 是否添加水印，默认 false |

更多详细参数请参考 [doubao-video-generation/references/api-doc.md](doubao-video-generation/references/api-doc.md)

## 许可证
MIT
