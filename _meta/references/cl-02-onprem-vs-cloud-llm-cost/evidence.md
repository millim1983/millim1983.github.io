# evidence: cl-02-onprem-vs-cloud-llm-cost

열람일: 2026-12-06 (본문 표기 「확인일 2026-12」). WebFetch 요약은 정적 HTML을 curl 로 받아 숫자 문자열을 grep 으로 재대조한 경우 「curl 대조」로 표시.

## 출처 목록

| # | 출처 | 확인 방법 | 쓴 값 |
|---|---|---|---|
| P1 | OpenAI API pricing https://developers.openai.com/api/docs/pricing | WebFetch + curl 대조 | gpt-6.2-sol 표준 입력 2.00 / 출력 10.00 / 캐시 0.10, Batch 1.00 / 5.00 (curl 대조). gpt-6.1-terra 는 P1b 로 대조. 가격표 정적 HTML 의 Flex 표 0.50 / 2.50 / 0.025 (curl 대조) |
| P1b | OpenAI GPT-6.1 Terra 모델 페이지 https://developers.openai.com/api/docs/models/gpt-6.1-terra | WebFetch + curl 대조 (2차 검토 반영) | 「Input $1.00 Cached input $0.05 Cache writes $1.25 Output $5.00」, 「Batch and Flex prices are 50% lower than Standard」 → 배치 0.50 / 2.50 계산값 |
| P2 | Claude API Docs Pricing https://platform.claude.com/docs/en/about-claude/pricing | WebFetch (문서 원문 markdown 전체 반환) | Haiku 4.5 1 / 5 / 캐시 0.10, 배치 0.50 / 2.50. Sonnet 5.5 2 / 10 / 캐시 0.10, 배치 1 / 5. 캐시 읽기 대부분 0.1x, 5분 쓰기 1.25x. 배치 50% 할인. Claude 4.7 이후 새 토크나이저 약 30% 더 많은 토큰 |
| P3 | Google Gemini API pricing https://aistudio.google.com/docs/pricing (ai.google.dev 에서 리다이렉트) | WebFetch + curl 대조 | Gemini 3.6 Flash 0.75 / 3.75 / 캐시 0.075, 배치 0.375 / 1.875, 2027-01-01 부터 1.50 / 7.50 (curl 대조). Gemini 4 Hydrogen 1.50 / 7.50 / 캐시 0.075, 배치 0.75 / 3.75 (전부 curl 대조, 2차 검토 반영). 캐시 보관 시간당 요금 (curl 대조). Batch 「50% cost reduction」 |
| P4 | AWS EC2 Capacity Blocks pricing https://aws.amazon.com/ec2/capacityblocks/pricing/ | WebFetch + curl 대조 | p5.48xlarge 8 x H100 47.757 / GPU 5.970, 버지니아 북부 등 |
| P5 | AWS EC2 On-Demand pricing https://aws.amazon.com/ec2/pricing/on-demand/ | WebFetch | p5 단가 표시 없음 (본문 「확인하지 못했다」 근거, 참고 자료에 추가) |
| P6 | Lambda pricing https://lambda.com/pricing | WebFetch + curl 대조 | NVIDIA HGX H100 8x 인스턴스 4.59 / GPU-시간 |
| P7 | CoreWeave pricing https://www.coreweave.com/pricing | WebFetch + curl 대조 | NVIDIA HGX H100 8 GPU On-Demand 64.56 / 시간 → 8.07 계산 |
| P8 | TensorRT-LLM Performance Overview https://nvidia.github.io/TensorRT-LLM/performance/perf-overview.html | curl 원문 텍스트 추출 | 최대 부하(무한 요청률) Total Output Throughput, 「reference point ... should not be considered as the peak performance」, H100 SXM 80GB (DGX H100). Llama 3.3 70B FP8 TP2 1000/1000 4,181.06, 5000/500 865.55. (Llama 3.1 8B 값 14,991.62 는 2차 검토 후 분량 때문에 본문에서 뺌) Last updated September 15, 2025 |
| P9 | NVIDIA H100 product page https://www.nvidia.com/en-us/data-center/h100/ | WebFetch | H100 SXM TDP 최대 700W (본문 직접 미사용, 참고) |
| P10 | NVIDIA DGX H100 User Guide https://docs.nvidia.com/dgx/dgxh100-user-guide/introduction-to-dgxh100.html | WebFetch | 10.2 kW max, 8 x H100, 8U |
| P11 | NVIDIA AI Enterprise Licensing Guide Pricing https://docs.nvidia.com/ai-enterprise/planning-resource/licensing-guide/latest/pricing.html | WebFetch | 1년 4,500/GPU, 5년 각주 「Included with NVIDIA H100, H200 NVL and A800 PCIe GPUs」 |
| P12 | US EIA Electric Power Monthly Table 5.6.A | WebFetch | 2026-09 미국 평균 산업용 9.52, 상업용 14.27 cents/kWh |
| P13 | Uptime Institute UII Update 518 (2026-08) | WebFetch (PDF) | 2026 조사 업계 연평균 PUE 1.52, 용량 가중 1.36 |
| P14 | US BLS OOH Network and Computer Systems Administrators | WebFetch | 2025-05 연 중위임금 99,130 |
| P15 | vLLM LICENSE (GitHub raw) | curl | Apache License 2.0 |

## 표 셀별 출처

- 2절 API 표: P1 · P1b (OpenAI 두 행), P2 (Claude 두 행), P3 (Gemini 두 행). gpt-6.1-terra 배치 칸은 P1b 문구로 계산한 값(표에 「계산값」 표시).
- 3절 임대 표: Lambda P6, AWS P4, CoreWeave P7 (8.07 = 64.56/8 계산).
- 4절 고정비 표: 감가상각·상면·인력 투입률·부하율 0.7 은 가정. 10.2 P10, 1.52 P13, 0.0952 P12, 99,130 P14, 4,500 P11. 월 비용 열은 example.py 출력 1.
- 5절 처리량 표: P8.
- 8절 분위수 표: example.py 출력 2 (가정한 수요 형태).
- 9절 민감도 표: example.py 출력 7. 0.1427 P12 상업용, 1.36 P13. 「저가 공통 단가」는 example.py LOW=(1.00, 5.00, 0.10): 입력 · 출력은 gpt-6.1-terra 와 Haiku 4.5 공통, 캐시 단가는 Haiku 4.5 값 0.10 (terra 는 0.05 이므로 캐시 행은 표에 「캐시 단가 0.10」 표시).
- 7절 조건별 표 · 9절 시나리오: example.py 출력 7b, 8.

## example.py 실행 (난수 없음)

- 환경: Python 3.14.0, 표준 라이브러리만 사용
- 출력 원문: example_output.txt (2차 검토 반영 후 재실행, 단위를 B 에서 억으로 변경, 7b · 8 시나리오 추가)
- 주요 값(1차, B=10억 단위): 월 고정비 15,653 (감가 8,333 / 전력 754 / 상면 1,500 / 인력 2,065 / SW 3,000). 수요 형태 p50/mean 0.36, p95/mean 2.63, p99/mean 3.35, max/mean 3.35. p95 초과 시간 9시간(월말 마감일 낮, 보조 스크립트 tmp/chk_prof.py 로 확인). 서버 1대 A 8,362 tok/s, 24h 21.98B, p95 8.34B, p99 6.55B. B 1,731 tok/s, 4.55B, 1.73B, 1.36B. 하한 단가 A 2.39, B 11.54. 손익분기 A 저가 2.61B (Gemini 3.6 Flash 3.48B), 중가 1.30B (Hydrogen 1.74B). B 저가 1.04B, Gemini 3.6 Flash 1.39B 수용 초과, 중가 0.52B. 임대 월 26,806 / 34,865 / 47,129, 회수 12.2 / 9.2 / 6.7개월. 지연 계수 0.3/0.5/0.7 p99 수용 3.93B / 6.55B / 9.18B. Gemini 3.6 Flash 2027 단가 손익분기 1.74B.
- 본문 계산: 53% = 8,333/15,653, 5% = 754/15,653, 5분의 1 = 865.55/4,181.06 = 0.207, 40% = 2.61/6.55, 30% = 1/3.35, 3.6배 = 14,991.62/4,181.06, 4.8배 = 11.54/2.39, 2.5배 = 15/6.

## 가정값 (본문에 가정으로 명시)

서버 구매가 30만 달러 (범위 25만~40만), 감가상각 3년 (4, 5년), 평균 부하율 0.7, 상면·회선 월 1,500, 운영 인력 0.25 FTE (1.0), 지연 계수 0.5 (0.3~0.7), 수요 형태(시간대 가중치, 요일 배율, 월말 1.4배), 워크로드 A/B 의 입출력 길이는 벤치마크 행을 그대로 사용.

## 뺀 주장 (확인 못 함)

- GPU 서버·카드 구매가: 검색 결과 요약에 H100 NVL 94GB 유통가(CDW, Newegg 약 3만 달러대), RTX PRO 6000 Server Edition 유통가가 나왔으나 CDW·Newegg·Connection·SHI 페이지가 403, Cloud Ninjas 429 로 직접 열지 못해 본문에서 뺌. 구매가는 범위 가정으로만 씀.
- GCP A3 (H100) 온디맨드 단가: 가격 페이지 본문을 가져오지 못함.
- AWS p5 온디맨드 단가: 온디맨드 페이지에 표시 없음.
- vLLM 자체 처리량 수치: 공식 벤치마크 수치를 찾지 않음. 처리량은 TensorRT-LLM 문서 값만 사용.
- NVIDIA 공식 MLPerf 페이지의 H100 LLM 처리량: 해당 페이지에 H100 행 없음.
- Uptime 2025 조사 PUE 1.54: 2차 보도만 확인되어 미사용.
- 국내 전기요금: 조사하지 않음 (단위를 USD 로 통일).

## 2차 검토 반영 (2026-12-06)

- 7b (워크로드 B, Gemini 3.6 Flash, p99): 기준 2026 단가 서버 하한 11.54 > API 11.25 → 손익분기 없음. 2027-01-01 단가 API 22.50 → 7.0억(1대 수용 13.6억). 소프트웨어 구독 0 하한 9.33 → 11.2억. 지연 계수 0.7 하한 8.24 → 13.9억(수용 19.0억). 감가상각 5년 하한 9.08 → 11.0억. 구매가 40만 하한 13.58 → 없음.
- 8 시나리오 (p99): 불리 = 구매가 40만, 3년, 전기 0.1904, 인력 1.0 FTE, 지연 계수 0.3 → F 25,380, A 저가 없음(수용 39.3억), B 둘 다 없음(8.1억). 기준 F 15,653, A 저가 26.1억/65.5억, B Gemini 없음, B 저가 10.4억/13.6억. 유리 = 구매가 25만, 5년, 소프트웨어 0, 지연 계수 0.7 → F 8,486, A 저가 14.1억/91.8억, B Gemini 7.5억/19.0억, B 저가 5.7억/19.0억.
- 수요 형태 본문 설명을 코드와 일치시킴: 목요일 0.95 포함, 1.4배는 월 마지막 날(30일째) 24시간 전체. 최댓값과 같은 시간 9/720, p95 초과 시간 9.
- 가동률 약 15% = 0.5 x (1/3.35).
- 6절 서버 하한 단가 조건: N F/u <= N K/k 이므로 대수와 무관하게 u >= F/(K/k).
- 임대 회수 기간 정의: 30만 / (월 임대료 - 전력 754 - 상면 1,500 = 2,254).
- 이 글은 첫 토큰 지연 목표가 처리량을 줄인다는 문장을 「이 글은 ~로 본다」로 표시 (출처 미조사).
