#!/usr/bin/env python3
"""
项目进度追踪器
Track video project progress through stages.
"""

import argparse
import json
from datetime import datetime

# 项目阶段
PROJECT_STAGES = [
    {"id": 1, "name": "需求确认", "description": "明确视频类型、时长、风格、目标平台"},
    {"id": 2, "name": "创意构思", "description": "确定创意方向、故事大纲、情绪基调"},
    {"id": 3, "name": "分镜完成", "description": "完成分镜表，明确每个镜头内容"},
    {"id": 4, "name": "素材拍摄", "description": "按分镜表拍摄所有素材"},
    {"id": 5, "name": "粗剪完成", "description": "按故事线组装素材，确定基本结构"},
    {"id": 6, "name": "精剪优化", "description": "调整节奏、细化转场、加入音乐"},
    {"id": 7, "name": "调色调音", "description": "统一色调风格，调整音频平衡"},
    {"id": 8, "name": "字幕包装", "description": "添加字幕、标题、特效包装"},
    {"id": 9, "name": "客户审核", "description": "提交初稿，收集反馈"},
    {"id": 10, "name": "终版交付", "description": "按平台要求导出，完成交付"}
]

def get_project_status(current_stage: int) -> dict:
    """
    Get project status and next steps.
    
    Args:
        current_stage: Current stage number (1-10)
    
    Returns:
        dict with status information
    """
    status = {
        "current_stage": current_stage,
        "current_name": "",
        "progress_percent": 0,
        "completed": [],
        "in_progress": None,
        "remaining": [],
        "next_step": "",
        "checklist": []
    }
    
    for stage in PROJECT_STAGES:
        if stage["id"] < current_stage:
            status["completed"].append(stage)
        elif stage["id"] == current_stage:
            status["in_progress"] = stage
            status["current_name"] = stage["name"]
        else:
            status["remaining"].append(stage)
    
    status["progress_percent"] = round((current_stage - 1) / len(PROJECT_STAGES) * 100)
    
    if status["remaining"]:
        status["next_step"] = status["remaining"][0]["name"]
    else:
        status["next_step"] = "项目完成！"
    
    # Generate checklist for current stage
    checklists = {
        1: ["确认视频类型", "确认目标时长", "确认投放平台", "确认风格基调", "确认交付日期"],
        2: ["头脑风暴创意", "选定故事主线", "确定情绪关键词", "收集参考素材"],
        3: ["完成分镜表", "确认景别和运镜", "预估每镜时长", "与客户确认"],
        4: ["准备设备", "勘景踩点", "按分镜拍摄", "检查素材完整性"],
        5: ["导入素材", "按时间线组装", "初步剪辑", "预览整体结构"],
        6: ["调整剪辑节奏", "添加转场", "加入配乐", "粗调音量"],
        7: ["一次校色", "风格化调色", "音频增益调整", "音效添加"],
        8: ["添加字幕", "设计片头片尾", "动态元素包装", "整体预览"],
        9: ["导出预览版", "发送客户审核", "记录修改意见", "实施修改"],
        10: ["导出最终版", "检查技术参数", "整理项目文件", "完成交付"]
    }
    
    status["checklist"] = checklists.get(current_stage, [])
    
    return status

def format_as_markdown(status: dict) -> str:
    """Format status as markdown."""
    lines = [
        "# 项目进度追踪",
        "",
        f"## 当前阶段: {status['current_name']}",
        "",
        f"**进度**: {status['progress_percent']}% | **下一步**: {status['next_step']}",
        "",
        "### 进度条",
        "```",
        f"[{'█' * (status['progress_percent'] // 10)}{'░' * (10 - status['progress_percent'] // 10)}] {status['progress_percent']}%",
        "```",
        "",
        "### 已完成"
    ]
    
    for stage in status["completed"]:
        lines.append(f"- [x] {stage['name']}")
    
    if status["in_progress"]:
        lines.append(f"- [/] **{status['in_progress']['name']}** (进行中)")
    
    for stage in status["remaining"]:
        lines.append(f"- [ ] {stage['name']}")
    
    lines.extend([
        "",
        f"### 当前阶段检查清单: {status['current_name']}",
        ""
    ])
    
    for item in status["checklist"]:
        lines.append(f"- [ ] {item}")
    
    return "\n".join(lines)

def main():
    parser = argparse.ArgumentParser(description="Track video project progress")
    parser.add_argument("--stage", type=int, default=1, choices=range(1, 11),
                        help="Current project stage (1-10)")
    parser.add_argument("--format", default="markdown", choices=["markdown", "json"],
                        help="Output format")
    
    args = parser.parse_args()
    
    status = get_project_status(args.stage)
    
    if args.format == "json":
        print(json.dumps(status, ensure_ascii=False, indent=2))
    else:
        print(format_as_markdown(status))

if __name__ == "__main__":
    main()
