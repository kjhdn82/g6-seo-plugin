"""SEO 최적화 플러그인"""
__all__ = ["admin", "user"]

from .admin import register_admin_menu, register_admin_router
from .user import register_user_router


def register_plugin():
    """플러그인 활성화시 실행"""
    # 데이터베이스 테이블 생성
    from core.database import DBConnect
    from core.models import Base
    from .models import SEOConfig, SEOPage, SEOIndexNowLog
    from .plugin_config import DEFAULT_SEO, DEFAULT_ROBOTS_TXT
    
    try:
        Base.metadata.create_all(
            bind=DBConnect().engine,
            tables=[
                SEOConfig.__table__,
                SEOPage.__table__,
                SEOIndexNowLog.__table__
            ],
            checkfirst=True
        )
        print("✅ SEO tables created successfully")
        
        # 기본 SEO 설정 생성
        _create_default_config()
        
    except Exception as e:
        print(f"❌ SEO Table Creation Error: {e}")
    
    # 라우터 등록
    register_admin_router()
    register_user_router()


def _create_default_config():
    """기본 SEO 설정 생성"""
    from core.database import DBConnect
    from .models import SEOConfig
    from .plugin_config import DEFAULT_SEO, DEFAULT_ROBOTS_TXT
    
    try:
        with DBConnect().sessionLocal() as db:
            # 이미 설정이 있으면 생성하지 않음
            if db.query(SEOConfig).count() > 0:
                return
            
            # 기본 설정 생성
            config = SEOConfig(**DEFAULT_SEO)
            config.robots_txt = DEFAULT_ROBOTS_TXT
            
            db.add(config)
            db.commit()
            print("✅ Default SEO config created")
            
    except Exception as e:
        print(f"❌ Default SEO config creation error: {e}")


def unregister_plugin():
    """플러그인 비활성화시 실행"""
    pass
