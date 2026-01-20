#!/usr/bin/env python3
"""
分镜表生成器
Generate a storyboard table based on project requirements.
"""

import argparse
import json
import sys
from datetime import datetime

def generate_storyboard(title: str, duration: int, scenes: int, style: str = "default") -> dict:
    """
    Generate a basic storyboard structure.
    
    Args:
        title: Project title
        duration: Total video duration in seconds
        scenes: Number of scenes/shots
        style: Video style (short-video, narrative, commercial, vlog)
    
    Returns:
        dict with storyboard data
    """
    avg_shot_duration = duration / scenes
    
    # Shot type suggestions based on style
    shot_patterns = {
        "short-video": ["特写", "中景", "全景", "特写", "中景"],
        "narrative": ["远景", "全景", "中景", "近景", "特写"],
        "commercial": ["全景", "中景", "特写", "中景", "远景"],
        "vlog": ["中景", "特写", "全景", "中景", "近景"],
        "default": ["远景", "中景", "近景", "特写", "中景"]
    }
    
    movement_patterns = {
        "short-video": ["固定", "推", "固定", "手持", "拉"],
        "narrative": ["固定", "摇", "跟", "固定", "推"],
        "commercial": ["升降", "推", "固定", "旋转", "拉"],
        "vlog": ["手持", "固定", "手持", "固定", "手持"],
        "default": ["固定", "推", "固定", "跟", "拉"]
    }
    
    shots = shot_patterns.get(style, shot_patterns["default"])
    movements = movement_patterns.get(style, movement_patterns["default"])
    
    storyboard = {
        "project": {
            "title": title,
            "total_duration": duration,
            "scene_count": scenes,
            "style": style,
            "created_at": datetime.now().isoformat()
        },
        "shots": []
    }
    
    for i in range(scenes):
        shot = {
            "shot_number": i + 1,
            "shot_size": shots[i % len(shots)],
            "movement": movements[i % len(movements)],
            "description": f"[场景{i+1}画面描述]",
            "dialogue": "[对话/文案]" if i % 2 == 0 else "(背景音乐)",
            "duration": round(avg_shot_duration, 1)
        }
        storyboard["shots"].append(shot)
    
    return storyboard

def format_as_markdown(storyboard: dict) -> str:
    """Format storyboard as markdown table."""
    lines = [
        f"# {storyboard['project']['title']} - 分镜表",
        "",
        f"**总时长**: {storyboard['project']['total_duration']}秒 | "
        f"**镜头数**: {storyboard['project']['scene_count']} | "
        f"**风格**: {storyboard['project']['style']}",
        "",
        "| 镜号 | 景别 | 运镜 | 画面描述 | 对话/文案 | 时长 |",
        "|------|------|------|----------|-----------|------|"
    ]
    
    for shot in storyboard["shots"]:
        lines.append(
            f"| {shot['shot_number']} | {shot['shot_size']} | {shot['movement']} | "
            f"{shot['description']} | {shot['dialogue']} | {shot['duration']}s |"
        )
    
    return "\n".join(lines)

def main():
    parser = argparse.ArgumentParser(description="Generate video storyboard")
    parser.add_argument("--title", required=True, help="Project title")
    parser.add_argument("--duration", type=int, required=True, help="Total duration in seconds")
    parser.add_argument("--scenes", type=int, default=6, help="Number of scenes (default: 6)")
    parser.add_argument("--style", default="default", 
                        choices=["short-video", "narrative", "commercial", "vlog", "default"],
                        help="Video style")
    parser.add_argument("--format", default="markdown", choices=["markdown", "json"],
                        help="Output format (default: markdown)")
    
    args = parser.parse_args()
    
    storyboard = generate_storyboard(args.title, args.duration, args.scenes, args.style)
    
    if args.format == "json":
        print(json.dumps(storyboard, ensure_ascii=False, indent=2))
    else:
        print(format_as_markdown(storyboard))

if __name__ == "__main__":
    main()
