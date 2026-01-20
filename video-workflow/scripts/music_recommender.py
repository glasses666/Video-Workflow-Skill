#!/usr/bin/env python3
"""
配乐推荐器
Recommend music based on mood, duration, and platform.
"""

import argparse
import json

# 配乐数据库
MUSIC_DATABASE = {
    "欢快": {
        "genres": ["Pop", "EDM", "Funk", "Indie Pop"],
        "bpm_range": "100-140",
        "energy": "高",
        "sources": [
            {"name": "Pixabay - Happy Pop", "url": "https://pixabay.com/music/search/happy%20pop/"},
            {"name": "Mixkit - Upbeat", "url": "https://mixkit.co/free-stock-music/upbeat/"}
        ]
    },
    "温馨": {
        "genres": ["Acoustic", "Piano", "Folk", "Light Pop"],
        "bpm_range": "60-100",
        "energy": "中低",
        "sources": [
            {"name": "Pixabay - Acoustic", "url": "https://pixabay.com/music/search/acoustic%20warm/"},
            {"name": "Free Music Archive - Folk", "url": "https://freemusicarchive.org/genre/Folk"}
        ]
    },
    "治愈": {
        "genres": ["Lo-fi", "Ambient", "Chill", "Soft Piano"],
        "bpm_range": "50-90",
        "energy": "低",
        "sources": [
            {"name": "Pixabay - Lofi", "url": "https://pixabay.com/music/search/lofi/"},
            {"name": "YouTube Audio Library - Ambient", "url": "https://youtube.com/audiolibrary"}
        ]
    },
    "专业": {
        "genres": ["Corporate", "Motivational", "Orchestral Light"],
        "bpm_range": "80-120",
        "energy": "中",
        "sources": [
            {"name": "Pixabay - Corporate", "url": "https://pixabay.com/music/search/corporate/"},
            {"name": "Mixkit - Business", "url": "https://mixkit.co/free-stock-music/corporate/"}
        ]
    },
    "文艺": {
        "genres": ["Jazz", "Bossa Nova", "Indie", "Classical Light"],
        "bpm_range": "70-110",
        "energy": "中低",
        "sources": [
            {"name": "Free Music Archive - Jazz", "url": "https://freemusicarchive.org/genre/Jazz"},
            {"name": "Pixabay - Indie", "url": "https://pixabay.com/music/search/indie/"}
        ]
    },
    "热血": {
        "genres": ["Rock", "Epic Orchestral", "Trailer", "Dubstep"],
        "bpm_range": "120-160",
        "energy": "高",
        "sources": [
            {"name": "Pixabay - Epic", "url": "https://pixabay.com/music/search/epic/"},
            {"name": "Mixkit - Action", "url": "https://mixkit.co/free-stock-music/action/"}
        ]
    },
    "浪漫": {
        "genres": ["Love Song", "Piano Ballad", "Romantic Strings"],
        "bpm_range": "60-100",
        "energy": "中低",
        "sources": [
            {"name": "Pixabay - Romantic", "url": "https://pixabay.com/music/search/romantic/"},
            {"name": "YouTube Audio Library - Romance", "url": "https://youtube.com/audiolibrary"}
        ]
    }
}

# 平台版权建议
PLATFORM_ADVICE = {
    "douyin": "抖音：推荐使用官方音乐库或Pixabay免费音乐",
    "xiaohongshu": "小红书：使用无版权音乐或平台内置BGM",
    "bilibili": "B站：可使用更多类型音乐，注意标注来源",
    "youtube": "YouTube：推荐YouTube Audio Library确保版权安全",
    "wechat": "微信视频号：使用平台内置音乐或无版权音乐"
}

def recommend_music(moods: list, duration: int = 30, platform: str = "douyin") -> dict:
    """
    Recommend music based on moods.
    
    Args:
        moods: List of mood keywords
        duration: Video duration in seconds
        platform: Target platform
    
    Returns:
        dict with recommendations
    """
    recommendations = {
        "moods": moods,
        "duration": duration,
        "platform": platform,
        "platform_advice": PLATFORM_ADVICE.get(platform, "使用免费可商用音乐"),
        "matches": []
    }
    
    for mood in moods:
        mood_lower = mood.strip()
        for key, data in MUSIC_DATABASE.items():
            if mood_lower in key or key in mood_lower:
                recommendations["matches"].append({
                    "mood": key,
                    "genres": data["genres"],
                    "bpm_range": data["bpm_range"],
                    "energy": data["energy"],
                    "sources": data["sources"]
                })
                break
    
    if not recommendations["matches"]:
        # Default recommendation
        recommendations["matches"].append({
            "mood": "通用",
            "genres": ["Pop", "Acoustic"],
            "bpm_range": "80-120",
            "energy": "中",
            "sources": [
                {"name": "Pixabay Music", "url": "https://pixabay.com/music/"},
                {"name": "Mixkit", "url": "https://mixkit.co/free-stock-music/"}
            ]
        })
    
    return recommendations

def format_as_markdown(recommendations: dict) -> str:
    """Format recommendations as markdown."""
    lines = [
        "# 配乐推荐",
        "",
        f"**情绪关键词**: {', '.join(recommendations['moods'])}",
        f"**视频时长**: {recommendations['duration']}秒",
        f"**目标平台**: {recommendations['platform']}",
        "",
        f"> 💡 {recommendations['platform_advice']}",
        ""
    ]
    
    for match in recommendations["matches"]:
        lines.extend([
            f"## {match['mood']}",
            f"- **推荐风格**: {', '.join(match['genres'])}",
            f"- **BPM范围**: {match['bpm_range']}",
            f"- **能量等级**: {match['energy']}",
            "",
            "**推荐音乐源**:"
        ])
        for source in match["sources"]:
            lines.append(f"- [{source['name']}]({source['url']})")
        lines.append("")
    
    return "\n".join(lines)

def main():
    parser = argparse.ArgumentParser(description="Recommend music for video")
    parser.add_argument("--mood", required=True, help="Mood keywords (space-separated)")
    parser.add_argument("--duration", type=int, default=30, help="Video duration in seconds")
    parser.add_argument("--platform", default="douyin",
                        choices=["douyin", "xiaohongshu", "bilibili", "youtube", "wechat"],
                        help="Target platform")
    parser.add_argument("--format", default="markdown", choices=["markdown", "json"],
                        help="Output format")
    
    args = parser.parse_args()
    
    moods = args.mood.split()
    recommendations = recommend_music(moods, args.duration, args.platform)
    
    if args.format == "json":
        print(json.dumps(recommendations, ensure_ascii=False, indent=2))
    else:
        print(format_as_markdown(recommendations))

if __name__ == "__main__":
    main()
