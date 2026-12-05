# evidence - np-01-korean-datacenter-ai-accelerators

열람일: 2026-12-06 (전 출처 공통). 본문 표기는 「확인일 2026-12」. 계산값은 같은 폴더 example.py (난수 없음, 결정적 산술) 출력.

## 출처 목록

| # | 구분 | 제목 | URL | 확인한 내용 |
|---|---|---|---|---|
| F1 | 제조사 개발자 문서 | FuriosaAI RNGD 사양표 (docs 2026.4.1) | https://developer.furiosa.ai/latest/en/overview/rngd.html | Tensor Contraction Processor, TSMC 5nm, 1.0GHz, BF16 256 TFLOPS, FP8 512 TFLOPS, INT8 512 TOPS, INT4 1024 TOPS, HBM3 48GB, 1.5TB/s, SRAM 256MB, PCIe Gen5 x16, Passive, TDP 180W, 12VHPWR, PCIe dual-slot full-height 3/4 length, 희소성 표기 없음 |
| F2 | 제조사 개발자 문서 | Furiosa-LLM 소개 | https://developer.furiosa.ai/latest/en/furiosa_llm/intro.html | vLLM-compatible API (LLM, LLMEngine, AsyncLLMEngine), OpenAI-compatible API server (Chat Completions, Responses), continuous batching, PagedAttention, data/tensor/pipeline parallelism |
| F3 | 제조사 공식 | RNGD 제품 페이지 | https://furiosa.ai/rngd | Qwen3-32B FP8, 1K ISL/1K OSL, 37 tok/s/user 지점 779 tok/s/kW, 21.3 users/kW, RTX PRO 6000(vLLM 0.28.0) 대비 x1.66, 8장 기준 전력 RNGD 3.0kW·RTX PRO 6000 6.5kW(페이지의 Furiosa NXT RNGD Server는 3 kW inference appliance로 소개), 31K 입력 차트 별도, 236B EXAONE을 RNGD 4장에서 실행(정밀도 표기 없음), Samsung SDS 국내 첫 상용 NPUaaS |
| F4 | 제조사 블로그 | LG AI Research taps FuriosaAI ... 2.25x | https://furiosa.ai/blog/lg-ai-research-taps-furiosaai-to-achieve-2-25x-better-llm-inference-in-production-vs-gpus | 2025-07-22, EXAONE 3.5 7.8B·32B, 4K·32K 문맥, GPU 기반 구성 대비 performance per watt 2.25x(GPU 모델명 없음), LG 데이터센터(Koreit Tower)에 RNGD 설치, EXAONE 모델용 enterprise solution 출시 |
| F5 | 제조사 블로그 | Furiosa RNGD powers AI-generated overviews ... Daum | https://furiosa.ai/blog/furiosa-rngd-powers-ai-generated-overviews-for-millions-of-users-on-daum | 머리말 2026-07-31(JSON-LD 2026-08-04), Daum Overview, Upstage Solar, 하루 약 5억 토큰 |
| R1 | 제조사 공식 | Rebellions ATOM (RBLN-CA22) | https://kr.rebellions.ai/rebellions-product/atom-2/ | FP16 32 TFLOPS, INT8/INT4 128/256 TOPS, GDDR6 16GB 256GB/s, TDP(최대 소비전력) 85W, FHFL 단일 슬롯, 패시브, PCIe Gen5 x16, MLPerf 검증 문구, FP8 표기 없음 |
| R2 | 제조사 공식 | Rebellions ATOM-Max (RBLN-CA25) | https://kr.rebellions.ai/rebellions-product/atom-max/ | FP16 128 TFLOPS, INT8/INT4 512/1024 TOPS, GDDR6 64GB 1024GB/s, 최대 소비전력 350W, FHFL 듀얼 슬롯, 패시브, PCIe Gen5 x16, FP8 표기 없음 |
| R3 | 제조사 공식 | ATOM-Max Server | https://kr.rebellions.ai/rebellions-product/atom-max-server/ | 카드 최대 8장, 4U, vLLM·Triton Inference Server·TorchServe·Ray Serve, 서버 1대로 초당 수천 개 토큰(조건 없음, 본문에서 삭제) |
| R4 | 제조사 공식 | Rebel100 | https://kr.rebellions.ai/rebellions-product/rebel100/ | UCIe-Advanced 4 동종 칩렛, FP16 1,024 TFLOPS, FP8 2,048 TFLOPS(dense), HBM3E 144GB 4.8TB/s, 2x PCIe Gen5 x16, 최대 600W, PyTorch 2.x·vLLM·Triton, H200 대비 TPS/Watt 3.2배(조건 없음), 폼팩터·INT8 표기 없음, REBEL-Quad와의 관계 표기 없음 |
| R5 | 제조사 문서 | RBLN SDK 문서 (v0.12.0) | https://docs.rbln.ai/latest/ko/index.html | RBLN vLLM, Triton 추론 서버, RBLN PyTorch 절, ATOM·Rebel100 라벨 |
| R6 | 제조사 저장소 | vllm-rbln README | https://raw.githubusercontent.com/RBLN-SW/vllm-rbln/main/README.md | vLLM 플러그인, ATOM·REBEL 지원 |
| R7 | 제조사 보도자료 | 공공 CCTV 관제 서버형 NPU 공급 | https://kr.rebellions.ai/newsroom/atommax-public-cctv/ | 2026-08-03, 과기정통부·NIA 국산 NPU 기반 공공 AI CCTV 전환 사업, ATOM-Max, 광역 지자체 관제센터 2곳(본문은 지역명 생략), 8월부터 납품 |
| R8 | 제조사 보도자료 | 우수연구개발 혁신제품 지정 | https://kr.rebellions.ai/newsroom/public_procurement_innovation_product/ | 2026-08-18, ATOM-Max 카드·서버, 유효기간 3년(최대 6년), 수의계약 |
| R9 | 제조사 보도자료 | SKT 주요 AI 서비스 4개 NPU 확대 적용 | https://kr.rebellions.ai/newsroom/rebellions_running_14000traffic_skt_commercialization/ | 2026-09-21, 통화요약·음성합성·AICC·스캠뱅가드, ATOM-Max는 2025-12 통화요약 첫 상용화 건에만 명시, 4종 합계 하루 약 1,400만 건, 보도자료가 토큰으로 환산하면 40억 개 이상이라고 적음, 「건」 정의 없음 |
| S1 | 제3자 기사 | ServeTheHome, REBEL-Quad at Hot Chips 2025 | https://www.servethehome.com/rebellions-rebel-quad-ucie-and-144tb-hbm3e-accelerator-at-hot-chips-2025/ | 연산 ASIC 4개, HBM3E 144GB, UCIe-A, Samsung SF4X·CoWoS-S, dual PCIe Gen5 x16 카드 |
| N1 | 제조사 공식 | NVIDIA L4 | https://www.nvidia.com/en-us/data-center/l4/ | FP8 485 TFLOPS*, INT8 485 TOPS*, FP16/BF16 242 TFLOPS*, "* Shown with sparsity. Specifications are one-half lower without sparsity.", 24GB, 300GB/s, 72W, 1-slot low-profile, PCIe Gen4 x16, NVENC 2/NVDEC 4/JPEG 4, 메모리 종류 표기 없음 |
| N2 | 제조사 공식 | NVIDIA L40S | https://www.nvidia.com/en-us/data-center/l40s/ | FP8 733/1,466*, INT8 733/1,466*, INT4 733/1,466*, BF16/FP16 362.05/733*, 48GB GDDR6 ECC, 864GB/s, 350W, dual slot 4.4"x10.5", PCIe Gen4 x16 |
| V1 | 오픈소스 문서 | vLLM Installation | https://docs.vllm.ai/en/latest/getting_started/installation/ | NVIDIA CUDA 공식 GPU 백엔드, 제3자 하드웨어 플러그인 구조 |
| C1 | 클라우드 공식 | AWS EC2 G6 | https://aws.amazon.com/ec2/instance-types/g6/ | L4, 최대 8장 |
| C2 | 클라우드 공식 | AWS EC2 G6e | https://aws.amazon.com/ec2/instance-types/g6e/ | L40S, 최대 8장 |
| C3 | 클라우드 공식 | Google Cloud GPU machine types | https://docs.cloud.google.com/compute/docs/gpus | G2 = L4, 최대 8장 |
| M1 | MLCommons 결과 | inference_results_v3.0 closed/rebellions | https://github.com/mlcommons/inference_results_v3.0/tree/main/closed/rebellions | systems/ATOM.json: edge, status rdi, Dell-R750-1xATOM, Xeon Gold 6354, PCIe 4.0 x16, GDDR6 16GB, RBLN SDK v0.2.0. ResNet50 Offline 7245.87 samples/s; ResNet50 SingleStream p90 238829ns, early stopping p90 238835ns, p50 236061, p99 255064, max 4815891, 질의 2,526,649; BERT-99 SingleStream p90 4297295ns; BERT-99 Offline 폴더 로그는 SingleStream 내용(본문 표에서 제외) |
| M2 | MLCommons 결과 | inference_results_v3.0 closed/NVIDIA L4x1_TRT | https://github.com/mlcommons/inference_results_v3.0/tree/main/closed/NVIDIA | status preview, datacenter,edge, EPYC 7313P, framework TensorRT 8.6.0, CUDA 12.0(사양표 L4 TensorRT 출처). ResNet50 Offline 13157.8; SingleStream p90 361584ns, p50 355254, p99 367294, max 1863320, 질의 1,641,020; BERT-99 SingleStream p90 2528070ns; BERT-99 Offline 1032.08(본문 미사용) |
| M3 | MLCommons 결과 | inference_results_v4.0 closed/NVIDIA L40Sx8_TRT | https://github.com/mlcommons/inference_results_v4.0/tree/main/closed/NVIDIA | status available, datacenter, 8x L40S, framework TensorRT 9.3.0(사양표 L40S TensorRT 출처), gptj-99 Offline 94.5702 samples/s, Server 95.80 |
| M4 | MLCommons 결과 | inference_results_v2.0 closed/FuriosaAI | https://github.com/mlcommons/inference_results_v2.0/tree/master/closed/FuriosaAI | warboy.json: edge, rdi, Warboy (RNGD 아님) |
| M5 | MLCommons 결과 저장소 폴더 목록 | inference_results v2.0~v6.1 | GitHub API contents/closed, contents/open | v2.0~v6.0 closed·open, v6.1 closed 폴더명에서 rebell/furiosa 검색: v2.0 closed FuriosaAI, v3.0 closed rebellions 외 없음 |
| M6 | MLCommons 규칙 | submission_rules.adoc Results categories | https://github.com/mlcommons/policies/blob/master/submission_rules.adoc | Available / Preview(다음 제출 또는 140일 뒤 제출 중 긴 쪽까지 구매·대여 가능) / RDI(위 조건 불충족) |
| M7 | MLCommons 코드 | LoadGen early_stopping.cc, results.cc | https://github.com/mlcommons/inference/tree/master/loadgen | 이항분포 CDF = BetaRegularized, confidence = 0.99, tolerance = 0.0 |

## 본문 주장·표 셀 대응

| 본문 위치 | 값 | 출처 |
|---|---|---|
| 1절 RNGD 공정·클럭·SRAM | TSMC 5nm, 1.0GHz, 256MB | F1 |
| 1절 ATOM-Max 서버 8장 | 최대 8장 | R3 |
| 1절 Rebel100 / REBEL-Quad 구성 | 4 칩렛, HBM3E 144GB, 2x PCIe Gen5 x16 | R4, S1 (관계는 이 글의 해석으로 표시) |
| 1절 클라우드 인스턴스 | G6·G2 = L4, G6e = L40S, 최대 8장 | C1, C2, C3 |
| 2절 사양표 RNGD 열 | 전부 | F1, 서빙 F2 |
| 2절 사양표 ATOM 열 | 전부 | R1, 서빙 R5·R6 |
| 2절 사양표 ATOM-Max 열 | 전부 | R2, 서빙 R3 |
| 2절 사양표 Rebel100 열 | 전부, 폼팩터 공개 자료 없음 | R4 |
| 2절 사양표 L4 열 | 121·242.5 = 페이지 값/2 (각주), 메모리 종류 공개 자료 없음 | N1, 서빙 V1 |
| 2절 사양표 L40S 열 | 전부 | N2, 서빙 V1 |
| 2절 TOPS/W·연산/바이트 표 | 2.84, 1.51, 1.46, 3.41, 3.37, 2.09 / 341, 500, 500, 427, 808, 848 (BF16/W 열은 분량 조정으로 삭제) | example.py (입력 F1, R1, R2, R4, N1, N2) |
| 3-1절 MLPerf 제출 여부 | Furiosa v2.0 Warboy만, Rebellions v3.0 ATOM만 | M4, M5, M1 |
| 3-1절 비교표 | 7,245.87 / 13,157.8 / 0.239 / 0.362 / 4.30 / 2.53 ms, 비 1.82·1.51·1.70 | M1, M2, example.py |
| 3-1절 범주 정의 | Preview, RDI | M6 |
| 3-1절 L40S | v4.0 available, gptj-99 Offline 94.57 | M3 |
| 3-2절 Furiosa 수치 | 779, 21.3, 1.66, 3.0kW, 6.5kW, vLLM 0.28.0 | F3 |
| 3-2절 LG 2.25배 | EXAONE 3.5, 4K·32K | F4 |
| 3-2절 Rebel100 3.2배 | 조건 없음 | R4 |
| 4절 디코딩 상한표 | 187.5, 32.0, 128.0, 600.0, 37.5, 108.0, 적재 가부 | example.py (가정: 80억 매개변수 x 8비트) |
| 5-1절 1K/31K 차트 | 별도 차트 | F3 |
| 5-2절 21.1 users/kW | 779/37 | example.py, F3 |
| 5-3절 백분위·최대값 | 질의 수, p50, p99, max, 20.4배, 5.2배, early stopping 추정 | M1, M2, example.py |
| 5-3절 early stopping 원리 | 이항분포, 베타 함수, 0.99 | M7 (보수적 추정 장치라는 해석은 이 글의 해석으로 표시) |
| 6절 표 | 각 행 | F4, F3, F5, R7, R8, R9 |
| 7절 1슬롯 제품 | L4 72W, ATOM 85W | N1, R1 |
| 7절 생산 공정 | TSMC 5nm, Samsung SF4X | F1, S1 |
| 7절 L4 디코더 | NVENC 2, NVDEC 4, JPEG 4 | N1 |

## 「공개 자료 없음」 칸

- ATOM FP8, ATOM-Max FP8 (제조사 페이지에 FP8 값 없음)
- Rebel100 INT8, INT4, 폼팩터(제조사 표기 기준. 제3자 기사 S1은 PCIe 카드로 서술)
- L4 INT4, L4 메모리 종류(제품 페이지에 24GB만, GDDR6 여부 미표기)
- 여섯 제품 모두 제조사 공개 가격
- (본문 표에서 뺀 행) 온칩 SRAM: RNGD 외 다섯 제품 공개 자료 없음

## 확인하지 못해 뺀 주장

- mlcommons.org 결과 페이지 직접 열람: DNS 오류(EAI_AGAIN)로 열지 못함. 대신 MLCommons 공식 GitHub 결과 저장소와 규칙 문서로 확인
- v6.1 open 디비전 폴더 확인 안 함
- RNGD TDP의 과거 표기(일부 자료 150W): 1차 자료를 열지 않아 본문에서 언급하지 않음
- REBEL-Quad 공식 백서(10MB 초과로 열람 실패) 내용
- Rebellions ATOM 제품 페이지의 MLPerf 검증 문구가 v3.0 제출을 가리킨다는 해석(초안에서 삭제)
- ATOM-Max 서버의 「초당 수천 개 토큰」(조건 없음, 분량 조정으로 삭제)
- KT클라우드 공공 NPU 상품(ATOM Plus): 언론 기사만 확인, Rebellions 보도자료 원문 미확인으로 제외
- LG 사례의 비교 GPU 모델명, 236B 모델의 가중치 정밀도, Rebel100 3.2배의 측정 조건: 공개 자료 없음
- L4·L40S의 MLPerf Power 결과: 확인한 로그에 전력값 없음, 별도 조사 안 함
- 공공 CCTV 사업의 지역명·CCTV 대수·사업 금액: 신원·금액 규칙에 따라 본문에서 생략(지역명은 보도자료에 있음)

## 사양표 추가 행 (독립 검토 반영)

| 셀 | 값 | 출처 |
|---|---|---|
| 서빙 소프트웨어, Rebellions 3열 | RBLN SDK (vllm-rbln, Triton), ATOM-Max는 「등」 | R5(RBLN vLLM, Triton 절), R6(ATOM·REBEL 지원), R3(서버 페이지 vLLM·Triton Inference Server·TorchServe·Ray Serve 4개) |
| 서빙 소프트웨어, NVIDIA 2열 | TensorRT, vLLM | M2·M3 시스템 JSON framework, V1 |
| 제3자 벤치마크 행 | MLPerf 제출 없음 / v3.0 RDI / v3.0 Preview / v4.0 Available | M1~M5 |
| 공급 상태 행 | RNGD 상용 서비스 발표(F5·F3), ATOM 공개 자료 없음, ATOM-Max 납품 발표(R7·R9), Rebel100 출시일 공개 자료 없음(R4), L4·L40S 클라우드 인스턴스(C1~C3) | 각 출처 |
| 5-1절 RNGD 3.0kW > 카드 8장 TDP 합 1.44kW | 180W x 8 = 1,440W | F1, F3 |
| 5-3절 L4 p99 0.367ms, 1.03배 | 367294ns / 355254ns | M2, example.py |

## 독립 검토 반영 메모 (2026-12-06)

- 희소성: 표기 없는 값을 dense로 부르지 않음. 표 머리 (dense) 삭제, Rebel100 FP8만 제조사 dense 표기
- SKT 행: 통화요약(ATOM-Max 명시)만 표에, 4종 합계는 각주. 토큰 환산은 R9 원문에 있어 유지
- 혁신제품 지정은 표 밖 문장으로 분리, 6절 제목·열 머리에 「제조사 발표」 표시
- 4절 236B 문단은 분량 조정으로 삭제(주장 자체는 F3 근거 있음)
