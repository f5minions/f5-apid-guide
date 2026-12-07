# 3. API 디스커버리 결과 확인

LAD 분석 스크립트는 **5분마다** 실행됩니다. BIG-IP 연동 후 약 5분이 지나면 LAD 콘솔에서 인사이트를 확인할 수 있습니다.

## 3.1 Dashboard

**Dashboard** 메뉴를 클릭해 전체 현황을 확인합니다. 도메인 1개와 여러 개의 엔드포인트가 보입니다.

```{figure} ../_static/images/lab/10-dashboard-insights.png
:alt: 디스커버리 이후 LAD 대시보드
:width: 100%

Dashboard – Total Domains, API Endpoints, BIG-IPs, Shadow/Zombie API, Data Exposure, Risk Posture
```

## 3.2 API Endpoints

**API Endpoints** 메뉴를 클릭하면 발견된 엔드포인트별로 다음 정보를 확인할 수 있습니다.

| 항목 | 설명 |
|---|---|
| Path | 엔드포인트 경로 |
| Method | HTTP 메서드 (GET, POST, DELETE 등) |
| Sensitive Data | 탐지된 민감 데이터 유형 (SSN, Email 등) |
| Authentication | 인증 사용 여부 |
| Category | Discovered / Shadow / Inventory |
| Risk Score | 위험 점수 – 클릭하면 상세 분석(Risk Score Breakdown) 표시 |
| Status | 엔드포인트 상태 (예: Blocked) |

```{figure} ../_static/images/lab/11-api-endpoints.png
:alt: API Endpoints 목록 화면
:width: 100%

API Endpoints – 도메인 `api.sentence.com`에서 발견된 엔드포인트 목록
```

```{seealso}
위험 점수 산정 기준은 {doc}`../faq/q12`를 참고하십시오.
```
