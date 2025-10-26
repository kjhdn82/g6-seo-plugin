"""SEO 플러그인 데이터베이스 모델"""
from datetime import datetime
from sqlalchemy import Column, Integer, String, Boolean, DateTime, Text
from core.database import DBConnect
from core.models import Base


class SEOConfig(Base):
    """SEO 설정 테이블"""
    __tablename__ = DBConnect().table_prefix + "seo_config"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    site_name = Column(String(200), nullable=False, default="")
    site_description = Column(Text, default="")
    site_keywords = Column(Text, default="")
    og_type = Column(String(50), default="website")
    og_image = Column(String(500), default="")
    twitter_card = Column(String(50), default="summary_large_image")
    
    # 기능 활성화
    enable_sitemap = Column(Boolean, default=True)
    enable_rss = Column(Boolean, default=True)
    enable_indexnow = Column(Boolean, default=False)
    
    # IndexNow 설정
    indexnow_key = Column(String(100), default="")
    
    # Robots.txt
    robots_txt = Column(Text, default="")
    
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)


class SEOPage(Base):
    """페이지별 SEO 설정 테이블"""
    __tablename__ = DBConnect().table_prefix + "seo_page"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    page_url = Column(String(500), nullable=False, unique=True, index=True)
    page_title = Column(String(200), default="")
    page_description = Column(Text, default="")
    page_keywords = Column(Text, default="")
    og_image = Column(String(500), default="")
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)


class SEOIndexNowLog(Base):
    """IndexNow 전송 로그"""
    __tablename__ = DBConnect().table_prefix + "seo_indexnow_log"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    url = Column(String(500), nullable=False)
    status_code = Column(Integer)
    response = Column(Text)
    created_at = Column(DateTime, default=datetime.now)

