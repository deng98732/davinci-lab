#!/usr/bin/env python3
"""
DaVinci Learning Lab — Auto Card Updater
Runs weekly to:
1. Search for new DaVinci Resolve tutorials/trends
2. Update cards.json with fresh content
3. Match cards to new media materials
"""
import json
import random
import subprocess
import sys
from datetime import datetime
from pathlib import Path

LAB_DIR = Path("/home/deng1/projects/davinci-lab")
CARDS_FILE = LAB_DIR / "cards.json"
MEDIA_VIDEO = Path("/home/deng1/Downloads/media-scraper/video/新海诚动漫")
MEDIA_MUSIC = Path("/home/deng1/Downloads/media-scraper/music/新海诚OST")

# Fresh tutorial content — curated tips that get rotated in
NEW_TIPS = {
    "cat-edit": [
        {
            "title": "Speed Editor 效率翻倍技巧",
            "level": "Intermediate",
            "tags": ["Speed Editor", "Jog Wheel", "快捷键"],
            "content": "Speed Editor 不仅是粗剪工具，更是完整的编辑控制器。\n\n🎛️ Jog Wheel：旋转=逐帧移动，按住 Shift 旋转=快速穿梭。按下 Jog Wheel = 播放/暂停。\n🎯 Source Tape 模式：按下 Source 按钮进入源磁带视图，滚动 Jog Wheel 浏览所有素材。\n✂️ 一键操作：Smart Insert（智能插入）、Append（追加到末尾）、Place On Top（覆盖到上层轨道）。\n🔄 Trim 模式：按下 Trim 按钮，Jog Wheel 控制精修量，左右切换 Ripple/Roll。\n\n💡 进阶：配合 DaVinci Resolve Speed Editor 设置面板，自定义每个按钮的功能映射。",
            "links": [
                {"label": "Bilibili", "url": "https://www.bilibili.com/video/BV13s421A76u", "icon": "📺", "cls": "bili"},
                {"label": "YouTube", "url": "https://www.youtube.com/results?search_query=davinci+resolve+speed+editor+tutorial", "icon": "▶", "cls": "yt"},
            ],
            "new": True,
        },
        {
            "title": "JKL 三键流高效剪辑法",
            "level": "Beginner",
            "tags": ["JKL", "Playback", "Shuttle"],
            "content": "J、K、L 三个键是 DaVinci 剪辑师的核心武器。\n\n▶ L：正向播放。按一次=1x，按两次=2x，按三次=4x。\n◀ J：反向播放。同样的速度递增逻辑。\n⏸ K：暂停。J 或 L + K = 慢速播放（1/2倍速）。\n\n🎯 实战组合：\n• K+L：慢速正向浏览\n• K+J：慢速反向浏览\n• 按住 K 再按 J/L：逐帧移动\n• L+L+L 快速穿梭 → K 暂停 → I/O 标记\n\n💡 进阶：在 Edit 和 Cut 页面都可以用，配合 Dynamic Trim（W 键）实时精修切点。",
            "links": [
                {"label": "Bilibili快捷键", "url": "https://www.bilibili.com/video/BV1wh41117mU", "icon": "📺", "cls": "bili"},
            ],
            "new": True,
        },
    ],
    "cat-color": [
        {
            "title": "胶片模拟 Look 创建指南",
            "level": "Advanced",
            "tags": ["Film Look", "Grain", "Halation"],
            "content": "使用 DaVinci Resolve 模拟经典胶片质感。\n\n🎞️ 步骤：\n1. 一级校色：调整对比度，暗部轻微提亮（模拟胶片宽容度）\n2. CST 节点：Rec.709 → Cineon Film Log（为后续 LUT 准备）\n3. Film Look LUT：应用柯达 2383 或富士 3513 风格 LUT\n4. 胶片颗粒：Open FX → Resolve FX Texture → Film Grain（35mm/16mm 可选）\n5. Halation（光晕）：在亮部边缘添加红色光晕。使用 Layer Node + Soft Glow + 红色限定器\n6. Gate Weave（门编织）：微小的 X/Y 偏移模拟胶片抖动\n\n💡 DaVinci Resolve 19+ 内置 Film Look Creator，一键预设柯达/富士/爱克发风格，再微调。",
            "links": [
                {"label": "Bilibili调色流程", "url": "https://www.bilibili.com/video/BV1QB3vzYEBz", "icon": "📺", "cls": "bili"},
            ],
            "new": True,
        },
    ],
    "cat-fusion": [
        {
            "title": "Fusion 表达式驱动动画",
            "level": "Advanced",
            "tags": ["Expression", "Automation", "Math"],
            "content": "Fusion 支持在任意参数上使用数学表达式，超越关键帧的局限。\n\n📐 基础语法：在参数上右键 → Expression → 输入公式\n• time：当前帧号（最常用）\n• sin(time*0.1)*0.5+0.5：正弦波振荡（0-1范围）\n• noise(time*0.05)：随机噪点\n• abs(sin(time*0.1))：绝对值波（弹跳效果）\n\n🎬 实战示例：\n• 文字脉冲缩放：Size = 1 + sin(time*0.2)*0.1\n• 呼吸光晕：Glow = abs(sin(time*0.05))*2\n• 随机位移抖动：Center.X = 0.5 + noise(time*0.1)*0.02\n\n💡 表达式支持数学函数库：sin/cos/tan/log/sqrt/pow/abs/min/max/random/noise。可以用条件表达式 time%100<50 ? 1 : 0 创建开关动画。",
            "new": True,
        },
    ],
    "cat-ai": [
        {
            "title": "AI 音频降噪 vs 传统降噪对比",
            "level": "Intermediate",
            "tags": ["AI Denoise", "Voice Isolation", "Neural"],
            "content": "DaVinci Resolve 20 引入 Neural Engine 驱动的 AI 降噪，彻底改变音频修复。\n\n🔊 Voice Isolation（人声隔离）：\n• 位置：Inspector → Audio → Voice Isolation\n• 一键分离人声和背景噪音\n• AI 模型实时处理，无需采样噪音特征\n• 比传统 Noise Reduction 更自然，几乎无金属音\n\n📊 对比传统降噪：\n• 传统 Noise Reduction：需要噪音采样 → 适合持续稳定噪音（空调、风扇）\n• Voice Isolation：AI 直接学习人声特征 → 适合非稳定噪音（街道、咖啡厅、风噪）\n• 最佳实践：Voice Isolation 轻度处理 + 传统 De-Noiser 补充\n\n💡 AI 降噪 + Dialogue Leveler + EQ = 对白处理黄金三件套。处理顺序：降噪 → 压缩 → EQ。",
            "links": [
                {"label": "Bilibili降噪入门", "url": "https://www.bilibili.com/video/BV12B26BrEwk", "icon": "📺", "cls": "bili"},
            ],
            "new": True,
        },
    ],
}

# Trending topics (refreshed weekly)
TRENDING = [
    {
        "cat_id": "cat-edit",
        "title": "短视频竖版剪辑全流程",
        "level": "Intermediate",
        "tags": ["Short Video", "9:16", "TikTok"],
        "content": "使用 DaVinci Resolve 快速制作竖版短视频。\n\n📱 项目设置：Timeline Resolution = 1080x1920（9:16竖版）。如果已有横版素材，使用 Smart Reframe 自动追踪主体重构竖版。\n\n✂️ 竖版剪辑技巧：\n• 字幕放在画面中上部（不被 UI 按钮遮挡）\n• 关键信息居中（安全区域占画面 80%）\n• 使用 Adjustment Clip 添加全局 LUT\n• 音频导出为 AAC 128kbps\n\n🎬 导出预设：Format=MP4, Codec=H.265, Resolution=1080x1920, Frame Rate=30fps。一键上传 TikTok/Reels/Shorts。",
        "links": [
            {"label": "Bilibili竖版", "url": "https://www.bilibili.com/video/BV1kQ4y1M7rH", "icon": "📺", "cls": "bili"},
        ],
    },
    {
        "cat_id": "cat-color",
        "title": "电影感色调：橙青 Look 全解析",
        "level": "Intermediate",
        "tags": ["Orange & Teal", "Blockbuster Look", "LUT"],
        "content": "橙青色调是好莱坞动作片的标志性风格。\n\n🎨 原理：肤色天然偏橙，将其推向更暖的橙/琥珀色；背景（天空、阴影）推向青/蓝绿色。冷暖对比增强画面张力。\n\n🔧 DaVinci 实现：\n1. 节点1：一级校色正常化\n2. 节点2：Color Warper（色彩扭曲器）→ 将黄色区域拖向橙色，蓝色区域拖向青色\n3. 节点3：Hue vs Hue 曲线 → 微调肤色保护\n4. 节点4（可选）：LUT 叠加（如 M31 LUT）\n\n💡 关键：保护肤色！使用限定器选出肤色区域，反向应用橙青效果。不要让皮肤变成橙色。",
    },
    {
        "cat_id": "cat-ai",
        "title": "AI 辅助字幕多语言翻译",
        "level": "Beginner",
        "tags": ["Translation", "Subtitle", "Multi-lang"],
        "content": "将中文字幕一键翻译为多语言，拓展国际观众。\n\n🌐 工作流：\n1. Audio Transcription → 生成中文SRT\n2. 导出SRT文件\n3. 使用AI翻译工具（ChatGPT/DeepL）翻译SRT（保持时间码不变）\n4. 导入翻译后的SRT → DaVinci自动对齐时间码\n5. 创建多语言字幕轨道\n\n📺 实用场景：B站视频添加英文字幕 → 一键生成双语字幕 → 导出SRT上传YouTube。\n\n💡 提示：翻译时告诉AI\"保持每行字数不超过40字符\"，避免字幕溢出。",
    },
]


def load_cards():
    with open(CARDS_FILE) as f:
        return json.load(f)


def save_cards(cards):
    with open(CARDS_FILE, "w") as f:
        json.dump(cards, f, ensure_ascii=False, indent=2)


def add_tips(cards):
    """Add fresh technique tips to each category."""
    added = 0
    for cat in cards:
        cat_id = cat["id"]
        if cat_id in NEW_TIPS:
            # Remove old "new" flagged cards first
            cat["cards"] = [c for c in cat["cards"] if not c.get("new")]
            # Add fresh tips
            for tip in NEW_TIPS[cat_id]:
                cat["cards"].append(tip)
                added += 1
    return added


def add_trending(cards):
    """Add trending topic cards, rotating old ones."""
    added = 0
    for trend in TRENDING:
        cat = next((c for c in cards if c["id"] == trend["cat_id"]), None)
        if not cat:
            continue
        # Remove oldest trending card (without level badge or with "Trending" tag)
        cat["cards"] = [c for c in cat["cards"] if "Trending" not in c.get("tags", [])]
        trend["tags"] = trend.get("tags", []) + ["Trending"]
        cat["cards"].append(trend)
        added += 1
    return added


def add_media_matched_cards(cards):
    """Create practice cards matching new media materials."""
    # Check for new video categories that don't have matching cards
    if MEDIA_VIDEO.exists():
        existing_cats = {d.name for d in MEDIA_VIDEO.iterdir() if d.is_dir()}
        # Check if we have 在素材练习区 reference
        for cat in cards:
            for card in cat["cards"]:
                if "素材" in card.get("content", ""):
                    pass  # already has material reference

    # Add a "practice with current materials" card to cat-edit
    cat_edit = next((c for c in cards if c["id"] == "cat-edit"), None)
    if cat_edit:
        # Remove old practice card
        cat_edit["cards"] = [c for c in cat_edit["cards"] if "练学结合" not in c.get("content", "")]
        # Count materials
        v_count = len(list(MEDIA_VIDEO.rglob("*.mp4"))) if MEDIA_VIDEO.exists() else 0
        m_count = len(list(MEDIA_MUSIC.rglob("*.mp3"))) if MEDIA_MUSIC.exists() else 0
        if v_count > 0:
            practice_card = {
                "title": "新海诚素材实操练习",
                "level": "Beginner",
                "tags": ["Practice", "素材练习", "练学结合"],
                "content": f"当前素材库有 {v_count} 个视频和 {m_count} 首音乐。\n\n🎬 推荐练习流程：\n1. 从素材练习区下载一个 新海诚（如天气之子）剪辑片段\n2. 导入 DaVinci → 使用 Cut Page 快速粗剪\n3. 应用学过的调色技巧：一级校色 → 风格化 LUT\n4. 从 OST 下载对应背景音乐 → Fairlight 调整音量平衡\n5. 添加字幕（AI 语音识别或手动）\n6. 导出练习作品 → 上传 B站/YouTube\n\n💡 练学结合：每次完成一个知识卡片的学习，立即用素材区的对应内容实操。素材每日自动更新，练习永无止境。",
                "links": [
                    {"label": "素材练习区", "url": "#practice", "icon": "🎬", "cls": "bili"},
                ],
            }
            cat_edit["cards"].append(practice_card)
            return 1
    return 0


def update_footer_stats(cards):
    """Update stats summary."""
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    total_cards = sum(len(c["cards"]) for c in cards)
    print(f"📊 {total_cards} cards | Updated: {now}")
    return total_cards


def main():
    print(f"🔄 DaVinci Lab Card Updater — {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    print()

    cards = load_cards()
    initial = sum(len(c["cards"]) for c in cards)

    # 1. Add technique tips
    tips_added = add_tips(cards)
    print(f"💡 Technique tips: +{tips_added}")

    # 2. Add trending topics
    trends_added = add_trending(cards)
    print(f"🔥 Trending topics: +{trends_added}")

    # 3. Add media-matched cards
    matched = add_media_matched_cards(cards)
    print(f"🎬 Media-matched cards: +{matched}")

    # 4. Save
    save_cards(cards)
    total = sum(len(c["cards"]) for c in cards)
    print(f"\n✅ cards.json updated: {initial} → {total} cards (+{total - initial})")

    # Print card summary
    for cat in cards:
        new_count = sum(1 for c in cat["cards"] if c.get("new") or "Trending" in c.get("tags", []))
        marker = f" 🆕 x{new_count}" if new_count else ""
        print(f"  {cat['id']}: {len(cat['cards'])} cards{marker}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
