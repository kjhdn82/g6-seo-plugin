# SEO 최적화 플러그인 설치 가이드

## 📦 설치 방법

### 1️⃣ 파일 복사

```
g6_seo/ 폴더를 plugin/ 폴더에 복사
```

복사 경로:
```
[G6 설치 경로]/plugin/g6_seo/
```

### 2️⃣ 플러그인 활성화

1. 관리자 페이지 접속
2. **플러그인 관리** 메뉴로 이동
3. **SEO 최적화 플러그인** 찾기
4. **활성화** 버튼 클릭

### 3️⃣ SEO 설정

1. **플러그인 관리** → **SEO 설정**
2. **메타 태그** 설정
   - 사이트 제목
   - 메타 설명
   - 메타 키워드
   - Open Graph 설정
3. **설정 저장**

---

## ✅ 설치 확인

페이지 소스에서 메타 태그가 추가되었는지 확인:
```html
<meta name="description" content="...">
<meta property="og:title" content="...">
```

---

## 🔍 기능

- **메타 태그 관리**: SEO를 위한 메타 태그 자동 생성
- **Open Graph**: 소셜 미디어 공유 최적화
- **Sitemap 생성**: XML 사이트맵 자동 생성
- **Robots.txt 관리**: 검색 엔진 크롤러 제어

---

## 📋 추가 설정

### Sitemap 생성
```
http://[도메인]/seo/sitemap.xml
```

### Robots.txt 관리
관리자 페이지에서 robots.txt 내용을 직접 편집할 수 있습니다.

---

## 📞 지원

- GitHub: [G6 Repository]
- 문의: [support@gnuboard.com]

