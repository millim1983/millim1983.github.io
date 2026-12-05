---
layout: post
title: "엣지 NPU 모듈 비교 (M.2 가속기, DEEPX, Hailo, Coral Edge TPU, Mobilint)"
subtitle: "DX-M1, Hailo-8, Hailo-10H, Coral M.2 Accelerator, MLA10 M.2의 정밀도별 TOPS, 전력 기준, 메모리 구조, 공개 벤치마크를 공식 자료로 맞대어 본다"
categories: [ax]
tags: [npu, edge-ai, m2-accelerator, hailo, deepx, coral-edge-tpu, mobilint, benchmark, quantization]
toc: true
mermaid: false
status: published
date: 2026-12-05 17:33:53 +09:00
---

## 0. 이 글의 범위

[NPU 구조와 엣지 AI 추론 칩 비교](/ax/ax-06-npu-edge-inference/)에서는 NPU가 CPU·GPU와 어떻게 다른지, 그리고 MCU부터 Jetson까지 계층별로 어떤 칩이 있는지를 다뤘다. 이 글은 그 다음 단계인 제품편이다. 이미 있는 PC나 산업용 보드의 M.2 슬롯에 꽂아 추론을 맡기는 가속기 모듈만 골라, 같은 급 제품을 한 표에 놓고 비교한다.

비교 대상은 DEEPX DX-M1, Hailo-8, Hailo-10H, Google Coral M.2 Accelerator(Edge TPU), Mobilint MLA10 M.2(ARIES 칩)다. 이 글은 제조사 데이터시트, 제품 페이지, 제조사가 공개한 벤치마크 표를 읽고 정리한 조사 노트다. 제품을 직접 구동해 잰 값은 없다. 표의 모든 수치는 글 끝 참고 자료에 있는 문서에서 옮겼고, 나눗셈으로 만든 값은 계산식을 함께 적었다.

## 1. 비교 대상 다섯 제품

- DEEPX DX-M1: 25 TOPS(INT8) 칩을 M.2 2280 Key M 모듈에 얹은 제품이다. 모듈에 LPDDR5 4GB가 달려 있다(DigiKey 품목 DX-M1BNM5604 기준).
- Hailo-8: 26 TOPS 칩이다. Hailo는 필요한 메모리를 다이에 모두 넣어 외부 DRAM이 필요 없다고 밝힌다. M.2 Key M, B+M, A+E 세 가지 키 규격으로 나온다.
- Hailo-10H: Hailo의 2세대 코어다. 40 TOPS(INT4), 20 TOPS(INT8)이고 모듈에 LPDDR4/4X 4GB 또는 8GB를 단다. 제조사는 LLM·VLM 실행을 내세운다.
- Coral M.2 Accelerator: Google Edge TPU 1개를 얹은 모듈이다. 4 TOPS(int8), PCIe Gen2 x1이다. 데이터시트 판권 표기는 2019년이다. 2026년 12월 기준 coral.ai 제품 주소는 developers.google.com/coral로 넘어간다. 그 제품 목록에는 Coral NPU 기반 보드만 있고 M.2 Accelerator는 없다. 단종 공지 자체는 이번 조사에서 확인하지 못했다.
- Mobilint MLA10 M.2: Mobilint ARIES 칩(8코어, 1.25GHz)을 쓴 M.2 모듈이다. 사용자 가이드 v2 기준 80 TOPS이고, 이 값은 INT4 기준이라고 각주에 적혀 있다. 같은 칩을 쓴 MLA100 PCIe 카드는 80 TOPS(INT8), 25W로 표기된다.

MLA10은 모양이 나머지와 다르다. 슬롯에 꽂히는 부분은 22x80mm FPCB이고, 칩이 얹힌 Hat Board(85.6x61.5mm)가 플렉스 케이블로 연결된다. 2280 카드 한 장만 들어갈 공간을 가정한 설계라면 장착 공간을 따로 확인해야 한다.

## 2. 사양 비교

| 항목 | DEEPX DX-M1 | Hailo-8 | Hailo-10H | Coral M.2 (Edge TPU) | Mobilint MLA10 M.2 |
|---|---|---|---|---|---|
| 공칭 성능 | 25 TOPS (INT8) | 26 TOPS (정밀도 표기 없음) | 40 TOPS (INT4), 20 TOPS (INT8) | 4 TOPS (int8) | 80 TOPS (INT4) |
| 전력 표기 | 모듈 최대 5W (유통사 표기 1~5W) | 칩 전형 2.5W (모듈 값 공개 자료 없음) | 전형 2.5W 미만, 최대 8.25W | 2W (4 TOPS 기준) | TDP 약 10W |
| TOPS/W (계산값) | 5.0 (25/5, 최대전력 기준) | 10.4 (26/2.5, 칩 전형) | INT8 8.0, INT4 16.0 (전형 2.5W 기준) | 2 (제조사 표기) | 8.0 (80/10, INT4) |
| 메모리 | LPDDR5 4GB (제품 페이지 최대 8GB) | 온칩, 외부 DRAM 없음 | LPDDR4/4X 4GB 또는 8GB | 온칩 SRAM 약 8MB, 넘치면 외부 메모리에서 스트리밍 | LPDDR4X 4GB, 8GB, 16GB 구성 |
| LLM 실행 표기 | 있음 (LLM SW v0.4.3 alpha) | 표기 없음 | 있음 | 없음 | 있음 (ARIES 계열 LLM 지원) |
| 호스트 인터페이스 | PCIe Gen3 x4 | PCIe Gen3 x4 (Key M), x2 (B+M) | PCIe Gen3 x4 | PCIe Gen2 x1 | PCIe Gen4 x4 |
| 폼팩터 | M.2 2280 Key M | M.2 2242(확장 2260/2280), B+M 2230, A+E 2230 | M.2 2242/2280 Key M | M.2 2230 A+E, 2280 B+M | FPCB 2280/2242 + Hat Board |
| 컴파일러·런타임 | DX-Compiler, DX-RT | Dataflow Compiler, HailoRT | Dataflow Compiler, HailoRT | Edge TPU Compiler, TFLite | SDK qb (Compiler, Runtime, Driver) |
| 입력 프레임워크 | Ultralytics, PyTorch, TF, ONNX, Keras | TF, TFLite, ONNX, Keras, PyTorch | TF, TFLite, Keras, PyTorch, ONNX | 완전 8비트 양자화 TFLite만 | PyTorch, TF, TFLite, ONNX, Keras |
| 동작 온도 | -25~85도 (65도까지 스로틀링 없음, DigiKey·DFRobot 표기) | -40~85도 | -40~85도 | -20~85도 | 공개 자료 없음 (모듈 단위) |
| 공개 가격 | US$217 (DigiKey, 4GB) | 공개 자료 없음 (모듈 단독) | US$200 (Raspberry Pi AI HAT+ 2, 8GB, 보드 일체형) | 공개 자료 없음 (제조사 공식) | 공개 자료 없음 (견적 문의) |

*확인일 2026-12. 출처는 각 제조사 제품 페이지·데이터시트, DigiKey·DFRobot·Raspberry Pi 판매 페이지. 동작 온도는 Hailo 두 제품이 제조사 M.2 제품 페이지, Coral이 M.2 데이터시트, DX-M1이 DigiKey·DFRobot 표기다. TOPS/W는 이 글에서 나눈 값이며 전력 기준(전형, 최대, TDP)이 제품마다 달라 같은 줄에서 직접 비교하면 안 된다.*

표에서 바로 비교할 수 있는 줄은 인터페이스와 폼팩터 정도다. 성능과 전력 줄은 기준이 서로 다르다.

- 정밀도 기준: Hailo-10H와 MLA10의 큰 숫자는 INT4이고, DX-M1과 Coral은 INT8이다. INT8로 맞추면 Hailo-10H는 20 TOPS다. MLA10의 INT8 값은 M.2 문서에 없다. 시스템 업체 DFI의 제품 페이지는 MLA10을 40 TOPS, 약 10W로 적는다. 정밀도 표기가 없어 제조사 문서의 80 TOPS(INT4)와 어느 기준이 다른지는 알 수 없다.
- 전력 기준: Hailo-10H 데이터시트는 전형 2.5W 미만과 최대 8.25W를 함께 적는다. 같은 40 TOPS(INT4)라도 최대 전력으로 나누면 4.8 TOPS/W로, 전형값 기준 16.0의 3분의 1이 안 된다. DX-M1의 5W는 최대값이라 Hailo의 전형값과 나란히 놓으면 DX-M1이 불리하게 보인다.

## 3. 공칭 TOPS와 실측 처리량

TOPS는 칩의 MAC 연산기가 매 클럭 모두 동작한다고 가정한 이론상 최대 초당 연산 수(조 단위)다. 실제 모델 처리량은 연산기가 얼마나 채워지는지(가동률), 가중치·활성값을 메모리에서 얼마나 빨리 가져오는지, 컴파일러가 연산자를 어떻게 나누는지에 따라 정해진다. 아래 표는 공개된 벤치마크 수치를 출처 유형과 함께 모은 것이다.

| 제품 | 모델·입력 | 결과 | 조건 | 출처 유형 |
|---|---|---|---|---|
| Hailo-8 | YOLOv8s, 640x640 | 491 FPS (batch 1), 491 FPS (batch 8) | i5-9400 호스트, PCIe Gen3 x4, 상온, DFC v2.20.0 | 제조사 Model Zoo |
| Hailo-8 | YOLOv8n, 640x640 | 1,036 FPS (batch 1) | 위와 같음 | 제조사 Model Zoo |
| Hailo-10H | YOLOv8s, 640x640 | 178 FPS (batch 1), 263 FPS (batch 8) | i5-9400 호스트, PCIe Gen3 x4, 상온, DFC v5.5.0 | 제조사 Model Zoo |
| Hailo-10H | ResNet-50, 224x224 | 1,015 FPS, 2.5W | 데이터시트 표기 | 제조사 데이터시트 |
| Hailo-10H | Qwen2 1.5B | 11 tokens/s, 2.2W | 데이터시트 표기 | 제조사 데이터시트 |
| Coral M.2 | MobileNet v2 | 약 400 FPS | 데이터시트 서술 | 제조사 데이터시트 |
| DX-M1 | 비전 모델 비교 차트 | 수치가 이미지로만 제공 | i7-14700K 호스트, batch 1, INT8 | 제조사 제품 페이지 |
| DX-M1 | Qwen2.5-0.5B / Qwen3.5-4B (W6+MTP) | 58.3 / 13.8 tokens/s (x86 PC) | LLM SW v0.4.3 alpha | 제조사 제품 페이지 |
| MLA100 (PCIe, 참고) | YOLO11s / EXAONE-4.0-1.2B | 784 FPS / 사용자당 31.62 tokens/s | INT8, batch 8, 25W 카드 | 제조사 제품 페이지 |
| MLA10 M.2 | 공개 자료 없음 | | | |

*확인일 2026-12. MLA100은 같은 칩을 쓴 PCIe 카드 값이므로 M.2 제품과 순위를 매기는 데 쓰지 않는다. MTP는 한 번의 추론에서 여러 토큰을 예측하는 다중 토큰 예측(multi-token prediction)의 약어로, DEEPX 페이지에는 약어로만 적혀 있다. DX-M1의 tokens/s는 페이지에 x86 PC 호스트 값과 Raspberry Pi 5 호스트 값이 함께 있고, 표에는 x86 PC 값을 옮겼다.*

Hailo-8과 Hailo-10H의 YOLOv8s 결과에서 TOPS와 처리량의 관계가 드러난다. Hailo-8의 26 TOPS는 정밀도 표기가 없어 INT8 값으로 간주하면, 공칭 TOPS 비는 26:20, 즉 1.3배다. batch 1 처리량 비는 491:178, 즉 2.8배다. TOPS 하나당 FPS로 바꾸면 Hailo-8은 18.9, Hailo-10H는 8.9다. 두 측정은 같은 호스트 CPU, 같은 PCIe 링크, 같은 입력 해상도에서 나왔으므로 차이는 칩과 컴파일러 버전 쪽에 있다. 원인을 Hailo가 설명한 자료는 이번 조사에서 찾지 못했다. 이 표에서 확인되는 것은 같은 회사, 같은 측정 절차에서도 공칭 TOPS 비(1.3배)로 처리량 비(2.8배)를 어림할 수 없다는 점이다.

batch 크기도 숫자를 바꾼다. Hailo-10H의 YOLOv8s는 batch 1에서 178 FPS, batch 8에서 263 FPS다. 카메라 한 대의 프레임을 도착하는 대로 처리하는 경우에는 batch 1 값이 현실에 가깝다. 여러 카메라 프레임을 모아 한꺼번에 넣는 구조라면 batch 8 값을 볼 수 있다. Mobilint MLA100의 784 FPS는 batch 8 조건이므로 Hailo의 batch 1 값과 바로 비교할 수 없다.

Coral의 Edge TPU 컴파일러 문서에 따르면 칩 안 SRAM(약 8MB)에 다 못 들어간 파라미터는 실행 중 외부 메모리에서 스트리밍한다. Edge TPU 모델 요구사항 문서는 그래프 분할의 기본 동작도 적는다. 컴파일러는 그래프를 한 번만 나누고, 첫 미지원 연산자부터 그 뒤 그래프 전체를 CPU에서 실행한다. 같은 문서는 CPU에서 실행되는 부분이 작아도 추론이 10배 단위(an order of magnitude)로 느려질 수 있다고 적는다.

## 4. 메모리 구조와 생성형 모델

다섯 제품은 메모리 구조로 두 가지로 나뉜다. Hailo-8은 외부 DRAM 없이 칩 안 메모리로 동작하고, Coral은 모델이 SRAM에 들어갈 때 칩 안 메모리만으로 동작한다. 반면 DX-M1, Hailo-10H, MLA10은 모듈에 LPDDR을 단다. LLM 실행 표기가 있는 제품은 뒤쪽 세 개뿐이다.

LLM은 토큰 하나를 만들 때마다 가중치 대부분을 한 번씩 읽는다. 그래서 모듈 DRAM 용량이 올릴 수 있는 모델 크기의 상한을 정하고, batch 1 디코딩에서는 DRAM 대역폭이 토큰 속도의 상한을 정한다. 가중치 용량은 매개변수 수 x 비트 수 / 8 바이트로 어림한다.

- DX-M1이 시연한 Qwen3.5-4B를 6비트 가중치(W6)로 올리면 가중치만 4x10^9 x 6/8 = 3.0GB다. 4GB 모듈에서 KV 캐시와 활성값에 쓸 여유는 1GB 안쪽이 남는다.
- Hailo-10H의 Qwen2 1.5B 결과에서 가중치 비트 수는 데이터시트에 없다. 예를 들어 4비트로 가정해 보자. 가중치는 0.75GB이고, 토큰마다 가중치 전체를 읽는다고 보면 11 tokens/s는 초당 약 8.3GB를 읽는 셈이다. Hailo-10H 데이터시트에는 DRAM 대역폭이 없어 이 값이 상한에 얼마나 가까운지는 판단할 수 없다.

이 어림셈은 가정에 따라 달라진다. 그래도 4GB와 8GB 구성 중 무엇을 살지, 7B급 모델을 올릴 수 있는지는 이 계산으로 먼저 걸러진다. 7B 모델은 4비트로도 가중치만 3.5GB여서, 4GB 모듈에는 KV 캐시를 둘 자리가 거의 없다.

## 5. 통계적 배경과 벤치마크 수치 해석

제조사 표에는 반복 횟수와 분산이 적혀 있지 않다. 이런 수치를 비교할 때는 측정 조건, 분포, 양자화 하락폭의 불확실성을 확인한다.

측정 조건부터 맞춘다. Hailo Model Zoo는 호스트 CPU, PCIe 링크, 온도, 컴파일러 버전을 적고 있어 같은 표 안의 비교는 조건이 맞는다. DX-M1은 다른 호스트(i7-14700K)를 쓴다. Coral 벤치마크 문서는 입력 전처리를 빼고 모델 실행 시간만 잰다고 밝힌다. 전처리, PCIe 전송, 후처리(NMS)를 포함하느냐에 따라 같은 칩의 FPS가 달라지므로, 측정 경계가 다른 수치끼리는 순위를 매기지 않는다.

평균과 함께 분포를 본다. 실시간 비전에서는 평균 FPS보다 지연 시간의 꼬리가 문제가 된다. 직접 검증할 때는 같은 입력으로 예를 들어 수백 회 반복해 중앙값과 99번째 백분위 지연 시간을 함께 기록하고, 장시간 구동해 스로틀링 전후 값을 나눠 본다. DX-M1은 유통사 표기상 65도까지만 스로틀링 없이 동작하므로, 상온 단시간 측정값과 밀폐 함체 장시간 값은 다른 분포에서 나온다.

양자화 하락폭은 신뢰구간과 함께 읽는다. Hailo Model Zoo의 YOLOv8s는 부동소수 44.6 mAP가 Hailo-8에서 43.9, Hailo-10H에서 44.1이다. 하락폭은 0.7점과 0.5점, 상대값으로 1.6%와 1.1%다. 부동소수 모델과 양자화 모델은 같은 평가 이미지로 채점한 짝지은 비교다. 평가 이미지를 복원 추출로 다시 뽑고, 뽑힌 집합에서 두 모델의 mAP를 각각 다시 계산해 차이를 구한다. 이 과정을 여러 번 반복해 얻은 차이의 분포에서 하락폭의 신뢰구간을 잡는다(부트스트랩). 공개 표에는 이 구간이 없으므로, 0.2점 차이(43.9 대 44.1)를 두 칩의 양자화 품질 차이로 해석하기는 어렵다. 실제 판단은 자기 데이터에 같은 절차를 적용해 하락폭과 그 구간을 직접 구한 뒤에 한다.

외부 표준 벤치마크인 MLPerf Inference Edge에서 이 다섯 제품의 제출 결과는 이번 조사에서 확인하지 못했다. 따라서 위 수치는 모두 제조사 발표 값이고, 제3자가 같은 조건으로 재현한 값은 이 글의 표에 없다.

## 6. 용도별로 먼저 볼 축

| 용도 | 먼저 볼 축 | 표에서 읽을 것 | 후보를 좁히는 방식 |
|---|---|---|---|
| 비전 추론 (검출·분류, 상시 카메라) | 목표 모델의 batch 1 FPS, 양자화 후 mAP 하락 | Model Zoo에 목표 모델이 있는지, 측정 해상도 | 공개 표에 목표 모델이 있는 제품을 먼저 두고, 없으면 그 모델을 컴파일해 미지원 연산자 수부터 본다 |
| 생성형 모델 (LLM·VLM) | 모듈 DRAM 용량, 공개 tokens/s와 모델 크기 | LLM 실행 표기, 메모리 구성 | 올릴 모델의 가중치 크기를 비트 수로 계산해 DRAM 용량으로 거른다. 외부 DRAM이 없는 Hailo-8, Coral은 제외된다 |
| 전력 제약 (배터리, 팬리스 함체) | 최대 전력과 스로틀링 조건 | 최대 전력(전형값과 구분), 동작 온도 | 전원 설계는 최대값(Hailo-10H 8.25W, DX-M1 5W, MLA10 약 10W)으로 하고 발열은 함체 안 온도로 확인한다 |
| 공급 안정성·국산화 요건 | 제조사 국적, 생산 지속 공지, 유통 재고 | 단종·생산 기간 공지, 유통사 재고 | 국산 칩 요건이 있으면 DEEPX, Mobilint가 대상이다. 장기 공급은 제조사의 생산 기간 공지를 문서로 받는다 |

공급 쪽에서 문서로 확인된 사례는 두 가지다. Raspberry Pi는 Hailo-8/8L이 들어간 AI HAT+를 최소 2030년 1월까지 생산한다고 적었다. Coral M.2는 앞에서 본 대로 Google의 현재 제품 목록에서 빠져 있다. 새 설계에 Coral을 넣는다면 유통 재고와 수명 주기를 먼저 확인한다.

## 7. AI와 사람의 몫

이 비교표는 AI 에이전트와 함께 만들었다. 에이전트는 제조사 페이지와 데이터시트 PDF를 찾아 항목별 값을 뽑고 TOPS/W와 메모리 용량 어림셈을 계산했다. 사람은 표의 값을 출처와 대조하고, 정밀도·전력 기준이 섞인 줄을 어떻게 읽을지 최종 판단한다.

글 밖에서 남는 일도 있다. 표의 수치는 모두 제조사 발표 값이므로, 후보 두세 개를 정한 뒤 자기 모델과 자기 함체에서 batch 1 지연 시간 분포, 장시간 구동 온도, 양자화 후 정확도 하락폭을 직접 재야 한다. 국산화 요건이나 장기 공급처럼 문서로 받아야 하는 조건은 제조사와 직접 확인한다.

## 참고 자료

- Hailo, Hailo-8 M.2 AI Acceleration Module, https://hailo.ai/products/ai-accelerators/hailo-8-m2-ai-acceleration-module/
- Hailo, Hailo-8 AI Accelerator, https://hailo.ai/products/ai-accelerators/hailo-8-ai-accelerator/
- Hailo, Hailo-10H M.2 Generative AI Acceleration Module, https://hailo.ai/products/ai-accelerators/hailo-10h-m-2-generative-ai-acceleration-module/
- Hailo, Hailo-10H AI Accelerator, https://hailo.ai/products/ai-accelerators/hailo-10h-ai-accelerator/
- Hailo, Hailo-10H M.2 Key M ET Module Datasheet Rev 1.0, https://hailo.ai/hailo-files/hailo-10h-m-2-key-m-et-datasheet-en/
- Hailo Model Zoo, HAILO8 Object Detection, https://github.com/hailo-ai/hailo_model_zoo/blob/master/docs/public_models/HAILO8/HAILO8_object_detection.rst
- Hailo Model Zoo, HAILO10H Object Detection, https://github.com/hailo-ai/hailo_model_zoo/blob/master/docs/public_models/HAILO10H/HAILO10H_object_detection.rst
- DEEPX, DX-M1, https://deepx.ai/products/dx-m1/
- DigiKey, DX-M1 M.2 AI Acceleration Module, https://www.digikey.com/en/product-highlight/d/deepx/dx-m1-m2-ai-acceleration-module
- DFRobot, DX-M1 AI Accelerator (DFR1252), https://wiki.dfrobot.com/dfr1252/
- Coral, M.2 Accelerator datasheet v1.5, https://coral.ai/docs/m2/datasheet/
- Coral, TensorFlow models on the Edge TPU, https://gweb-coral-full.uc.r.appspot.com/docs/edgetpu/models-intro/
- Coral, Edge TPU Compiler, https://gweb-coral-full.uc.r.appspot.com/docs/edgetpu/compiler/
- Coral, Edge TPU performance benchmarks, https://gweb-coral-full.uc.r.appspot.com/docs/edgetpu/benchmarks/
- Google for Developers, Coral products, https://developers.google.com/coral/products
- Mobilint, ARIES, https://www.mobilint.com/aries
- Mobilint, MLA100 PCIe Card, https://mobilint.com/aries/mla100
- Mobilint Docs, https://docs.mobilint.com/
- Mobilint, MLA10 M.2 User Guide v2, https://docs.mobilint.com/manuals/mla10-m2/Mobilint_MLA10_M.2_User_Guide_v2_EN.pdf
- DFI, EC70A-HPT Industrial AI Computer with Mobilint NPU, https://pages.dfi.com/ec70a-hpt-industrial-ai-computer-mobilint-npu
- Raspberry Pi, AI HAT+, https://www.raspberrypi.com/products/ai-hat/
- Raspberry Pi, AI HAT+ 2, https://www.raspberrypi.com/products/ai-hat-plus-2/
