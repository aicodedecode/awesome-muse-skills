---
name: voice-cloning-dubbing
description: Clone a consented voice for dubbing, voice messages and narration in Muse — clean 10–20s sample with exact transcript, local CosyVoice route vs Fish Audio trial, one trial line first, sentence-split generation and ffmpeg joining, with personal-vs-commercial licence limits stated up front. 触发词「用克隆音色配音」。Use when the user wants voice cloning, AI dubbing for a video, or narration in a specific consented timbre.
category: media
---

# 克隆音色配音

用经同意的声音样本克隆音色，为视频配音、语音条、旁白生成音频。先分清用途，再谈克隆。

## 先分清用途

- 问清是**视频配音/语音条/旁白**，还是想换 Muse 语音聊天的声音。
- 克隆音色**不能**装成 Muse 语音聊天音色（聊天音色只能选内置音色库）；本 skill 只产出音频文件。
- 唱歌不在承诺范围：TTS 唱歌容易跑调，提前说清。

## 同意与样本（硬门槛）

- **先确认同意**：问清是谁的声音、本人是否同意克隆；无权使用的声音拒绝克隆。
- **不克隆未成年人声音**用于冒充或发布；不冒充名人/他人发声。
- **样本要求**：安静环境录 10–20 秒，手机距嘴 20–30cm，正常语速，无背景音乐。
- **要准确逐字稿**：零样本克隆需要样本对应的原文，错一字都影响效果。
- 样本先检测：时长、响度、爆音；不合格请重录，不硬上。

## 路线选择

### 本地开源路线（CosyVoice）
- 官方代码 `github.com/QwenAudio/CosyVoice`，开放模型 `FunAudioLLM/Fun-CosyVoice3-0.5B-2512`（Apache-2.0，模型可商用，但不授予任何人的声音权利）。
- 无内置音色，每句都从参考录音零样本克隆；官方覆盖 9 种语言与 18+ 中文方言（未点名的方言不要承诺）。
- 模型下载数 GB，CPU 生成慢（数十秒合成一句量级），安装前先报体积与速度预期，并复核官方仓库与许可证。
- 适合：价格敏感、不想注册账号/交 API key 的用户。

### 在线路线（Fish Audio 等）
- 约 10 秒样本即可快速试克隆，适合先验证效果。
- **免费层通常仅限个人用途**，商用发布（如带货/广告视频）需付费授权，先核对当前条款再上传样本。
- API key 走安全凭据流程收集，绝不进聊天、脚本、命令参数和日志。

## 先做一句试听

1. 先生成一句短试听（开场白量级），发给用户确认音色、语速、情绪是否接近。
2. 重试时一次只改一个变量：更干净的样本、修正逐字稿、或放慢/加情绪的指令。
3. 试听失败就如实报限制，不承诺「一模一样」；平读没情绪是常见投诉，生成时加停顿、情绪与稍慢语速。

## 批量生成与交付

- 长稿拆短句逐句生成，再用 ffmpeg 拼接，方便控制停顿与对齐画面。
- 数字、日期、英文缩写先口语化改写（克隆音色会照字面读）。
- 交付音频文件本体，附一句说明：样本来源、所用路线、授权限制（如免费层个人用途）。
- 保存路线、样本路径与逐字稿引用到任务工作区，不保存任何密钥。

```bash
# 拼接多段配音（同格式时无损）
ffmpeg -f concat -safe 0 -i list.txt -c copy dubbing.mp3
# 统一响度（可选）
ffmpeg -i dubbing.mp3 -af loudnorm dubbing_norm.mp3
```

## 常见翻车

| 问题 | 对策 |
|---|---|
| 不像本人 | 换更干净样本、核对逐字稿、样本情绪与目标台词一致 |
| 读得平、没感情 | 指令加情绪/停顿/放慢；样本本身带情绪 |
| 方言不对 | 不承诺未支持方言；换普通话或明确支持的口音 |
| 长稿越读越飘 | 拆短句生成再拼，不整段一次合成 |
| 商用被卡 | 免费层只限个人用途，商用走付费授权或本地开源路线 |


---

Source repo: https://github.com/oaze-aigc/voice-cloning-dubbing-skill (MIT, by oaze-aigc)
