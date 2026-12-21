# AI 작업일지

AI와 함께 무언가를 만들고, 실패까지 기록하는 작업 일지.
[Hugo](https://gohugo.io/)로 만들고 GitHub Pages로 배포한다. 추가 비용 0원.

## 구조

| 위치 | 내용 |
|---|---|
| `content/posts/` | 글. 파일 하나 = 글 하나 (마크다운) |
| `content/about.md` | 소개 페이지 |
| `data/series.yaml` | 연재 목록(글이 없어도 '연재' 페이지에 표시) |
| `layouts/partials/invest-disclaimer.html` | '투자 권유 아님' 문구 (운영원칙 §3, 세 문장) |
| `layouts/partials/coupang-disclosure.html` | 쿠팡 파트너스 대가성 문구 |
| `hugo.toml` | 사이트 설정 (제목, 닉네임, 메뉴, 분류) |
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

본문 중간에 문구를 직접 넣을 때는 단축코드를 쓴다.

```
{{< invest-disclaimer >}}
{{< coupang-disclosure >}}
{{< unverified >}}탐색 단계 결과{{< /unverified >}}
```

> ⚠️ 이 저장소는 공개 저장소가 된다. **발행 전 초안, Drive 자료, 개인정보는 저장소에 올리지 않는다.**
> `draft: true` 글도 저장소에는 보이므로, 초안은 Drive에서 다듬고 발행할 때만 여기에 넣는다.
> (`content/posts/example-structure.md`는 구조 확인용 예시라 예외.)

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
4. 주소: `https://nohmalu-celll.github.io/ai-worklog/`

그다음부터는 main에 올릴 때마다 자동 배포된다. 공개 빌드는 `draft: true` 글을 빼고 만든다.

## 개인 도메인 연결 (나중에)

예: `example.com`을 샀다고 할 때.

1. **GitHub**: Settings → Pages → Custom domain에 `example.com` 입력 → Save.
   (Actions 배포 방식에서는 `CNAME` 파일이 필요 없다. 이 설정이 대신한다.)
2. **도메인 업체 DNS 설정**
   - 루트 도메인(`example.com`): A 레코드 4개
     ```
     185.199.108.153
     185.199.109.153
     185.199.110.153
     185.199.111.153
     ```
     (IPv6도 쓰려면 AAAA: `2606:50c0:8000::153`, `2606:50c0:8001::153`, `2606:50c0:8002::153`, `2606:50c0:8003::153`)
   - `www.example.com`: CNAME 레코드 → `nohmalu-celll.github.io`
3. DNS가 퍼질 때까지 기다린다(몇 분~48시간). 확인 후 Pages 화면에서 **Enforce HTTPS** 체크.
4. 보안 권장: GitHub 계정 Settings → Pages → **Verified domains**에 도메인을 등록해 두면 남이 도메인을 가로채지 못한다.
5. 다시 Actions를 한 번 실행하면 사이트 주소(baseURL)가 새 도메인으로 바뀐다.

참고: <https://docs.github.com/pages/configuring-a-custom-domain-for-your-github-pages-site>

## 문구 바꾸기

- 투자 권유 아님 문구: `layouts/partials/invest-disclaimer.html` 한 곳만 고치면 모든 글에 반영.
- 쿠팡 파트너스 문구: `layouts/partials/coupang-disclosure.html`. 쿠팡 파트너스가 정한 문구를 그대로 쓴다.
- 닉네임: `hugo.toml`의 `author`, 소개 페이지 `content/about.md`.
