# 4. OpenAPI 스펙 파일 가져오기

이 Lab의 애플리케이션인 **sentence app**은 여러 단어로 구성된 문장을 보여주는 데모 앱입니다. 자세한 내용은 [f5devcentral/sentence-demo-app](https://github.com/f5devcentral/sentence-demo-app)을 참고하십시오.

Lab 목적상 `/colors` 엔드포인트는 의도적으로 OAS 스펙 파일에서 제외되어 있습니다. 스펙 파일을 업로드하면 이 엔드포인트가 섀도 API로 분류됩니다.

## 4.1 스펙 파일 다운로드

다음 OAS 스펙 파일을 로컬 PC에 다운로드합니다.

- <https://ladpictureslab.blob.core.windows.net/lad-pictures-lab/oas-lad.yaml>

```{note}
원문 가이드에서 다운로드 파일명은 `oas-lad.yaml`, 업로드 화면의 파일명은 `oas-sentence.yaml`로 서로 다르게 표기되어 있습니다. 다운로드한 파일을 그대로 업로드하면 됩니다.
```

## 4.2 스키마 업로드

1. **API Endpoints** 화면에서 **Upload Schema**를 클릭합니다.

   ```{figure} ../_static/images/lab/12-upload-schema-button.png
   :alt: Upload Schema 버튼 위치
   :width: 100%

   API Endpoints 화면 우측 상단의 Upload Schema 버튼
   ```

2. **Choose files**를 클릭해 다운로드한 YAML 파일을 선택합니다.
3. 목록에서 파일을 **체크**한 뒤 **Upload Selected**를 클릭합니다.

   ```{figure} ../_static/images/lab/13-choose-schema-file.png
   :alt: 스키마 파일 선택 및 업로드 화면
   :width: 80%

   파일 선택 → 체크박스 선택 → Upload Selected
   ```

   ```{warning}
   파일을 선택한 뒤 반드시 체크박스를 선택하고 **Upload Selected**를 클릭해야 합니다. 파일 선택만으로는 업로드되지 않습니다.
   ```

4. 업로드 결과 요약을 확인하고 창을 닫은 뒤 API Endpoints 화면으로 돌아갑니다.

   ```{figure} ../_static/images/lab/14-upload-results.png
   :alt: 업로드 결과 요약
   :width: 80%

   Upload Results – 신규 API 10개, 중복 5개
   ```

## 4.3 분류 결과 확인

이제 엔드포인트가 다음과 같이 분류되어 표시됩니다.

| Category | 의미 |
|---|---|
| **Inventory** | OAS 스펙 파일에만 있는 엔드포인트 |
| **Discovered-Inventory** | 실제 트래픽에서 발견되었고 OAS 스펙 파일에도 있는 엔드포인트 |
| **Discovered-Shadow** | 실제 트래픽에서 발견되었지만 OAS 스펙 파일에 **없는** 엔드포인트 (섀도 API) |

```{figure} ../_static/images/lab/15-categorized-endpoints.png
:alt: 카테고리별로 분류된 엔드포인트
:width: 100%

API Category 열 – Inventory, Discovered-Inventory, Discovered-Shadow
```
