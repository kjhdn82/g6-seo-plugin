"""SEO 플러그인 관리자 라우터"""
from fastapi import APIRouter, Request, Form, Depends
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session

from core.database import get_db
from core.template import AdminTemplates
from ..models import SEOConfig
from ..plugin_config import TEMPLATE_PATH, admin_router_prefix, module_name, DEFAULT_SEO, DEFAULT_ROBOTS_TXT

admin_router = APIRouter(prefix=admin_router_prefix, tags=[module_name + '_admin'])
templates = AdminTemplates()


@admin_router.get("/seo/config")
async def seo_config_form(request: Request, db: Session = Depends(get_db)):
    """SEO 설정 페이지"""
    request.session["menu_key"] = module_name
    request.session["plugin_submenu_key"] = module_name + "1"
    
    config = db.query(SEOConfig).first()
    
    if not config:
        config = SEOConfig(**DEFAULT_SEO)
        config.robots_txt = DEFAULT_ROBOTS_TXT
        db.add(config)
        db.commit()
        db.refresh(config)
    
    return templates.TemplateResponse(
        f"{TEMPLATE_PATH}/admin/config.html",
        {
            "request": request,
            "config": config,
        }
    )


@admin_router.post("/seo/config")
async def seo_config_update(
    request: Request,
    site_name: str = Form(""),
    site_description: str = Form(""),
    site_keywords: str = Form(""),
    og_image: str = Form(""),
    enable_sitemap: bool = Form(False),
    enable_rss: bool = Form(False),
    enable_indexnow: bool = Form(False),
    indexnow_key: str = Form(""),
    db: Session = Depends(get_db)
):
    """SEO 설정 저장"""
    config = db.query(SEOConfig).first()
    
    if not config:
        config = SEOConfig()
        db.add(config)
    
    config.site_name = site_name
    config.site_description = site_description
    config.site_keywords = site_keywords
    config.og_image = og_image
    config.enable_sitemap = enable_sitemap
    config.enable_rss = enable_rss
    config.enable_indexnow = enable_indexnow
    config.indexnow_key = indexnow_key
    
    db.commit()
    
    return RedirectResponse(url="/admin/seo/config?saved=1", status_code=303)


@admin_router.get("/seo/sitemap")
async def seo_sitemap_page(request: Request, db: Session = Depends(get_db)):
    """사이트맵 관리 페이지"""
    request.session["menu_key"] = module_name
    request.session["plugin_submenu_key"] = module_name + "2"
    
    config = db.query(SEOConfig).first()
    base_url = str(request.base_url).rstrip('/')
    
    return templates.TemplateResponse(
        f"{TEMPLATE_PATH}/admin/sitemap.html",
        {
            "request": request,
            "config": config,
            "sitemap_url": f"{base_url}/sitemap.xml",
            "rss_url": f"{base_url}/rss.xml",
        }
    )


@admin_router.get("/seo/robots")
async def seo_robots_page(request: Request, db: Session = Depends(get_db)):
    """Robots.txt 관리 페이지"""
    request.session["menu_key"] = module_name
    request.session["plugin_submenu_key"] = module_name + "3"
    
    config = db.query(SEOConfig).first()
    base_url = str(request.base_url).rstrip('/')
    
    if not config:
        config = SEOConfig()
        config.robots_txt = DEFAULT_ROBOTS_TXT
    
    return templates.TemplateResponse(
        f"{TEMPLATE_PATH}/admin/robots.html",
        {
            "request": request,
            "config": config,
            "robots_url": f"{base_url}/robots.txt",
        }
    )


@admin_router.post("/seo/robots")
async def seo_robots_update(
    request: Request,
    robots_txt: str = Form(""),
    db: Session = Depends(get_db)
):
    """Robots.txt 저장"""
    config = db.query(SEOConfig).first()
    
    if not config:
        config = SEOConfig()
        db.add(config)
    
    config.robots_txt = robots_txt
    db.commit()
    
    return RedirectResponse(url="/admin/seo/robots?saved=1", status_code=303)
