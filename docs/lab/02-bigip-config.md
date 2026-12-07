# 2. BIG-IP 연동 구성

BIG-IP가 API 트래픽 데이터를 수집·포맷팅하여 LAD 서버로 전송하도록 구성합니다. LAD 콘솔에는 TMUI, iControl REST, TMSH 각각에 대한 구성 가이드가 내장되어 있습니다.

## 2.1 콘솔의 Integration Guide 확인

LAD 콘솔에서 **Integration > Integration Guide**를 클릭합니다.

```{figure} ../_static/images/lab/03-integration-guide.png
:alt: LAD 콘솔 Integration Guide 화면
:width: 100%

Integration Guide – 트래픽 흐름 요약과 UI / TMSH / REST 구성 방법 제공
```

구성의 핵심은 다음과 같습니다. **API 애플리케이션 Virtual Server에 연결된 iRule**이 요청과 응답을 수집하고 데이터를 포맷팅한 뒤, LAD가 멤버로 등록된 풀로 전송합니다.

```{figure} ../_static/images/lab/04-traffic-flow.png
:alt: BIG-IP 내부 로깅 트래픽 흐름도
:width: 90%

트래픽 흐름 – ① 클라이언트 → API VS(iRule) ② iRule → 내부 로깅 풀 ③ 내부 로깅 풀 → 내부 로깅 VS(TCP 6514) ④ 내부 로깅 VS → 외부 수집 풀 ⑤ 외부 수집 풀 → LAD 수집기
```

구성할 객체는 다음 네 가지입니다.

| 순서 | 객체 | 이름 | 주요 설정 |
|---|---|---|---|
| 1 | 외부 풀 (External Pool) | `logging-node-tls` | 멤버 `10.1.20.9:6514` (LAD 서버) |
| 2 | 내부 VS (Internal VS) | `syslog-tls-virtual` | `2.2.2.2:6514`, Server SSL `serverssl`, 풀 `logging-node-tls` |
| 3 | 내부 로깅 풀 (Internal Logging Pool) | `logging-pool-tls` | 멤버 `2.2.2.2:6514` (내부 VS) |
| 4 | iRule | `MyApiDiscoveryRule` | LAD 콘솔에서 복사, API 애플리케이션 VS에 연결 |

```{important}
객체 이름은 Lab 가이드에 지정된 이름을 그대로 사용하십시오. iRule 안에서 `logging-pool-tls` 이름을 참조하므로, 이름이 다르면 iRule을 수정해야 합니다.
```

BIG-IP TMUI에 `admin` / `admin`으로 로그인한 뒤 아래 순서대로 진행합니다.

## 2.2 외부 풀 구성 (External Pool)

이 풀은 데이터를 LAD 서버로 전송하는 데 사용됩니다.

1. **Local Traffic > Pools**로 이동해 새 풀을 생성합니다.
2. 다음과 같이 설정합니다.
   - **Name**: `logging-node-tls`
   - **Member IP address**: LAD 서버의 내부 IP `10.1.20.9`
   - **Member port**: `6514`

```{figure} ../_static/images/lab/05-external-pool.png
:alt: BIG-IP Pool List에 생성된 logging-node-tls
:width: 90%

Pool List – `logging-node-tls` (LAD 데이터 플레인) 생성 확인
```

## 2.3 내부 VS 구성 (Internal VS)

1. **Local Traffic > Virtual Servers**에서 새 VS를 생성합니다.
2. 다음과 같이 설정합니다.
   - **Name**: `syslog-tls-virtual`
   - **Destination Address**: 내부용이므로 아무 주소나 가능합니다. 이 Lab에서는 `2.2.2.2`
   - **Service Port**: `6514`
   - **SSL Profile (Server)**: `serverssl`
   - **Default Pool**: `logging-node-tls` (2.2에서 생성)

```{figure} ../_static/images/lab/06-internal-vs.png
:alt: 내부 VS 설정 화면
:width: 70%

내부 VS 설정 – Destination, Service Port, Server SSL 프로파일 지정
```

## 2.4 내부 로깅 풀 구성 (Internal Logging Pool)

이 풀은 앞에서 만든 내부 VS를 대상으로 하며, 이후 생성할 iRule이 호출합니다.

1. **Local Traffic > Pools**에서 새 풀을 생성합니다.
2. 다음과 같이 설정합니다.
   - **Name**: `logging-pool-tls`
   - **Member IP address**: 내부 VS의 IP `2.2.2.2`
   - **Member port**: `6514`

```{figure} ../_static/images/lab/07-internal-logging-pool.png
:alt: 내부 로깅 풀 멤버 2.2.2.2:6514
:width: 80%

내부 로깅 풀의 멤버로 내부 VS(`2.2.2.2:6514`) 등록
```

## 2.5 iRule 생성 및 연결

1. LAD 콘솔에서 **Integration > Integration Guide**로 이동합니다.
2. 아래로 스크롤해 iRule 코드를 찾고 **Copy** 버튼으로 복사합니다.

   ```{figure} ../_static/images/lab/08-irule-copy.png
   :alt: LAD 콘솔의 iRule 복사 영역
   :width: 90%

   Integration Guide의 iRule – Copy 또는 Download로 가져오기
   ```

3. BIG-IP에서 **Local Traffic > iRules > iRule List**로 이동해 새 iRule을 생성합니다.
   - **Name**: `MyApiDiscoveryRule`
   - **Definition**: 복사한 iRule 붙여넣기

   ```{figure} ../_static/images/lab/09-irule-create.png
   :alt: BIG-IP iRule 생성 화면
   :width: 90%

   iRule 안의 `set z1_logging logging-pool-tls` 부분에서 내부 로깅 풀 이름 확인
   ```

   ```{note}
   iRule 안에서 내부 풀 이름이 `logging-pool-tls`인지 확인하십시오. Lab 가이드의 이름을 그대로 사용했다면 수정 없이 붙여넣기만 하면 됩니다.
   ```

4. 생성한 iRule을 API 애플리케이션 Virtual Server인 **`lad-vs-sentence`**에 연결합니다.

```{important}
iRule은 내부 VS(`syslog-tls-virtual`)가 아니라 **API 애플리케이션 VS**에 연결해야 합니다. 원문 Lab 가이드의 소제목("assign to the Internal VS")과 본문 설명이 다르므로, 트래픽 흐름도와 본문을 기준으로 정리했습니다.
```
