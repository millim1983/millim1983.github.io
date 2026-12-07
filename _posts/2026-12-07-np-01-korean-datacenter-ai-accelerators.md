---
layout: post
title: "데이터센터 AI 추론 가속기 비교 (PCIe, FuriosaAI RNGD, Rebellions ATOM · ATOM-Max · Rebel100, NVIDIA L4 · L40S)"
subtitle: "국산 추론 가속기 네 종과 NVIDIA GPU 두 종의 정밀도별 연산 성능, 메모리 대역폭, 전력, 서빙 소프트웨어, MLPerf 제출 기록, 제조사 발표 도입 사례를 공식 자료로 맞대어 본다"
categories: [ax]
tags: [npu, ai-accelerator, datacenter-inference, furiosaai, rebellions, nvidia-l4, nvidia-l40s, mlperf, llm-serving, benchmark]
toc: true
mermaid: false
status: published
date: 2026-12-07 18:09:08 +09:00
---

## 0. 이 글의 범위

원리편 [NPU 구조와 엣지 AI 추론 칩 비교](/ax/ax-06-npu-edge-inference/)는 NPU와 CPU·GPU의 차이를, 제품편 [엣지 NPU 모듈 비교](/ax/np-02-edge-npu-module-comparison/)는 M.2 가속기를 다뤘다. 이 글은 같은 틀로 서버 PCIe 슬롯용 데이터센터 추론 가속기를 비교한다.

FuriosaAI RNGD, Rebellions ATOM, ATOM-Max, Rebel100을 NVIDIA L4, L40S와 한 표에 놓는다. 수치는 제조사 문서, MLCommons 결과 저장소, 클라우드 사업자 문서, ServeTheHome 기사 1건에서 옮겼고 직접 잰 값은 없다. 계산값은 식을 함께 적었다.

## 1. 비교 대상 여섯 제품

- FuriosaAI RNGD: Tensor Contraction Processor 구조 칩의 PCIe 카드다. 개발자 문서 기준 TSMC 5nm, 1.0GHz, 온칩 SRAM 256MB다.
- Rebellions ATOM (RBLN-CA22)과 ATOM-Max (RBLN-CA25): 같은 ATOM 계열의 하위·상위 카드다. 두 카드의 공정은 제조사 페이지에 없다.
- Rebellions Rebel100: UCIe-Advanced로 연결한 동종 칩렛 4개와 HBM3E를 한 패키지에 넣었다. ServeTheHome의 Hot Chips 2025 기사 속 REBEL-Quad도 같은 구성(HBM3E 144GB, PCIe Gen5 x16 두 개)이고 공정은 Samsung SF4X다. 제조사는 두 이름의 관계를 적지 않으며, 이 글은 같은 설계로 보고 Rebel100으로만 부른다.
- NVIDIA L4, L40S: AWS EC2 G6와 Google Cloud G2가 L4를, AWS EC2 G6e가 L40S를 인스턴스당 최대 8장 쓴다.

## 2. 사양 비교

| 항목 | FuriosaAI RNGD | Rebellions ATOM | Rebellions ATOM-Max | Rebellions Rebel100 | NVIDIA L4 | NVIDIA L40S |
|---|---|---|---|---|---|---|
| BF16/FP16 | 256 TFLOPS (BF16) | 32 TFLOPS (FP16) | 128 TFLOPS (FP16) | 1,024 TFLOPS (FP16) | 121 TFLOPS | 362.05 TFLOPS |
| FP8 | 512 TFLOPS | 공개 자료 없음 | 공개 자료 없음 | 2,048 TFLOPS | 242.5 TFLOPS | 733 TFLOPS |
| INT8 | 512 TOPS | 128 TOPS | 512 TOPS | 공개 자료 없음 | 242.5 TOPS | 733 TOPS |
| INT4 | 1,024 TOPS | 256 TOPS | 1,024 TOPS | 공개 자료 없음 | 공개 자료 없음 | 733 TOPS |
| 메모리 | HBM3 48GB | GDDR6 16GB | GDDR6 64GB | HBM3E 144GB | 24GB (종류 공개 자료 없음) | GDDR6 48GB |
| 메모리 대역폭 | 1.5TB/s | 256GB/s | 1,024GB/s | 4.8TB/s | 300GB/s | 864GB/s |
| 전력 표기 | TDP 180W | TDP 85W | 최대 소비전력 350W | 최대 600W | 최대 TDP 72W | 최대 전력 350W |
| 폼팩터 | 2슬롯, 전고(FH) 3/4 길이 | 전고 전장(FHFL) 1슬롯 | FHFL 2슬롯 | 제조사 페이지 표기 없음 | 1슬롯 로우프로파일 | 2슬롯 |
| 호스트 인터페이스 | PCIe Gen5 x16 | PCIe Gen5 x16 | PCIe Gen5 x16 | PCIe Gen5 x16 2개 | PCIe Gen4 x16 | PCIe Gen4 x16 |
| 서빙 소프트웨어 | Furiosa-LLM (vLLM 호환 API) | RBLN SDK (vllm-rbln, Triton) | RBLN SDK (vllm-rbln, Triton 등) | RBLN SDK (vllm-rbln, Triton) | TensorRT, vLLM | TensorRT, vLLM |
| 제3자 벤치마크 | MLPerf 제출 없음 | MLPerf v3.0 (RDI) | MLPerf 제출 없음 | MLPerf 제출 없음 | MLPerf v3.0 (Preview) | MLPerf v4.0 (Available) |
| 공급 상태 | 상용 서비스 발표 있음 (6절) | 공개 자료 없음 | 납품 발표 있음 (6절) | 출시일 공개 자료 없음 | 클라우드 인스턴스 제공 | 클라우드 인스턴스 제공 |

*확인일 2026-12. 출처는 Furiosa 개발자 문서, Rebellions 제품 페이지 4종과 RBLN SDK 문서, vllm-rbln README, NVIDIA 제품 페이지, vLLM 설치 문서, MLCommons 결과 저장소. ATOM-Max 서버 페이지는 서빙 도구로 vLLM, Triton Inference Server, TorchServe, Ray Serve 4개를 적는다. TensorRT는 MLPerf 시스템 기술 파일의 프레임워크 항목에 나온다. MLPerf 제출 없음은 결과 저장소의 제출사 폴더 이름 검색 기준이다(3-1절). 제조사 가격은 여섯 제품 모두 공개 자료 없음.*

조건이 다른 칸은 두 종류다.

- 희소성: L4 페이지는 텐서 코어 값을 희소성(sparsity) 적용 값으로 적고 희소성 없이는 절반이라고 각주를 단다. 표의 L4 값은 그 각주대로 2로 나눈 것이다. L40S는 희소성 미적용 열의 값이고, Rebel100 페이지는 FP8 값을 dense로 적는다. RNGD·ATOM·ATOM-Max 문서에는 희소성 표기가 없어 표기값을 그대로 옮겼다.
- 전력: 여섯 제품 모두 최대값 계열(TDP, 최대 소비전력)이고 부하별 실제 소비전력이 아니다.

전력 대비 연산 성능은 다음과 같다(계산은 근거 메모의 example.py).

| 제품 | 8비트 연산 성능/W (TOPS 또는 TFLOPS) | 8비트 연산/바이트 (ops/byte) |
|---|---|---|
| RNGD | 2.84 (512/180) | 341 |
| ATOM | 1.51 (128/85) | 500 |
| ATOM-Max | 1.46 (512/350) | 500 |
| Rebel100 | 3.41 (2,048/600) | 427 |
| L4 | 3.37 (242.5/72) | 808 |
| L40S | 2.09 (733/350) | 848 |

*확인일 2026-12. ATOM·ATOM-Max는 INT8, Rebel100은 INT8 공개 값이 없어 FP8 값으로 나눴다. RNGD·L4·L40S는 INT8과 FP8 값이 같다. 마지막 열은 8비트 연산 성능을 메모리 대역폭으로 나눈 값으로, 루프라인(roofline) 모델의 능선점(ridge point)에 해당한다.*

마지막 열은 L4·L40S가 800 이상, 나머지 네 종이 341~500이다. 이 글은 LLM 디코딩처럼 가중치 읽기 시간이 큰 작업에서 이 열이 낮은 쪽이 공칭 연산 성능을 더 많이 쓸 수 있다고 본다. 처리량 순위는 아니다.

## 3. 공개 벤치마크

### 3-1. MLPerf Inference 제출 기록

MLCommons 결과 저장소(inference_results_vX.Y)의 제출사 폴더 이름을 v2.0~v6.0은 closed·open 부문, v6.1은 closed 부문에서 찾았다. 두 회사 이름이 나오는 곳은 두 건이다. FuriosaAI는 v2.0 closed에 이전 세대 칩 Warboy(edge, RDI 범주)를 냈고, Rebellions는 v3.0 closed에 ATOM 1장 시스템(edge, RDI 범주)을 냈다. 같은 v3.0 closed edge 라운드에 NVIDIA가 L4 1장 시스템(Preview 범주)을 냈으므로 두 결과를 같은 규칙으로 나란히 놓을 수 있다.

| 벤치마크·시나리오 | Rebellions ATOM | NVIDIA L4 | 비 |
|---|---|---|---|
| ResNet50 Offline (samples/s) | 7,245.87 | 13,157.8 | L4가 1.82배 |
| ResNet50 SingleStream 90번째 백분위 지연 | 0.239ms | 0.362ms | L4가 1.51배 길다 |
| BERT-99 SingleStream 90번째 백분위 지연 | 4.30ms | 2.53ms | ATOM이 1.70배 길다 |
| 범주·소프트웨어 | RDI, RBLN SDK v0.2.0 | Preview, TensorRT 8.6.0 | |

*확인일 2026-12. 출처는 MLCommons inference_results_v3.0 저장소의 시스템 JSON과 로그 요약. ATOM BERT-99 Offline은 로그 파일에 SingleStream 내용이 들어 있어 제외했다.*

MLPerf 제출 규칙에서 Preview는 다음 라운드와 140일 뒤 라운드 중 늦은 쪽까지 구매·대여가 가능해져야 하는 시스템이고, RDI(research, development, or internal)는 Available과 Preview 어느 조건에도 해당하지 않는 시스템이다. 두 결과 모두 제출 시점에 Available 범주가 아니었다. ATOM은 카드 사양(PCIe Gen5)보다 낮은 PCIe 4.0 호스트에서 측정됐다.

L40S의 v4.0 결과(8장 시스템, gptj-99 Offline 8장 합계 94.57 samples/s)는 같은 라운드 비교 대상이 없어 표에서 뺐다.

### 3-2. 제조사 발표 수치

아래는 모두 제조사 발표다.

- FuriosaAI RNGD 제품 페이지: Qwen3-32B(FP8), 입력 1K·출력 1K 토큰, 사용자당 37 tokens/s 지점에서 779 tokens/s/kW, 21.3 users/kW다. 같은 지점에서 NVIDIA RTX PRO 6000(vLLM 0.28.0) 대비 kW당 처리량 1.66배라고 적는다.
- FuriosaAI 블로그(2025-07-22): LG AI Research가 EXAONE 3.5 7.8B·32B 모델을 4K·32K 문맥으로 시험해 GPU 기반 구성 대비 와트당 성능 2.25배를 얻었다고 적는다. 비교 GPU 모델명은 없다.
- Rebellions Rebel100 제품 페이지: H200 대비 TPS/Watt 3.2배라고 적는다. 모델, 배치, 문맥 길이, 정밀도는 적혀 있지 않다.

조건이 적히지 않은 배율은 다른 제품과 순위를 매기는 데 쓸 수 없다.

## 4. 메모리와 LLM 서빙

밀집 구조 LLM은 토큰 하나를 만들 때마다 가중치 전체를 한 번 읽으므로, 배치 1 토큰 속도 상한은 메모리 대역폭을 가중치 바이트 수로 나눠 어림한다. 예를 들어 매개변수 80억 개 모델을 8비트 가중치로 올린다고 가정하면 가중치는 8GB다.

| 제품 | 배치 1 상한 (8GB 가중치) | 70B 모델 8비트(70GB) 1장 적재 |
|---|---|---|
| RNGD | 187.5 tokens/s | 불가 (48GB) |
| ATOM | 32.0 tokens/s | 불가 (16GB) |
| ATOM-Max | 128.0 tokens/s | 불가 (64GB) |
| Rebel100 | 600.0 tokens/s | 가능 (144GB) |
| L4 | 37.5 tokens/s | 불가 (24GB) |
| L40S | 108.0 tokens/s | 불가 (48GB) |

*확인일 2026-12. 2절 대역폭을 전부 가중치 읽기에 쓴다고 가정한 이론값이다. 적재 판정은 가중치만 따졌고 KV 캐시 공간과 카드 간 통신은 빠져 있다.*

70B급 모델을 8비트로 한 장에 올릴 수 있는 제품은 표에서 Rebel100뿐이다. 이 판정은 제조사 사양만으로 계산한 것이고, Rebel100은 출시일과 제3자 벤치마크가 공개 자료 없음이다. 나머지는 여러 장에 나눠야 해 카드 간 통신이 처리량에 들어온다.

## 5. 통계적 배경과 벤치마크 수치 해석

### 5-1. 측정 조건

같은 칩도 배치 크기, 시퀀스 길이, 정밀도에 따라 달라진다. RNGD 페이지도 입력 1K 토큰과 31K 토큰 결과를 다른 차트로 나눈다. 긴 입력은 프리필(prefill) 연산과 KV 캐시가 커 짧은 입력 결과로 대신할 수 없다.

와트당 성능은 분모를 확인한다. Furiosa 페이지는 전력을 8장 서버 기준 RNGD 3.0kW, RTX PRO 6000 6.5kW로 잡는다. RNGD 3.0kW는 카드 8장 TDP 합 1.44kW보다 크다. 2절 TOPS/W는 카드 표기 최대값 기준이므로 두 값을 같은 줄에 놓지 않는다. 확인한 MLPerf 세 결과의 로그 요약에는 전력 측정값이 없어, 이 글에는 제3자 규칙으로 잰 와트당 처리량 비교가 없다.

### 5-2. 시나리오별 순위와 동시 사용자 수

3-1절 결과에서 Offline 처리량은 L4가, ResNet50 SingleStream 지연은 ATOM이 앞서고, BERT-99 SingleStream 지연은 L4가 앞선다. 모델과 시나리오를 정하지 않은 순위는 성립하지 않는다.

LLM 서빙에서는 동시 사용자를 늘리면 전체 tokens/s는 오르고 사용자 한 명이 받는 tokens/s는 내려간다. 이 글은 Furiosa가 사용자당 37 tokens/s 지점에서 처리량을 읽은 것을 지연 조건을 고정한 비교로 본다. 779를 37로 나누면 21.1 users/kW다. 페이지 값 21.3과의 차이는 37이 반올림된 값이라면 설명된다.

### 5-3. 백분위와 조기 종료 추정

MLPerf SingleStream의 결과값은 90번째 백분위 지연이다. ATOM ResNet50 실행의 질의 수는 2,526,649개, 중앙값은 0.236ms다. 99번째 백분위는 0.255ms로 중앙값의 1.08배, 최대값은 4.82ms로 20.4배다. L4는 질의 1,641,020개에서 99번째 백분위 0.367ms(1.03배), 최대 1.86ms(5.2배)다.

유한한 질의 수로 정한 백분위에는 추정 오차가 있다. MLPerf LoadGen의 조기 종료(early stopping) 코드는 후보 지연값을 넘는 질의 수를 이항분포로 보고, 그 누적분포를 정규화 불완전 베타 함수(regularized incomplete beta function)로 계산한다. 신뢰수준 상수는 0.99다. 이 글은 이 코드를 관측 백분위보다 보수적인 지연값을 고르는 장치로 읽는다. ATOM 로그의 "Early stopping 90th percentile estimate"는 0.238835ms로, 관측 90번째 백분위 0.238829ms보다 6ns 크다.

## 6. 제조사 발표 도입 사례

제조사 보도자료·블로그·제품 페이지의 사례만 옮긴다. 도입처가 직접 낸 발표는 확인하지 않았다.

| 도입처·용도 | 제품 | 제조사 발표 내용 | 출처 (발표일) |
|---|---|---|---|
| LG AI Research, EXAONE 모델 기업용 솔루션 | RNGD | LG 데이터센터에 설치 | Furiosa 블로그 (2025-07-22) |
| Samsung SDS, NPU-as-a-Service | RNGD | 국내 첫 상용 NPUaaS | RNGD 제품 페이지 |
| 다음(Daum) 검색 AI 요약, Upstage Solar 모델 | RNGD | 하루 약 5억 토큰 생성 | Furiosa 블로그 (2026-07-31) |
| 과기정통부·NIA 공공 AI CCTV 전환 사업, 광역 지자체 관제센터 2곳 | ATOM-Max 서버 | 2026년 8월부터 납품 | Rebellions 보도자료 (2026-08-03) |
| SKT 통화요약 | ATOM-Max | 2025년 12월 상용화 | Rebellions 보도자료 (2026-09-21) |

*확인일 2026-12. 다음 사례 날짜는 블로그 머리말 기준이다(메타데이터는 2026-08-04). SKT 보도자료는 서비스 4종 합계 하루 약 1,400만 건(토큰 환산 40억 개 이상)을 적지만, ATOM-Max를 명시한 것은 통화요약 건뿐이다.*

Rebellions 보도자료(2026-08-18)에 따르면 ATOM-Max 카드·서버는 우수연구개발 혁신제품으로 지정돼 유효기간 3년(최대 6년) 동안 공공기관 수의계약 대상이다.

## 7. 용도별로 먼저 볼 축

| 용도 | 먼저 볼 축 | 후보를 좁히는 방식 |
|---|---|---|
| LLM 서빙 | 메모리 용량·대역폭(4절), vLLM 계열 지원 | 가중치 크기로 카드 장수를 정하고, 같은 사용자당 tokens/s 지점의 처리량을 제조사에 요청하거나 직접 잰다 |
| 비전 추론 | SingleStream 지연과 Offline 처리량(3-1절) | 스트림을 하나씩 처리하면 지연 백분위를, 모아서 처리하면 Offline 처리량을 본다 |
| 전력·랙 제약 | 카드 최대 전력, 슬롯 수 | 랙당 전력 한도에서 서버 본체 전력을 뺀 뒤 카드 최대값으로 나눠 장수를 정한다. 1슬롯은 L4(72W)와 ATOM(85W)뿐이다 |
| 국산화 요건 | 설계 국적, 공공 조달 방식(6절 혁신제품 수의계약) | FuriosaAI, Rebellions가 대상이다. 공정이 TSMC(RNGD), Samsung(Rebel100), 공개 자료 없음(ATOM 계열)으로 갈리므로 요건이 설계 기준인지 확인한다 |

비전 추론에서는 영상 디코딩 위치도 확인한다. L4 페이지는 NVENC 2개, NVDEC 4개, JPEG 디코더 4개를 적고, Furiosa·Rebellions 네 종 페이지에는 디코더 표기가 없다. L40S는 확인하지 않았다.

## 8. AI와 사람의 역할

AI 에이전트는 제조사 문서와 MLCommons 로그 요약에서 값을 뽑고 비율과 상한을 계산했다. 사람은 표의 값을 출처와 대조하고, 희소성·정밀도·전력 기준이 섞인 칸을 어떻게 읽을지 판단한다.

후보를 정한 뒤에는 자기 모델로 같은 사용자당 속도의 처리량, 지연 백분위, 서버 전체 소비전력을 직접 재야 한다. 가격은 제조사 견적으로 받는다.

## 참고 자료

- FuriosaAI Developer Center, FuriosaAI RNGD, https://developer.furiosa.ai/latest/en/overview/rngd.html
- FuriosaAI Developer Center, Furiosa-LLM, https://developer.furiosa.ai/latest/en/furiosa_llm/intro.html
- FuriosaAI, RNGD, https://furiosa.ai/rngd
- FuriosaAI, LG AI Research taps FuriosaAI to achieve 2.25x better LLM inference in production vs GPUs, https://furiosa.ai/blog/lg-ai-research-taps-furiosaai-to-achieve-2-25x-better-llm-inference-in-production-vs-gpus
- FuriosaAI, Furiosa RNGD powers AI-generated overviews for millions of users on Daum, https://furiosa.ai/blog/furiosa-rngd-powers-ai-generated-overviews-for-millions-of-users-on-daum
- Rebellions, ATOM, https://kr.rebellions.ai/rebellions-product/atom-2/
- Rebellions, ATOM-Max, https://kr.rebellions.ai/rebellions-product/atom-max/
- Rebellions, ATOM-Max Server, https://kr.rebellions.ai/rebellions-product/atom-max-server/
- Rebellions, Rebel100, https://kr.rebellions.ai/rebellions-product/rebel100/
- Rebellions SDK 문서, https://docs.rbln.ai/latest/ko/index.html
- RBLN-SW, vllm-rbln README, https://raw.githubusercontent.com/RBLN-SW/vllm-rbln/main/README.md
- Rebellions 보도자료, 공공 CCTV 관제 서버형 NPU 공급, https://kr.rebellions.ai/newsroom/atommax-public-cctv/
- Rebellions 보도자료, 우수연구개발 혁신제품 지정, https://kr.rebellions.ai/newsroom/public_procurement_innovation_product/
- Rebellions 보도자료, SKT 주요 AI 서비스 4개 NPU 확대 적용, https://kr.rebellions.ai/newsroom/rebellions_running_14000traffic_skt_commercialization/
- ServeTheHome, Rebellions REBEL-Quad UCIe and 144GB HBM3E Accelerator at Hot Chips 2025, https://www.servethehome.com/rebellions-rebel-quad-ucie-and-144tb-hbm3e-accelerator-at-hot-chips-2025/
- NVIDIA, L4 Tensor Core GPU, https://www.nvidia.com/en-us/data-center/l4/
- NVIDIA, L40S GPU, https://www.nvidia.com/en-us/data-center/l40s/
- vLLM, Installation, https://docs.vllm.ai/en/latest/getting_started/installation/
- MLCommons, inference_results_v3.0 (closed/rebellions, closed/NVIDIA), https://github.com/mlcommons/inference_results_v3.0
- MLCommons, inference_results_v4.0 (closed/NVIDIA/L40Sx8_TRT), https://github.com/mlcommons/inference_results_v4.0
- MLCommons, inference_results_v2.0 (closed/FuriosaAI), https://github.com/mlcommons/inference_results_v2.0
- MLCommons, MLPerf submission rules (Results categories), https://github.com/mlcommons/policies/blob/master/submission_rules.adoc
- MLCommons, LoadGen early_stopping.cc / results.cc, https://github.com/mlcommons/inference/tree/master/loadgen
- AWS, Amazon EC2 G6 Instances, https://aws.amazon.com/ec2/instance-types/g6/
- AWS, Amazon EC2 G6e Instances, https://aws.amazon.com/ec2/instance-types/g6e/
- Google Cloud, GPU machine types, https://docs.cloud.google.com/compute/docs/gpus
