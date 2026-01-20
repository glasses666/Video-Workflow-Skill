# Video Workflow Skill 🎬

从创意到交付的全流程 AI 辅助工具，为摄影工作者打造。

## ✨ 功能特点

- 🎯 **一键工作流**：从创意构思到成片交付的 7 步完整流程
- 📝 **分镜表生成**：自动生成结构化分镜表
- 🎵 **配乐推荐**：基于情绪匹配音乐风格，提供免费可商用音乐源
- 🎨 **调色指导**：5种常用风格 + PR/DaVinci/FCP 操作步骤
- ✂️ **剪辑建议**：节奏模式、转场技巧、快捷键参考
- 📊 **进度追踪**：10阶段检查清单，随时了解项目进度

## 🛠️ 适用场景

- 短视频 / 小剧场
- 活动记录 / 旅拍
- 商业广告 / 产品宣传
- Vlog / 生活记录

## 📦 目录结构

```
video-workflow/
├── SKILL.md                    # 核心工作流指令
├── references/
│   ├── shot-types.md           # 镜头类型参考
│   ├── music-moods.md          # 配乐情绪库
│   ├── color-luts.md           # 调色风格参考
│   └── editing-patterns.md     # 剪辑模式参考
├── scripts/
│   ├── generate_storyboard.py  # 分镜表生成器
│   ├── music_recommender.py    # 配乐推荐器
│   └── project_tracker.py      # 项目进度追踪
└── assets/
    └── templates/              # 模板文件
```

## 🚀 快速开始

### 触发方式

| 模式 | 示例 |
|------|------|
| 完整流程 | "帮我做一个30秒咖啡店宣传视频" |
| 分镜生成 | "帮我出个分镜表" |
| 配乐推荐 | "推荐温馨治愈的BGM" |
| 调色指导 | "日系清新调色怎么调" |
| 进度追踪 | "项目进度到哪了" |

### 脚本使用

```bash
# 生成分镜表
python scripts/generate_storyboard.py --title "项目名" --duration 30 --scenes 6 --style short-video

# 配乐推荐
python scripts/music_recommender.py --mood "温馨 治愈" --duration 30 --platform douyin

# 进度追踪
python scripts/project_tracker.py --stage 3
```

## 🎥 支持软件

- Adobe Premiere Pro
- Final Cut Pro
- DaVinci Resolve
- After Effects

## 📄 License

MIT License
