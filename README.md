# AI 작업일지

AI와 함께 무언가를 만들고, 실패까지 기록하는 작업 일지.
[Hugo](https://gohugo.io/)로 만들고 GitHub Pages로 배포한다. 추가 비용 0원.

## 구조

| 위치 | 내용 |
|---|---|
| `content/posts/` | 글. 파일 하나 = 글 하나 (마크다운) |
| `content/about.md` | 소개 페이지 |
| `data/series.yaml` | 연재 목록(글이 없어도 '연재' 페이지에 표시) |
| `data/site.yaml` | 첫 화면 문구, 강조 연재, 추천 글, 공지 배너, 메뉴, 소셜 링크 |
| `layouts/partials/invest-disclaimer.html` | '투자 권유 아님' 문구 (운영원칙 §3, 세 문장) |
| `layouts/partials/coupang-disclosure.html` | 쿠팡 파트너스 대가성 문구 |
| `hugo.toml` | 사이트 설정 (제목, 닉네임, 분류, 검색·분석 ID) |
| `static/admin/` | 관리자 페이지 (Sveltia CMS) |
| `static/images/og-default.png` | 공유 미리보기 기본 그림 (홈·목록) |
| `assets/images/og-base.png`, `og-dot-*.png` + `assets/fonts/` | 글마다 글자형 공유 카드(연재·제목·작은 글·불 표시)를 자동으로 만든다(`layouts/partials/og-image.html`). 머리말 `cardLines`·`cardNote`·`cardIcons`로 조절. 대표 이미지(`image`)를 넣으면 그 그림을 쓴다. 글꼴: Pretendard(OFL) |
| `.github/workflows/pages.yml` | main에 올리면 자동 빌드·배포 |

분류는 세 가지다.

- **categories (주제)**: 큰 주제. 예: `AI 퀀트`. 새 주제는 글 머리말에 적기만 하면 생긴다.
- **series (연재)**: 순서가 있는 묶음. 첫 연재는 `100만 원으로 AI 퀀트 만들기`. `seriesOrder`로 편 순서를 정한다.
- **tags**: 자유 키워드.

## 새 글 쓰기

```bash
hugo new content posts/quant-01-start.md --kind quant   # AI 퀀트 연재 글 (투자 문구 자동 ON)
hugo new content posts/some-topic.md                     # 그 밖의 글
```

머리말(맨 위 `---` 사이)에서 쓰는 값:

```yaml
draft: true                 # true면 공개 사이트에 안 나온다. 발행할 때 false로.
slug: "quant-01-start"      # 주소에 쓸 영문 이름
categories: ["AI 퀀트"]
series: ["100만 원으로 AI 퀀트 만들기"]
seriesOrder: 1
investDisclaimer: true      # 글 첫머리에 '투자 권유 아님' 문구 자동 삽입
coupangDisclosure: false    # 쿠팡 파트너스 링크가 있으면 true
```

**문구 깜빡 방지**: 스위치를 꺼 두고 잊어도 아래 경우에는 문구가 자동으로 들어가고, 빌드 로그에 경고가 남는다.
- 본문에 쿠팡 링크(`hugo.toml`의 `affiliateDomains`)가 있으면 → 쿠팡 파트너스 문구를 **글 맨 위**에
- 주제가 `AI 퀀트`(`investCategories`)면 → 투자 권유 아님 문구를 그 아래에
- 쿠팡 링크에는 `rel="sponsored nofollow"`와 "광고" 표시가 자동으로 붙는다.

글 끝에는 "다음 기록도 받아 보세요" 안내가 붙는다. 사이트 설정의 소셜 링크에 Threads를 넣으면 Threads 버튼이 생기고, 없으면 RSS만 보인다.

본문 중간에 문구를 직접 넣을 때는 단축코드를 쓴다.

```
{{< invest-disclaimer >}}
{{< coupang-disclosure >}}
{{< unverified >}}탐색 단계 결과{{< /unverified >}}
```

> ⚠️ 이 저장소는 공개 저장소가 된다. **발행 전 초안, Drive 자료, 개인정보는 저장소에 올리지 않는다.**
> `draft: true` 글도 저장소에는 보이므로, 초안은 Drive에서 다듬고 발행할 때만 여기에 넣는다.
> (`content/posts/example-structure.md`는 구조 확인용 예시라 예외.)

## 관리자 페이지 (/admin)

[Sveltia CMS](https://github.com/sveltia/sveltia-cms)로 만든 관리자 화면. 서버도 비용도 없다. 휴대폰 브라우저에서도 된다.
글을 저장하면 저장소에 커밋되고, 자동으로 사이트가 다시 만들어진다.

주소: `https://offworkceo.com/admin/`

**로그인 준비 (한 번만)**
1. GitHub → Settings → Developer settings → Personal access tokens → **Fine-grained tokens** → Generate new token
2. Repository access: **Only select repositories → ai-worklog**
3. Permissions → Repository permissions → **Contents: Read and write**
4. 만료일은 90일 정도로. 만든 토큰을 복사해 둔다.
5. `/admin/` 접속 → Sign In 버튼 옆 작은 화살표 → **Use Personal Access Token** → 붙여 넣기
   (토큰은 그 브라우저에만 저장된다. 공용 PC에서는 쓰고 나서 로그아웃.)

**쓰는 흐름**
- 블로그 담당 AI가 초안을 `draft: true`로 넣어 둔다 → 관리자에서 읽고 고친다 → "초안" 스위치를 끄고 저장하면 발행.
- **예약 발행**: "예약 발행일"을 미래로 정하고 초안을 끄면, 그 시각 이후 3시간 안에 자동 공개된다.
- "설정 > 사이트 설정"에서 고칠 수 있는 것: 첫 화면 문구, 홈에 강조할 연재, 추천(고정) 글, 상단 공지 배너, 메뉴 이름·순서, 소셜 링크.
- 색·배치·구조는 코드(`static/css/style.css`, `layouts/`)에서 관리한다. 사이트 일관성을 위해 관리자 화면에는 넣지 않았다.
- 연재 목록, 소개 페이지도 "설정"에서 고친다. 새 주제는 `static/admin/config.yml`의 categories options에 추가.

## 검색·공유·분석 설정

`hugo.toml`의 `[params]`에서 값만 채우면 켜진다. (빈칸이면 꺼짐)

| 항목 | 넣을 값 | 어디서 받나 |
|---|---|---|
| `googleSiteVerification` | HTML 태그의 content 값 | Google Search Console → 속성 추가(URL 접두어) → HTML 태그 |
| `naverSiteVerification` | HTML 태그의 content 값 | 네이버 서치어드바이저 → 사이트 등록 → HTML 태그 |
| `cloudflareAnalyticsToken` | 토큰 | Cloudflare → Web Analytics → 사이트 추가 (무료, 쿠키 없음, 추천) |
| `ga4Id` | `G-XXXXXXX` | Google Analytics 4 |
| `[params.waline] serverURL` | 댓글 서버 주소 | 아래 '좋아요·댓글' 참고 |

이미 들어 있는 것: 사이트맵(`/sitemap.xml`), RSS(`/index.xml`), robots.txt, 글별 설명·공유 미리보기(OG) 이미지, 구조화 데이터(BlogPosting), 초안 noindex.
검색 등록 후 두 콘솔에 사이트맵 주소를 제출한다.

## 좋아요·댓글 (Waline)

Threads에서 들어오는 독자는 GitHub 계정이 없는 경우가 많아서, **로그인 없이 닉네임만으로** 쓰는 [Waline](https://waline.js.org/)을 쓴다.
글 끝에 공감 버튼 3개(좋아요 · 배웠어요 · 응원해요)와 댓글 칸이 붙는다. 댓글마다 좋아요도 누를 수 있다.

**켜는 방법 (공개할 때, 한 번만, 0원)**
1. <https://waline.js.org/en/guide/get-started/> 의 Vercel 배포 버튼 → GitHub로 로그인 → 프로젝트 이름(예: `ai-worklog-comments`) → Create
2. Vercel 프로젝트 → Storage → **Neon**(Postgres) 무료 DB 만들기 → Neon SQL Editor에서 `waline.pgsql` 실행
3. Settings → Environment Variables에 추가 후 Redeploy
   - `COMMENT_AUDIT=true` : **승인한 댓글만 공개** (투자 블로그는 종목 홍보 스팸이 많아 처음엔 켜 두기)
   - `SITE_NAME=AI 작업일지`, `SITE_URL=블로그 주소`
4. `서버주소/ui/register` 에서 가입 → 첫 가입자가 관리자. 댓글 승인·삭제는 `서버주소/ui`
5. `hugo.toml`의 `[params.waline] serverURL`에 서버 주소를 넣으면 켜진다.

참고: 댓글 데이터는 내 Neon DB에만 저장된다. 이메일은 선택 입력이고 공개되지 않는다.
Vercel 무료(Hobby) 플랜은 개인용 기준이라, 나중에 수익이 커지면 약관을 다시 확인한다.

## 내 컴퓨터에서 미리보기

1. Hugo 설치 (extended 아니어도 됨)
   - Windows: `winget install Hugo.Hugo.Extended`
   - macOS: `brew install hugo`
2. 저장소 폴더에서 실행
   ```bash
   hugo server -D     # -D: 초안까지 보기
   ```
3. 브라우저에서 http://localhost:1313 열기

## 배포 (GitHub Pages)

처음 한 번만:

1. 저장소를 **Public**으로 바꾼다 (무료 요금제는 공개 저장소만 Pages 가능).
   Settings → General → Danger Zone → Change visibility
2. Settings → Pages → Build and deployment → Source를 **GitHub Actions**로 선택.
3. Actions 탭에서 `Deploy to GitHub Pages`를 실행(또는 main에 push).
4. 주소: 도메인을 연결하기 전에는 `https://nohmalu-celll.github.io/ai-worklog/`, 연결 뒤에는 `https://offworkceo.com/` (아래 도메인 연결 참고)

그다음부터는 main에 올릴 때마다 자동 배포된다. 공개 빌드는 `draft: true` 글을 빼고 만든다.

## 개인 도메인 연결 (offworkceo.com, 가비아)

기본 주소는 `https://offworkceo.com` (www 없이). `www.offworkceo.com`은 GitHub가 자동으로 기본 주소로 넘겨 준다.

**지금 해도 되는 것 (저장소가 비공개여도 됨)**
1. GitHub 프로필 사진 → Settings → (왼쪽) Pages → **Add a domain** → `offworkceo.com` → Add domain.
2. 화면에 나온 TXT 레코드를 가비아 DNS에 추가: 호스트 `_github-pages-challenge-nohmalu-celll`, 값은 GitHub 화면의 값 그대로.
3. 몇 분~24시간 뒤 GitHub 화면에서 **Verify**. TXT 레코드는 지우지 않는다(지우면 확인이 풀린다).

**공개하는 날 (저장소 공개 뒤)**
1. 저장소 Settings → Pages → Source: **GitHub Actions**.
2. 같은 화면 Custom domain에 `offworkceo.com` 입력 → Save. (Actions 배포 방식은 `CNAME` 파일이 필요 없다.)
3. 그다음에 가비아 DNS 추가 (GitHub 문서: 도메인을 저장소에 먼저 넣고 DNS를 나중에)
   - A 레코드 4개, 호스트 `@`: `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`
   - (선택) AAAA 4개, 호스트 `@`: `2606:50c0:8000::153`, `2606:50c0:8001::153`, `2606:50c0:8002::153`, `2606:50c0:8003::153`
   - CNAME 1개, 호스트 `www`: `nohmalu-celll.github.io` (저장소 이름은 붙이지 않는다)
   - `*` (와일드카드) 레코드는 만들지 않는다. 가로채기 위험.
4. DNS 확인이 끝나면(최대 24시간) Pages 화면에서 **Enforce HTTPS** 체크.
5. Actions에서 배포를 한 번 다시 실행 → 공유 미리보기·사이트맵 주소가 `https://offworkceo.com/`으로 바뀐다.

참고: <https://docs.github.com/pages/configuring-a-custom-domain-for-your-github-pages-site>

## 문구 바꾸기

- 투자 권유 아님 문구: `layouts/partials/invest-disclaimer.html` 한 곳만 고치면 모든 글에 반영.
- 쿠팡 파트너스 문구: `layouts/partials/coupang-disclosure.html`. 쿠팡 파트너스가 정한 문구를 그대로 쓴다.
- 닉네임: `hugo.toml`의 `author`, 소개 페이지 `content/about.md`.

## 웹툰 올리기

1. 컷 PNG를 블로그용 JPG로 바꾼다(AI 생성 표시 메타데이터는 그대로 옮겨진다):
   `python3 tools/webtoon-cuts.py <컷 PNG 폴더> static/images/webtoon/kimceo-04`
2. 글을 `content/posts/` 에 만들고 머리말에 `categories: ["웹툰"]`, `series: ["김대표, AI 직원을 뽑다"]`, `seriesOrder: 4`, `cutDir: /images/webtoon/kimceo-04` 를 적는다. 선택: `thumbCut`(목록 그림), `shareCut`(공유 미리보기 그림).
3. 본문에서 컷 자리는 `{{< cut 1 >}}` 처럼 쓴다. 컷이 이어지면 틈 없이 붙는다.
4. 웹툰 화에는 '창작물·AI 그림' 안내가 자동으로 붙고, 투자 문구는 붙지 않는다. 화 끝에 이전 화·다음 화가 먼저 나온다.
5. 홈 맨 앞 연재(`data/site.yaml` 의 featuredSeries)가 웹툰이면 첫 화면 오른쪽에 웹툰 카드가 나온다.
