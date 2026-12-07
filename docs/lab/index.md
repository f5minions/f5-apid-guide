# Lab 가이드

이 Lab에서는 F5 UDF 환경에서 LAD 서버를 설치하고, BIG-IP가 API 트래픽 메타데이터를 LAD로 전송하도록 구성한 뒤, 디스커버리 결과 확인부터 섀도 API 차단까지 전체 흐름을 실습합니다.

```{toctree}
:maxdepth: 2
:hidden:

01-install
02-bigip-config
03-discovery
04-oas-import
05-block-shadow
```

## Lab 진행 순서

| 단계 | 내용 | 예상 결과 |
|---|---|---|
| 1 | {doc}`01-install` | LAD 콘솔 접속 및 비밀번호 변경 |
| 2 | {doc}`02-bigip-config` | BIG-IP → LAD 로그 전송 경로 구성 |
| 3 | {doc}`03-discovery` | 대시보드·엔드포인트 인사이트 확인 |
| 4 | {doc}`04-oas-import` | Inventory / Shadow 분류 확인 |
| 5 | {doc}`05-block-shadow` | 섀도 API가 BIG-IP AWAF에서 차단됨 |

## Lab 환경 정보

| 항목 | 값 |
|---|---|
| LAD 서버 | Ubuntu, NIC1 = BIG-IP 관리망 / NIC2 = BIG-IP Self-IP 백엔드망 |
| LAD 서버 내부 IP | `10.1.20.9` (Syslog TLS 수신 포트 `6514`) |
| LAD 콘솔 초기 계정 | `admin` / `admin` → 최초 로그인 시 `F5twister$2026`으로 변경 |
| BIG-IP 계정 | `admin` / `admin` |
| 테스트 애플리케이션 | sentence app (`api.sentence.com`) |

```{note}
F5XC API Discovery Lab을 함께 진행하지 않더라도 F5XC에서 비밀번호 재설정 메일이 발송될 수 있습니다. 이 Lab에서는 F5XC 콘솔을 사용하지 않으므로 해당 메일은 무시하십시오.
```

```{warning}
위 계정 정보는 UDF Lab 전용입니다. 고객 환경이나 운영 환경에서는 사용하지 마십시오.
```
