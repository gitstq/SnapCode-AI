"""
SnapCode-AI Social Presets - Platform-specific size and style presets
Supports 15+ social media platforms with optimized dimensions
"""

from typing import Dict, Optional, Tuple


class SocialPreset:
    """Represents a social media platform screenshot preset"""

    def __init__(
        self,
        name: str,
        display_name: str,
        width: int,
        height: int,
        description: str,
        icon: str = "📱",
        recommended_font_size: int = 14,
        recommended_padding: int = 40,
    ):
        self.name = name
        self.display_name = display_name
        self.width = width
        self.height = height
        self.description = description
        self.icon = icon
        self.recommended_font_size = recommended_font_size
        self.recommended_padding = recommended_padding

    @property
    def aspect_ratio(self) -> str:
        """Return aspect ratio as string"""
        from math import gcd
        g = gcd(self.width, self.height)
        return f"{self.width // g}:{self.height // g}"


class SocialPresets:
    """Manages social media platform presets"""

    PRESETS: Dict[str, SocialPreset] = {}

    @classmethod
    def init_presets(cls):
        """Initialize all built-in presets"""
        if cls.PRESETS:
            return

        # === Chinese Social Platforms ===
        cls.PRESETS["wechat-moments"] = SocialPreset(
            name="wechat-moments",
            display_name="微信朋友圈",
            width=1080,
            height=1080,
            description="微信朋友圈正方形图片，1:1比例",
            icon="💬",
            recommended_font_size=13,
            recommended_padding=48,
        )

        cls.PRESETS["wechat-article"] = SocialPreset(
            name="wechat-article",
            display_name="微信公众号",
            width=900,
            height=500,
            description="微信公众号文章配图，16:9比例",
            icon="📰",
            recommended_font_size=14,
            recommended_padding=40,
        )

        cls.PRESETS["xiaohongshu"] = SocialPreset(
            name="xiaohongshu",
            display_name="小红书",
            width=1080,
            height=1440,
            description="小红书竖版图片，3:4比例",
            icon="📕",
            recommended_font_size=16,
            recommended_padding=56,
        )

        cls.PRESETS["bilibili-dynamic"] = SocialPreset(
            name="bilibili-dynamic",
            display_name="B站动态",
            width=960,
            height=540,
            description="B站动态配图，16:9比例",
            icon="📺",
            recommended_font_size=13,
            recommended_padding=36,
        )

        cls.PRESETS["douyin"] = SocialPreset(
            name="douyin",
            display_name="抖音",
            width=1080,
            height=1920,
            description="抖音竖版视频封面，9:16比例",
            icon="🎵",
            recommended_font_size=18,
            recommended_padding=64,
        )

        cls.PRESETS["zhihu"] = SocialPreset(
            name="zhihu",
            display_name="知乎",
            width=896,
            height=448,
            description="知乎文章配图，2:1比例",
            icon="💡",
            recommended_font_size=13,
            recommended_padding=36,
        )

        cls.PRESETS["weibo"] = SocialPreset(
            name="weibo",
            display_name="微博",
            width=1080,
            height=608,
            description="微博配图，16:9比例",
            icon="🔥",
            recommended_font_size=14,
            recommended_padding=40,
        )

        # === International Social Platforms ===
        cls.PRESETS["twitter-x"] = SocialPreset(
            name="twitter-x",
            display_name="X (Twitter)",
            width=1200,
            height=675,
            description="X/Twitter推文配图，16:9比例",
            icon="🐦",
            recommended_font_size=14,
            recommended_padding=48,
        )

        cls.PRESETS["linkedin"] = SocialPreset(
            name="linkedin",
            display_name="LinkedIn",
            width=1200,
            height=627,
            description="LinkedIn文章配图，1.91:1比例",
            icon="💼",
            recommended_font_size=14,
            recommended_padding=48,
        )

        cls.PRESETS["instagram-post"] = SocialPreset(
            name="instagram-post",
            display_name="Instagram Post",
            width=1080,
            height=1080,
            description="Instagram帖子，1:1比例",
            icon="📸",
            recommended_font_size=15,
            recommended_padding=48,
        )

        cls.PRESETS["instagram-story"] = SocialPreset(
            name="instagram-story",
            display_name="Instagram Story",
            width=1080,
            height=1920,
            description="Instagram快拍，9:16比例",
            icon="📱",
            recommended_font_size=18,
            recommended_padding=64,
        )

        cls.PRESETS["facebook"] = SocialPreset(
            name="facebook",
            display_name="Facebook",
            width=1200,
            height=630,
            description="Facebook分享链接图，1.91:1比例",
            icon="👍",
            recommended_font_size=14,
            recommended_padding=48,
        )

        # === Developer Platforms ===
        cls.PRESETS["github-readme"] = SocialPreset(
            name="github-readme",
            display_name="GitHub README",
            width=1280,
            height=640,
            description="GitHub README配图，2:1比例",
            icon="🐙",
            recommended_font_size=14,
            recommended_padding=48,
        )

        cls.PRESETS["dev-to"] = SocialPreset(
            name="dev-to",
            display_name="DEV.to",
            width=1000,
            height=500,
            description="DEV.to文章封面，2:1比例",
            icon="🟢",
            recommended_font_size=14,
            recommended_padding=40,
        )

        cls.PRESETS["hashnode"] = SocialPreset(
            name="hashnode",
            display_name="Hashnode",
            width=960,
            height=540,
            description="Hashnode博客封面，16:9比例",
            icon="🟣",
            recommended_font_size=13,
            recommended_padding=36,
        )

        # === General / Custom ===
        cls.PRESETS["wide"] = SocialPreset(
            name="wide",
            display_name="宽屏 16:9",
            width=1920,
            height=1080,
            description="标准宽屏比例，适合演示文稿",
            icon="🖥️",
            recommended_font_size=16,
            recommended_padding=56,
        )

        cls.PRESETS["square"] = SocialPreset(
            name="square",
            display_name="正方形 1:1",
            width=1080,
            height=1080,
            description="正方形比例，通用社交媒体",
            icon="⬜",
            recommended_font_size=15,
            recommended_padding=48,
        )

        cls.PRESETS["portrait"] = SocialPreset(
            name="portrait",
            display_name="竖版 9:16",
            width=1080,
            height=1920,
            description="竖版比例，适合手机浏览",
            icon="📲",
            recommended_font_size=18,
            recommended_padding=64,
        )

        cls.PRESETS["og-image"] = SocialPreset(
            name="og-image",
            display_name="OG Image",
            width=1200,
            height=630,
            description="Open Graph标准图片，适合网页分享预览",
            icon="🌐",
            recommended_font_size=14,
            recommended_padding=48,
        )

    @classmethod
    def get(cls, name: str) -> Optional[SocialPreset]:
        """Get a preset by name"""
        cls.init_presets()
        return cls.PRESETS.get(name.lower())

    @classmethod
    def list_presets(cls) -> Dict[str, SocialPreset]:
        """Get all available presets"""
        cls.init_presets()
        return cls.PRESETS

    @classmethod
    def list_preset_names(cls) -> list:
        """Get list of all preset names"""
        cls.init_presets()
        return list(cls.PRESETS.keys())

    @classmethod
    def find_by_dimensions(cls, width: int, height: int) -> Optional[SocialPreset]:
        """Find the closest matching preset for given dimensions"""
        cls.init_presets()
        best_match = None
        best_diff = float("inf")

        for preset in cls.PRESETS.values():
            diff = abs(preset.width - width) + abs(preset.height - height)
            if diff < best_diff:
                best_diff = diff
                best_match = preset

        return best_match
