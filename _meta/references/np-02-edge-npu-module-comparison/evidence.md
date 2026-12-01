# evidence - np-02-edge-npu-module-comparison

열람일: 2026-12-01 (전 출처 공통). 본문 표기는 「확인일 2026-12」.

## 출처 목록

| # | 구분 | 제목 | URL | 확인한 내용 |
|---|---|---|---|---|
| H1 | 제조사 공식 | Hailo-8 M.2 AI Acceleration Module | https://hailo.ai/products/ai-accelerators/hailo-8-m2-ai-acceleration-module/ | 26 TOPS, M.2 Key M(2242, 2260/2280 확장)·B+M·A+E, PCIe Gen3 x4(Key M)/x2(B+M), TF·TFLite·ONNX·Keras·PyTorch, 동작 온도 -40~85도, 가격 표기 없음, 모듈 전력 표기 없음 |
| H2 | 제조사 공식 | Hailo-8 AI Accelerator (칩) | https://hailo.ai/products/ai-accelerators/hailo-8-ai-accelerator/ | 26 TOPS, 2.5W typical, 필요한 메모리를 다이에 통합해 외부 DRAM 불필요 |
| H3 | 제조사 공식 | Hailo-10H M.2 Generative AI Acceleration Module | https://hailo.ai/products/ai-accelerators/hailo-10h-m-2-generative-ai-acceleration-module/ | 40 TOPS INT4 / 20 TOPS INT8, 2.5W typical, 4GB 또는 8GB LPDDR4/4X, PCIe Gen3 x4, M.2 Key M 2242/2280, 동작 온도 -40~85도 |
| H4 | 제조사 공식 | Hailo-10H AI Accelerator (칩) | https://hailo.ai/products/ai-accelerators/hailo-10h-ai-accelerator/ | 2세대 코어, DDR 인터페이스로 LLM·VLM 지원, 토큰 속도 표기 없음 |
| H5 | 제조사 데이터시트 | Hailo-10H M.2 Key M ET Module Datasheet Rev 1.0 (2025-06) | https://hailo.ai/hailo-files/hailo-10h-m-2-key-m-et-datasheet-en/ | 22x80mm, 3.3V, 최대 8.25W, 전형 2.5W 미만, ResNet-50 224x224 @1015 FPS 2.5W, Qwen2 1.5B @11 TPS 2.2W |
| H6 | 제조사 공개 벤치마크 | Hailo Model Zoo, HAILO8 object detection | https://github.com/hailo-ai/hailo_model_zoo/blob/master/docs/public_models/HAILO8/HAILO8_object_detection.rst | yolov8s 44.6/43.9 mAP, 491/491 FPS(batch1/8), yolov8n 37.0/36.4, 1036 FPS, 640x640, i5-9400 호스트, DFC v2.20.0, PCIe Gen3 x4, 상온 |
| H7 | 제조사 공개 벤치마크 | Hailo Model Zoo, HAILO10H object detection | https://github.com/hailo-ai/hailo_model_zoo/blob/master/docs/public_models/HAILO10H/HAILO10H_object_detection.rst | yolov8s 44.6/44.1 mAP, 178/263 FPS, yolov8n 378/367 FPS, i5-9400, DFC v5.5.0, PCIe Gen3 x4, 상온 |
| D1 | 제조사 공식 | DEEPX DX-M1 제품 페이지 | https://deepx.ai/products/dx-m1/ | 25 TOPS INT8, M.2 모듈 최대 5W, LPDDR4x/LPDDR5 최대 8GB, PCIe Gen3 x4, Ultralytics·PyTorch·TF·ONNX·Keras, DX-Compiler v2.0.0·DX-RT v3.0.0, 비전 FPS는 차트 이미지(텍스트 수치 없음, i7-14700K 호스트, batch 1), LLM Qwen2.5-0.5B 58.3 tok/s(x86 PC)·52.8(RPi5), Qwen3.5-4B W6+MTP 13.8 tok/s(x86 PC)·13.2(RPi5), MTP 풀이는 페이지에 없음(본문은 일반 약어 풀이로 표기), LLM SW v0.4.3 alpha |
| D2 | 유통사 | DigiKey DX-M1 M.2 AI Acceleration Module | https://www.digikey.com/en/product-highlight/d/deepx/dx-m1-m2-ai-acceleration-module | DX-M1BNM5604, 1~5W, 4GB LPDDR5, 2280 M-Key, 22x80x4.1mm, 동작 온도 -25~85도(스로틀링 포함), -25~65도(스로틀링 없음), US$217 |
| D3 | 유통사 위키 | DFRobot DFR1252 DX-M1 | https://wiki.dfrobot.com/dfr1252/ | 2~5W, 4GB LPDDR5, 동작 온도 -25~85도(스로틀링 포함), 25~65도 스로틀링 없음으로 표기(DigiKey 표기 -25~65도와 하한이 다름) |
| C1 | 제조사 데이터시트 | Coral M.2 Accelerator datasheet v1.5 | https://coral.ai/docs/m2/datasheet/ (PDF: https://gweb-coral-full.uc.r.appspot.com/static/files/Coral-M2-datasheet.pdf) | 4 TOPS int8, 2 TOPS/W, PCIe Gen2 x1, 2230 A+E / 2280 B+M, MobileNet v2 약 400 FPS, 동작 온도 -20~85도 |
| C2 | 제조사 공식 문서 | Edge TPU 모델 요구사항 | https://gweb-coral-full.uc.r.appspot.com/docs/edgetpu/models-intro/ | 완전 8비트 양자화, TFLite, 정적 텐서, 그래프는 한 번만 분할, 첫 미지원 연산부터 CPU 실행, CPU 부분이 작아도 an order of magnitude 느려질 수 있음 |
| C3 | 제조사 공식 문서 | Edge TPU Compiler | https://gweb-coral-full.uc.r.appspot.com/docs/edgetpu/compiler/ | 약 8MB SRAM 파라미터 캐시, 넘치면 외부 메모리 스트리밍 |
| C4 | 제조사 공개 벤치마크 | Edge TPU performance benchmarks | https://gweb-coral-full.uc.r.appspot.com/docs/edgetpu/benchmarks/ | USB 가속기 기준 MobileNet v2 2.6ms, SSD MobileNet v2 7.2ms, 모델 실행 시간만 측정 |
| C5 | 제조사 공식 | Coral products (developers.google.com) | https://developers.google.com/coral/products | coral.ai 제품 URL이 이 페이지로 리다이렉트, Coral NPU 기반 보드만 게재, M.2 Accelerator 미게재 |
| M1 | 제조사 공식 | Mobilint ARIES | https://www.mobilint.com/aries | ARIES 80 TOPS INT8, 25W TDP, 레이어별 혼합 정밀도, LLM 4비트 가중치, SDK qb, 490+ 아키텍처, 가격 문의 |
| M2 | 제조사 공식 | Mobilint MLA100 PCIe Card | https://mobilint.com/aries/mla100 | 80 TOPS INT8, 25W, 16GB LPDDR4X, 벤치마크(INT8, batch 8) MobileNetV2 11,551 FPS, YOLO11s 784 FPS, YOLO26m 343 FPS, EXAONE-4.0-1.2B 31.62 tok/s/user |
| M3 | 제조사 공식 | Mobilint Docs 색인 | https://docs.mobilint.com/ | MLA10 M.2: 80 TOPS(INT4) 10W 미만 |
| M4 | 제조사 데이터시트 | Mobilint MLA10 M.2 User Guide v2 EN | https://docs.mobilint.com/manuals/mla10-m2/Mobilint_MLA10_M.2_User_Guide_v2_EN.pdf | 80 TOPS(INT4 기준), 1.25GHz, 8코어, LPDDR4X 2GBx2/4GBx2/8GBx2, 4266MT/s, PCIe Gen4 x4, TDP 약 10W, 3.3V, Hat Board 85.6x61.5 + FPCB 22x80/42, PyTorch·TF·TFLite·ONNX·Keras, Linux·Windows |
| M5 | 제3자(시스템 업체) | DFI EC70A-HPT 페이지 | https://pages.dfi.com/ec70a-hpt-industrial-ai-computer-mobilint-npu | MLA10 40 TOPS @약 10W 표기(제조사 문서와 기준 불일치) |
| R1 | 파트너 공식 | Raspberry Pi AI HAT+ | https://www.raspberrypi.com/products/ai-hat/ | 13 TOPS(Hailo-8L)/26 TOPS(Hailo-8), from US$70, 2030년 1월까지 생산 |
| R2 | 파트너 공식 | Raspberry Pi AI HAT+ 2 | https://www.raspberrypi.com/products/ai-hat-plus-2/ | Hailo-10H, 40 TOPS INT4, 8GB, US$200 |

## 확인하지 못한 것

- MLPerf Inference Edge 공식 결과표에서 다섯 제품 제출 결과: 이번 조사에서 확인하지 못함(본문에 그렇게 적음)
- Hailo-8 M.2 모듈 단독 가격, Coral M.2 제조사 공식 가격, Mobilint MLA10 가격
- DX-M1 비전 FPS 수치(차트 이미지), Mobilint MLA10 M.2 단독 벤치마크
- MLA10 INT8 기준 TOPS
