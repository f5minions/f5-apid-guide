# F5 API Security Local Edition 가이드

F5 API Security Local Edition(LAD, Local API Discovery)의 솔루션 개요, Lab 가이드, Sales FAQ를 정리한 한국어 문서 저장소입니다. Markdown(MyST) 원본을 Sphinx로 빌드하며, Read the Docs와 연동해 게시합니다.

> ⚠️ **보안 주의** – `docs/faq/`는 F5 **INTERNAL ONLY** 자료(가격표, 내부 영업 가이드 포함)입니다. 이 폴더를 포함한 채로 **공개(Public) GitHub 저장소나 공개 Read the Docs 프로젝트에 올리지 마십시오.** 비공개(Private) 저장소 + Read the Docs for Business를 사용하거나, 공개 전에 FAQ를 제외하십시오(아래 "FAQ 항목 제외하기" 참고).

## 폴더 구조

```text
f5-apid-guide/
├── .readthedocs.yaml        # Read the Docs 빌드 설정
├── requirements.txt         # Sphinx 빌드 의존성
├── README.md
├── preview/
│   └── F5_APID_Guide_preview.html   # 단일 HTML 미리보기본 (참고용)
└── docs/
    ├── conf.py              # Sphinx 설정
    ├── index.md             # 메인 페이지
    ├── Makefile / make.bat
    ├── overview/introduction.md
    ├── lab/                 # Lab 가이드 (index + 01~05)
    ├── faq/                 # Sales FAQ (index + q01~q29, 질문 1개 = 파일 1개)
    └── _static/
        ├── css/custom.css   # Pretendard 폰트 및 테마 커스터마이징
        ├── fonts/           # PretendardVariable.woff2 + OFL 라이선스
        └── images/          # lab/, faq/ 스크린샷
```

## 로컬 빌드

```bash
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt

cd docs
make html                          # Windows: make.bat html
# 결과: docs/_build/html/index.html
```

자동 새로고침 미리보기(선택):

```bash
pip install sphinx-autobuild
sphinx-autobuild docs docs/_build/html
```

## GitHub 업로드

```bash
cd f5-apid-guide
git init
git add .
git commit -m "Initial import: F5 APID guide (overview, lab, sales FAQ)"
git branch -M main
git remote add origin https://github.com/<YOUR_GITHUB_ID>/f5-apid-guide.git
git push -u origin main
```

업로드 후 `docs/conf.py`의 `html_context`에서 `github_user`를 실제 계정으로 변경하십시오("Edit on GitHub" 링크용).

## Read the Docs 연동

1. <https://app.readthedocs.org>(비공개 저장소는 Read the Docs for Business)에 GitHub 계정으로 로그인합니다.
2. **Add project** → 저장소 `f5-apid-guide` 선택 → 프로젝트 생성.
3. 저장소 루트의 `.readthedocs.yaml`이 자동으로 사용됩니다(Ubuntu 24.04, Python 3.12, `docs/conf.py`).
4. 이후 `main` 브랜치에 push할 때마다 자동으로 빌드됩니다.

## 폰트 (Pretendard)

- `docs/_static/fonts/PretendardVariable.woff2`를 저장소에 포함해 에어갭/오프라인 환경에서도 동일하게 표시됩니다. 로컬 파일이 없으면 jsDelivr CDN으로 대체됩니다.
- Pretendard는 SIL Open Font License 1.1로 배포됩니다(`docs/_static/fonts/Pretendard-LICENSE.txt`).

## FAQ 항목 제외하기

FAQ는 질문 1개당 파일 1개(`docs/faq/qNN.md`)로 분리되어 있습니다. 예를 들어 가격 관련 Q23, Q24를 제외하려면 다음과 같이 합니다.

1. `docs/faq/index.md`의 toctree에서 `q23`, `q24` 줄을 삭제합니다.
2. `docs/conf.py`의 `exclude_patterns`에 추가합니다.

   ```python
   exclude_patterns = ["_build", "Thumbs.db", ".DS_Store", "faq/q23.md", "faq/q24.md"]
   ```

3. 다른 페이지에서 해당 질문을 링크하고 있다면(`{doc}` 참조) 링크도 정리합니다. 링크 위치는 다음 명령으로 확인할 수 있습니다.

   ```bash
   grep -rn "q23\|q24" docs --include=*.md
   ```

4. 공개 저장소로 전환할 경우, 제외한 파일은 저장소에서도 삭제하고 Git 이력에서도 제거해야 합니다(파일 삭제만으로는 이전 커밋에 남아 있음).

FAQ 섹션 전체를 제외하려면 `docs/index.md`에서 `faq/index` toctree를 삭제하고, `exclude_patterns`에 `"faq/**"`를 추가합니다. Lab 문서의 `{doc}` 링크(`../faq/q..`)도 함께 정리해야 합니다.

## 문서 작성 규칙

| 항목 | 규칙 |
|---|---|
| 형식 | MyST Markdown (`.md`) |
| 그림 | ```` ```{figure} ```` + `:alt:` + 캡션, 이미지는 `docs/_static/images/<섹션>/` |
| 강조 상자 | `note`, `tip`, `important`, `warning`, `seealso` 디렉티브 |
| 내부 링크 | `` {doc}`../faq/q13` `` 형식 |
| 제품명 | BIG-IP, F5 WAF for BIG-IP, LTM 등 영문 표기 유지 |

## 출처

- LAD Lab Guide (F5 UDF Lab)
- Sales FAQs – F5 API Security Local Edition (INTERNAL ONLY) 한국어 번역본
