"""SEO 플러그인 사용자 라우터 - Sitemap, RSS, Robots.txt"""
from fastapi import APIRouter, Request, Depends, Response
from sqlalchemy.orm import Session
from datetime import datetime

from core.database import get_db
from core.models import Board, WriteBaseModel
from ..models import SEOConfig

router = APIRouter()


@router.get("/sitemap.xml")
async def generate_sitemap(request: Request, db: Session = Depends(get_db)):
    """사이트맵 XML 자동 생성"""
    config = db.query(SEOConfig).first()
    
    if not config or not config.enable_sitemap:
        return Response(content="Sitemap disabled", media_type="text/plain")
    
    base_url = str(request.base_url).rstrip('/')
    
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n'
    xml += '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    
    # 메인 페이지
    xml += '  <url>\n'
    xml += f'    <loc>{base_url}/</loc>\n'
    xml += f'    <lastmod>{datetime.now().strftime("%Y-%m-%d")}</lastmod>\n'
    xml += '    <changefreq>daily</changefreq>\n'
    xml += '    <priority>1.0</priority>\n'
    xml += '  </url>\n'
    
    # 게시판 페이지들
    boards = db.query(Board).all()
    for board in boards:
        xml += '  <url>\n'
        xml += f'    <loc>{base_url}/bbs/board/{board.bo_table}</loc>\n'
        xml += f'    <lastmod>{datetime.now().strftime("%Y-%m-%d")}</lastmod>\n'
        xml += '    <changefreq>daily</changefreq>\n'
        xml += '    <priority>0.8</priority>\n'
        xml += '  </url>\n'
    
    # 쇼핑몰 페이지 (g6_shop 플러그인이 활성화되어 있으면)
    xml += '  <url>\n'
    xml += f'    <loc>{base_url}/shop</loc>\n'
    xml += f'    <lastmod>{datetime.now().strftime("%Y-%m-%d")}</lastmod>\n'
    xml += '    <changefreq>daily</changefreq>\n'
    xml += '    <priority>0.9</priority>\n'
    xml += '  </url>\n'
    
    xml += '</urlset>'
    
    return Response(content=xml, media_type="application/xml")


@router.get("/rss.xml")
async def generate_rss(request: Request, db: Session = Depends(get_db)):
    """RSS 피드 자동 생성"""
    config = db.query(SEOConfig).first()
    
    if not config or not config.enable_rss:
        return Response(content="RSS disabled", media_type="text/plain")
    
    base_url = str(request.base_url).rstrip('/')
    site_name = config.site_name or "G6 Community"
    site_description = config.site_description or "G6 Community RSS Feed"
    
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n'
    xml += '<rss version="2.0">\n'
    xml += '<channel>\n'
    xml += f'  <title>{site_name}</title>\n'
    xml += f'  <link>{base_url}</link>\n'
    xml += f'  <description>{site_description}</description>\n'
    xml += f'  <language>ko</language>\n'
    xml += f'  <lastBuildDate>{datetime.now().strftime("%a, %d %b %Y %H:%M:%S +0900")}</lastBuildDate>\n'
    
    # 최근 게시글들 (구현 가능하면 추가)
    # 지금은 기본 채널만 생성
    
    xml += '</channel>\n'
    xml += '</rss>'
    
    return Response(content=xml, media_type="application/xml")


@router.get("/robots.txt")
async def get_robots_txt(request: Request, db: Session = Depends(get_db)):
    """Robots.txt 반환"""
    config = db.query(SEOConfig).first()
    
    base_url = str(request.base_url).rstrip('/')
    
    if config and config.robots_txt:
        robots_content = config.robots_txt.replace('{site_url}', base_url)
    else:
        from ..plugin_config import DEFAULT_ROBOTS_TXT
        robots_content = DEFAULT_ROBOTS_TXT.replace('{site_url}', base_url)
    
    return Response(content=robots_content, media_type="text/plain")


@router.get("/status")
async def seo_status(db: Session = Depends(get_db)):
    """SEO 플러그인 상태"""
    config = db.query(SEOConfig).first()
    
    if not config:
        return {"enabled": False}
    
    return {
        "enabled": True,
        "sitemap": config.enable_sitemap,
        "rss": config.enable_rss,
        "indexnow": config.enable_indexnow,
    }
