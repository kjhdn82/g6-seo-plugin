from main import app
from ..plugin_config import module_name


def register_user_router():
    """사용자 라우터 등록"""
    from .user_router import router
    # SEO 라우터는 prefix 없이 루트에 등록 (sitemap.xml, robots.txt 등)
    app.include_router(
        router,
        tags=[module_name],
        include_in_schema=False
    )
