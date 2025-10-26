"""SEO 최적화 플러그인 설정"""
import os

# module_name은 플러그인 폴더 이름
module_name = os.path.basename(os.path.dirname(os.path.realpath(__file__)))

# 라우터 prefix
router_prefix = "/seo"
admin_router_prefix = ""

# 템플릿 경로
TEMPLATE_PATH = f"{module_name}/templates"

# 관리자 메뉴
admin_menu = {
    f"{module_name}": [
        {
            "name": "SEO 최적화",
            "url": "",
            "tag": "",
        },
        {
            "id": module_name + "1",
            "name": "SEO 설정",
            "url": "/seo/config",
            "tag": "seo_config",
        },
        {
            "id": module_name + "2",
            "name": "사이트맵 관리",
            "url": "/seo/sitemap",
            "tag": "seo_sitemap",
        },
        {
            "id": module_name + "3",
            "name": "Robots.txt",
            "url": "/seo/robots",
            "tag": "seo_robots",
        },
    ]
}

# 기본 SEO 설정
DEFAULT_SEO = {
    "site_name": "G6 Community",
    "site_description": "그누보드 6 Python 기반 커뮤니티",
    "site_keywords": "그누보드,커뮤니티,게시판,파이썬,fastapi",
    "og_type": "website",
    "twitter_card": "summary_large_image",
    "enable_sitemap": True,
    "enable_rss": True,
    "enable_indexnow": False,
    "indexnow_key": "",
}

# 기본 Robots.txt
DEFAULT_ROBOTS_TXT = """User-agent: *
Allow: /
Disallow: /admin/
Disallow: /bbs/login
Disallow: /bbs/register
Disallow: /bbs/password

Sitemap: {site_url}/sitemap.xml
"""
