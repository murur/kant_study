# KANT Study

KANT 부트캠프 수업 실습과 과정별 과제를 정리한 통합 저장소입니다.

## 저장소 구성

```text
kant_study/
├── 01_python/           # Python 기초, 함수, 객체지향 실습
├── 02_database/         # Docker, PostgreSQL, Python DB 연동 실습
├── 03_ML/               # Pandas, 데이터 분석, 머신러닝 실습
├── 04_frontend/         # HTML, CSS, JavaScript, React, TypeScript, Next.js
│   └── kant-blog/       # Next.js·PostgreSQL CRUD
├── 05_backend/          # 백엔드 수업 코드 추가 예정
└── assignments/         # KANT 과제
    ├── movie-pick/      # React·TypeScript 영화 소개 과제
    └── project_perfume/ # Next.js 향수 쇼핑몰 과제
```

## 학습 분야

| 분류 | 내용 |
| --- | --- |
| [01_python](01_python/) | Python 기초 노트북, 가위바위보, 장바구니, 객체지향 실습 |
| [02_database](02_database/) | Docker·PostgreSQL, 회원 및 수강 관리 SQL, Python 연동 |
| [03_ML](03_ML/) | NumPy·Pandas, 데이터 탐색, 선형회귀 및 머신러닝 |
| [04_frontend](04_frontend/) | HTML·CSS·JavaScript, React 카페 주문 실습, Python 실습 서버, [kant-blog](04_frontend/kant-blog/) (Next.js·PostgreSQL) |
| [05_backend](05_backend/) | 백엔드 학습 코드 추가 예정 |

## 과제

- [movie-pick](assignments/movie-pick/) — React, TypeScript, Vite를 사용한 영화 소개 프로젝트.
- [project_perfume](assignments/project_perfume/) — Next.js·TypeScript 기반 향수 쇼핑몰 과제.

각 프론트엔드 프로젝트와 과제 폴더 안의 README와 package.json을 기준으로 실행합니다. Node 프로젝트는 해당 과제 디렉터리에서 의존성을 설치하고 개발 서버를 실행하세요. DB 환경 변수나 인증 정보가 필요한 프로젝트에서는 각자의 로컬 설정을 사용합니다.

## 학습 기록

- [KANT TIL](https://github.com/murur/kant_TIL) — 날짜·주제별 개념, 실습 코드, 검증과 복습 기록.

TIL 및 별도 프로젝트 저장소는 이번 통합 대상에 포함하지 않았습니다.

## 이전 저장소와 이력

| 이전 저장소 | 통합 위치 |
| --- | --- |
| [kant_python](https://github.com/murur/kant_study/commit/936e9d02dbd362c46daa755988ae2ef7ec4e221a) | 01_python, 02_database, 03_ML, 초기 04_frontend |
| [CH2_myNameCard](https://github.com/murur/kant_study/commit/e25efb1d89ac0aa2639c9f6d8534887b95b9a4bf) | 04_frontend |
| [kant-blog](https://github.com/murur/kant_study/commit/7e11151bc6d414918a63fac80532958767613121) | 04_frontend/kant-blog |
| [movie-pick](https://github.com/murur/kant_study/commit/5369d1b94b022618b443c6523663bdf3afc3418b) | assignments/movie-pick |
| [project_perfume](https://github.com/murur/kant_study/commit/1810d034e52b5e341976b8ffb404c3777961ad29) | assignments/project_perfume |

다섯 저장소의 main 커밋 이력을 병합하여 보존했습니다. 기존 공개 자료의 중복 파일은 한 번만 정리했으며, 위 링크는 현재 통합 저장소 안에 보존된 원본 main 커밋을 가리킵니다. 통합 이후의 새 수업 코드와 과제는 알맞은 폴더에 추가합니다.

## 관리 규칙

- 실습은 수업 분야별 폴더에, 과제는 assignments 아래에 추가합니다.
- 독립된 팀 프로젝트는 별도 저장소에서 관리합니다.
- 비밀번호, API 키, .env.local 등 환경 설정 및 개인 정보는 커밋하지 않습니다.
- node_modules, 가상환경, 빌드 파일, macOS 메타데이터는 제외합니다.
