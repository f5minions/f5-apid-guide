# 5. 섀도 API 차단

LAD 콘솔에서 섀도 API를 바로 차단할 수 있습니다. LAD가 BIG-IP에 API 호출을 보내 해당 URL을 WAF 정책의 **Disallowed URL** 목록에 추가하는 방식입니다.

```{important}
이 방식은 WAF 정책을 사용하므로 **ASM 또는 Advanced WAF(F5 WAF for BIG-IP)**가 필요합니다. LTM만 있는 환경에서의 차단 방식은 {doc}`../faq/q17`을 참고하십시오.
```

## 5.1 사전 구성 상태

이 Lab의 BIG-IP에는 다음이 미리 구성되어 있습니다.

- **API Security** 유형의 AWAF 정책 (`sentence-waf`)
- Swagger(OAS) 파일 가져오기 완료
- 섀도 API를 차단하지 않고 경고만 하도록 `/api/*`를 허용하는 변경 1건

마지막 설정 덕분에 비즈니스 트래픽이 중단되지 않으면서 LAD가 섀도 API를 탐지하고 경고할 수 있습니다.

## 5.2 BIG-IP 관리 연동 완료

1. LAD 콘솔에서 **Integration > BIG-IPs** 메뉴로 이동합니다.
2. BIG-IP 항목의 **Edit**를 클릭해 계정 `admin` / 비밀번호 `admin`을 입력합니다.
3. **Save**를 클릭합니다. **Management Connectivity** 표시등이 **녹색**으로 바뀌면 완료입니다.

```{figure} ../_static/images/lab/16-bigip-integration.png
:alt: BIG-IPs Devices 목록
:width: 100%

Integration > BIG-IPs – Management Connectivity 상태 확인
```

## 5.3 섀도 API 차단

1. **API Endpoints** 화면에서 API Category 필터를 **Discovered-Shadow**로 설정합니다.
2. 대상 엔드포인트(`/api/colors`) 행의 **⋯ (점 3개)** 메뉴를 클릭하고 **Block**을 선택합니다.

   ```{figure} ../_static/images/lab/17-filter-shadow.png
   :alt: 섀도 API 필터 및 Action 메뉴
   :width: 100%

   Discovered-Shadow 필터 적용 후 Action 메뉴 선택
   ```

3. 변경 계획을 확인하고 **Approve**를 클릭합니다. 영향받는 BIG-IP, 정책, Virtual Server가 함께 표시됩니다.

   ```{figure} ../_static/images/lab/18-block-approve.png
   :alt: Block API Endpoint 확인 대화상자
   :width: 70%

   Block API Endpoint – BIG-IP ASM 정책에 Deny URL 규칙 추가 예정 내용 확인
   ```

4. 엔드포인트 상태가 **Blocked**로 바뀐 것을 확인합니다.

   ```{figure} ../_static/images/lab/19-endpoint-blocked.png
   :alt: Status가 Blocked로 변경된 엔드포인트
   :width: 100%

   Status 열에 Blocked 표시
   ```

## 5.4 BIG-IP에서 결과 확인

1. BIG-IP TMUI(`admin` / `admin`)에 접속합니다.
2. **Security > Application Security > URLs > Disallowed URLs**로 이동합니다.
3. 섀도 엔드포인트 `/api/colors`가 등록되어 BIG-IP AWAF에서 차단되는 것을 확인합니다.

```{figure} ../_static/images/lab/20-disallowed-urls.png
:alt: BIG-IP Disallowed URLs 목록
:width: 90%

`sentence-waf` 정책의 Disallowed URLs 목록에 `/api/colors` (HTTP/HTTPS, GET) 추가
```

```{admonition} Lab 완료
:class: tip

LAD 설치 → BIG-IP 연동 → 디스커버리 → OAS 기반 분류 → 섀도 API 차단까지 전체 흐름을 완료했습니다.
```
