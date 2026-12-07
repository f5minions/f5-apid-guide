# 솔루션 개요

## F5 API Security Local Edition (LAD)이란?

F5 API Security Local Edition(이하 **LAD**, Local API Discovery)은 외부 연결이나 클라우드 기반 서비스에 의존하지 않고, 고객 환경 내부에서 API 활동을 발견하고 분석하는 솔루션입니다. 데이터 로컬리티, 개인정보 보호, 규제상의 이유로 API 트래픽 검사를 자체적으로 관리해야 하는 환경에 적합합니다.

보안에 민감하거나 에어갭(망분리) 환경을 위해 설계되었으며, 신뢰된 네트워크 경계 밖으로 데이터를 내보내지 않고도 다음을 수행할 수 있습니다.

- 실제 트래픽 기반의 API 가시성 확보
- OpenAPI 스키마 거버넌스 관리
- 섀도(Shadow) API 차단 등 완화 조치 실행

```{figure}
:alt: LAD API Endpoints 화면과 Risk Score Breakdown
:width: 100%

LAD 콘솔 – API 엔드포인트 목록과 엔드포인트별 위험 점수(Risk Score Breakdown)
```

## 다른 F5 API Discovery 솔루션과의 차이

LAD는 BIG-IP로부터 로그를 수집해 API 디스커버리를 **로컬에서** 수행하는 서버입니다. F5 Distributed Cloud(XC) 기반 API Discovery와 달리 완전히 로컬·에어갭으로 동작하므로, 클라우드 스토리지나 클라우드 연결이 어려운 환경에 적합합니다.

| 구분        | LAD (Local Edition)                       | F5 Distributed Cloud API Security               |
| ----------- | ----------------------------------------- | ----------------------------------------------- |
| 배포 위치   | 고객 인프라 내부 (단일 테넌트, 자체 관리) | F5 Distributed Cloud 플랫폼 (멀티 테넌트, SaaS) |
| 외부 연결   | 불필요 (에어갭 가능)                      | 필요                                            |
| 데이터 소스 | BIG-IP에서 익스포트한 HTTP 메타데이터     | XC 플랫폼 및 연동 데이터 플레인                 |
| 기능 범위   | XC 기능 중 로컬 환경에 최적화된 일부      | 전체 API Security 기능                          |

```{note}
LAD는 BIG-IP와 연동되지만 BIG-IP 모듈은 아닙니다. 기능 차이와 포지셔닝은 {doc}`../faq/q02`, {doc}`../faq/q03`, {doc}`../faq/q07`을 참고하십시오.
```

## 구성 요소별 역할

| 구성 요소                        | 역할                                                                               | 필수 여부               |
| -------------------------------- | ---------------------------------------------------------------------------------- | ----------------------- |
| LAD 서버                         | Syslog(TLS) 수신기. BIG-IP의 요청/응답 로그를 받아 디스커버리·분석·대시보드 제공 | 필수                    |
| BIG-IP LTM                       | iRule로 요청/응답 메타데이터를 수집해 LAD로 전송. 개별 엔드포인트 차단(iRule)      | 필수                    |
| F5 WAF for BIG-IP (Advanced WAF) | 심층 디스커버리, Disallowed URL 기반 차단, OpenAPI 검증                            | 선택 (고급 기능에 필요) |
