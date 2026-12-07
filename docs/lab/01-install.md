# 1. LAD 서버 설치 및 콘솔 접속

## 1.1 아키텍처 개요

LAD 서버는 BIG-IP로부터 액세스/요청 로그를 수집하는 Syslog 수신기 역할을 합니다. 이 Lab의 LAD 서버는 두 개의 인터페이스를 가진 Ubuntu 서버입니다.

- **NIC1**: BIG-IP 관리(MGMT) 네트워크에 연결
- **NIC2**: BIG-IP Self-IP 백엔드 네트워크에 연결 (Data Int)

```{figure} ../_static/images/lab/01-architecture.png
:alt: BIG-IP와 LAD 서버의 네트워크 구성도
:width: 90%

간소화된 아키텍처 – 클라이언트 트래픽은 BIG-IP를 거쳐 애플리케이션으로 전달되고, BIG-IP는 내부 데이터망을 통해 LAD로 메타데이터를 전송
```

## 1.2 LAD 설치 스크립트 실행

1. SSH 또는 WebSSH로 **LAD Server** 머신에 접속합니다.
2. 설치 폴더로 이동합니다.

   ```bash
   cd /home/ubuntu/LAD_RELEASE-v1.1.1
   ```

   ```{tip}
   버전이 업데이트되면 폴더명이 바뀔 수 있습니다. `ls /home/ubuntu`로 확인한 뒤 **가장 최신 버전 폴더**를 선택하십시오.
   ```

3. 설치 스크립트를 실행합니다.

   ```bash
   ./install_local.sh
   ```

4. 모든 설정은 기본값을 사용합니다. 프롬프트마다 **Enter** 키만 누르면 됩니다.
5. 설치가 완전히 끝날 때까지 기다립니다. 완료되면 다음과 같이 환경 정보가 출력됩니다.

   ```text
   💡 Your environment is now accessible via the following links:
   =========  ======================  ====  ========  =======================
   Name       URL                     User  Password  Description
   =========  ======================  ====  ========  =======================
   Dashboard  https://localhost:8000  N/A   N/A       API Discovery Dashboard
   =========  ======================  ====  ========  =======================
   🌐 Usable IP addresses on this host: 10.1.1.9, 10.1.20.9, 172.17.0.1, 172.18.0.1
   ```

## 1.3 LAD 콘솔 접속

1. UDF의 **LAD Server** 머신에서 **LAD UI** 액세스 메서드를 선택합니다.
2. `admin` / `admin`으로 로그인합니다.
3. 비밀번호 변경 화면이 나타나면 `F5twister$2026`으로 변경한 뒤 다시 로그인합니다.

```{figure} ../_static/images/lab/02-console-first-login.png
:alt: 최초 로그인 후 비어 있는 LAD 대시보드
:width: 100%

최초 로그인 직후의 대시보드 – 아직 BIG-IP 연동 전이므로 모든 값이 0
```

다음 단계에서는 BIG-IP가 트래픽 데이터를 LAD 서버로 전송하도록 구성합니다.
