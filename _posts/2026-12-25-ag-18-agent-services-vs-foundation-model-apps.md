---
layout: post
title: "개인 AI 에이전트 제품 비교 (Muse, 피클, ChatGPT dots, Claude Duet, Gemini 에이전트)"
subtitle: "기반 모델, 하네스, 제품의 3층 구성과 기반 모델 회사 대 독립 에이전트 회사의 관계를 공식 발표와 공개 인터뷰로 정리하고, 대화형 앱이 레거시가 되는 조건을 근거에서 가른다"
categories: [industry-analysis]
tags: [ai-agent, personal-agent, foundation-model, agent-harness, meta-muse, pickle, chatgpt-dots, claude-duet, gemini-agent]
toc: true
mermaid: false
status: published
date: 2026-12-25 16:09:31 +09:00
---

## 0. 이 글의 범위

2026년 9월부터 12월 사이에 새로 나오거나 한국에 출시된 개인 AI 에이전트 제품 가운데 다섯 개를 비교한다. Meta의 Muse, OpenAI의 dots, Anthropic의 Claude Duet, Google의 새 Gemini 에이전트, 피클(Pickle)이다. 네 개는 기반 모델 회사의 제품이고 하나는 독립 에이전트 회사의 제품이다. 독립 에이전트 회사 전체를 대표하는 표본은 아니다. 근거는 각 회사의 발표문, 경영진의 공개 발언, 상장 서류에 대한 보도다. 제품을 구동해 잰 값은 없다.

이 글에서 쓰는 말을 먼저 고정한다.

- 기반 모델: 입력을 받아 다음 행동을 정하는 대규모 언어 모델이다. GPT-6 Astra, Claude Opus 5.5, Muse Spark가 여기에 든다.
- 하네스: 기반 모델에 도구, 메모리, 권한 규칙, 실행 환경을 붙이는 소프트웨어 층이다. Google은 Gemini Spark 발표문에서 이 층을 가리켜 "Antigravity harness"라는 이름을 썼다.
- 에이전트 제품: 기반 모델과 하네스를 묶어 사용자에게 내놓은 앱이다.
- 대화형 앱: ChatGPT, Claude, Gemini 앱처럼 채팅 화면이 중심인 앱이다. 이 글에서 「레거시」 여부를 묻는 대상은 이 앱이다.
- 기반 모델 회사: 기반 모델을 직접 만드는 회사다. 이 글에서는 Meta, OpenAI, Anthropic, Google이다.
- 독립 에이전트 회사: 기반 모델을 밖에서 받아 에이전트 제품을 만드는 회사다. 비교표에서는 피클이고, 4절의 Windsurf와 Cursor도 외부 모델을 쓰는 회사다.

하네스의 네 요소가 각각 무슨 일을 하는지는 [AI 에이전트 아키텍처 (LLM, 도구, 메모리, 루프)](/building-with-ai/agent-01-architecture/)에서 다뤘다.

## 1. Muse와 피클의 정체

Meta 뉴스룸의 2026년 9월 8일 자 글은 자사 제품을 이렇게 정의한다. "Muse(뮤즈)는 질문에 답하는 데 그치지 않고, 실제로 업무를 수행하는 개인 AI 에이전트입니다." 기반 모델은 Meta가 만든 Muse Spark다. 한국 출시일은 Meta 뉴스룸 기준 2026년 12월 10일이다.

피클은 Pickle이라는 스타트업의 제품이다. Y Combinator 회사 소개 페이지에는 2025년 겨울 배치, 샌프란시스코 소재, 창업자 4명으로 적혀 있다. 소개 문구는 "The personal AI agent network for Asia"다. 지디넷코리아의 2026년 12월 15일 자 대표 인터뷰 기사는 피클이 미국에서 먼저 나왔고 한국 베타는 10월 14일에 시작했다고 적는다. 같은 기사는 피클이 작업 난이도별로 6개 이상의 AI 모델을 조합한다고 적는다. 모델 이름은 기사에 없다.

그래서 두 제품을 묶어 「독립 에이전트 회사 대 기반 모델 회사」의 구도로 볼 수 없다. Muse를 만든 Meta가 기반 모델 회사이기 때문이다. 외부 기반 모델 위에 만든 제품은 둘 중 피클뿐이다.

## 2. 구성 비교: 기반 모델, 하네스, 제품

| 항목 | Muse (Meta) | dots (OpenAI) | Claude Duet (Anthropic) | 새 Gemini 에이전트 (Google) | 피클 (Pickle) |
|---|---|---|---|---|---|
| 회사 구분 | 기반 모델 회사 | 기반 모델 회사 | 기반 모델 회사 | 기반 모델 회사 | 독립 에이전트 회사 |
| 출시 | 2026-09-08 미국, 12-10 한국 | 2026-09-29 | 2026-10-21 연구 미리보기, 12-10 해제 | 2026-12-14 (게시 메타데이터 기준, UTC) | 2026-10-14 한국 베타 (미국 선출시, 날짜 표기 없음) |
| 대상 작업 | 할 일 챙기기, 작업·프로젝트 대행 | 대화 사이에도 이어지는 진행형 작업 | 업무 중심의 선제적 작업 | 일상 심부름, 업체 전화(한국 제외), Google Pay 결제(미국만) | 예약, 주문, 전화 대행 |
| 사용 모델 공개 | 공개 (Muse Spark) | 공개 (GPT-6 Astra, 11-03 갱신에 GPT-6.1 Terra 추가) | 공개 (Claude Opus 5.5) | 표기 없음 | 이름 비공개 (6개 이상 조합) |
| 실행 환경 | 전용 브라우저를 갖춘 Muse Secure VM | dot마다 클라우드 컴퓨터와 브라우저 | 자체 브라우저를 갖춘 가상 머신 | 하드웨어 격리 가상 머신 | 이용자별로 분리한 가상 머신, 한국용 브라우저 자체 구축 (보도 기준) |
| 승인 규칙 | 이메일 전송·구매 전 확인 | 기본 규칙 + 사용자 지정 규칙, 비밀번호 변경은 사용자 몫 | 이메일 전송·구매 전 확인(예약 작업은 예외 있음), 분류기 승인, 증권 거래·계좌 간 이체 금지 | 메시지 전송·구매 전 확인 | 결제·본인 인증은 사용자 승인 |
| 가격 공개 | 기본 무료, 구독 가격 표기 없음 | 요금제에 포함, 발표문에 금액 없음 | 요금제에 포함, 발표문에 금액 없음 | 미국·캐나다·호주·한국 대상 사용자 무료 | 일일 무료 사용량, 초기화권 2,900원·5,800원 |

*열람일 2026-12-23. 피클을 뺀 네 열은 모두 제조사 발표(각 회사 발표문)다. 피클 열은 Y Combinator 페이지, 지디넷코리아 기사, 디지털데일리 2026년 11월 3일 자 체험 기사에서 옮겼다. 제3자가 같은 조건으로 잰 성능 값은 이 표에 없다.*

표에서 읽히는 것은 세 가지다.

첫째, 실행 환경이 같은 구조다. 기반 모델 회사 네 곳의 발표문과 피클을 다룬 지디넷코리아 기사가 모두 가상 머신을 적는다. Google 글의 표현은 "dedicated, hardware-isolated virtual machines"다. 이 구조에서는 사용자가 앱을 닫아도 작업이 이어진다.

둘째, 권한 규칙은 회사마다 선이 다르다. Meta 글은 확인 절차를 적는다. "Muse는 이메일 전송이나 구매와 같은 민감한 작업을 수행하기 전에 사용자에게 확인을 요청합니다." OpenAI 발표문은 사용자가 행동별로 허용, 승인 요구, 차단을 정하게 한다. Anthropic 글은 승인이 있어도 안 되는 일을 둔다. "A few things are off-limits even with your approval, like trading securities or moving money between accounts."

셋째, 모델 이름의 공개 범위가 다르다. Meta, OpenAI, Anthropic은 발표문에 모델 이름을 적었다. Google의 새 에이전트 글에는 모델 표기가 없고, 피클은 여러 모델을 조합한다는 사실만 알려져 있다. 독립 에이전트 회사가 하나뿐이라 이 차이를 회사 구분의 차이로 일반화할 수는 없다.

## 3. 대화형 앱에 실행 기능이 들어온 경과

| 날짜 | 회사 | 발표 | 범위 |
|---|---|---|---|
| 2024-10-22 | Anthropic | computer use | 개발자용 공개 베타, 화면을 보고 커서와 키보드를 조작 |
| 2025-01-23 | OpenAI | Operator | 미국 Pro 사용자 대상 연구 미리보기, 자체 브라우저 |
| 2025-07-17 | OpenAI | ChatGPT agent | ChatGPT 안에서 자체 가상 컴퓨터로 작업, Operator를 흡수 |
| 2026-01-12 | Anthropic | Cowork | 데스크톱 앱의 연구 미리보기 |
| 2026-05-19 | Google | Gemini Spark | 24시간 동작하는 개인 에이전트 발표, 미국 AI Ultra 구독자 베타는 다음 주 예정으로 공지 |
| 2026-09-08 | Meta | Muse | 별도 앱, 미국부터 |
| 2026-09-29 | OpenAI | dots | ChatGPT 요금제에 포함된 상시 에이전트 |
| 2026-10-21 | Anthropic | Claude Duet | 별도 앱과 claude.ai |
| 2026-12-14 | Google | 새 Gemini 에이전트 | Gemini 앱의 Agent 탭, 4개국 |

*출처는 각 회사 발표문. Cowork 날짜는 Anthropic의 2026년 1월 13일 자 Labs 글이 전날 출시했다고 적은 데서 계산했다.*

이 글은 경과를 두 단계로 나눈다. 2024년 10월부터 2026년 1월까지는 대화형 앱이나 개발자 도구에 화면 조작과 가상 컴퓨터를 붙이는 단계다. 2026년 5월 이후는 사용자가 자리를 비운 동안에도 도는 상시 에이전트 단계다. Meta 발표(9월 8일)부터 Anthropic 발표(10월 21일)까지는 43일이다.

넣는 자리는 회사마다 다르다. OpenAI와 Google은 자사 대화형 앱 안에 에이전트를 넣었다. Google 글은 기존 채팅을 두고 이렇게 적는다. "Your individual, focused chats aren't going anywhere." Meta와 Anthropic은 별도 앱을 냈다. Claude Duet의 경우 Claude 계정의 메모리, 스킬, 연결 앱이 에이전트 제품의 하네스로 이어진다. 앱 자체는 Claude 앱과 별개다.

## 4. 모델 공급사와 에이전트 회사의 관계

### 4.1 모델 교체 가능성

지디넷코리아 기사에 따르면 피클은 작업 난이도별로 6개 이상의 AI 모델을 조합하고, 외부 모델 공급사와 제로 데이터 리텐션(ZDR, 요청 처리 뒤 데이터를 보관하지 않는 조건) 계약을 진행하고 있다. 어느 회사 모델인지, 비중이 어떤지는 공개되지 않았다.

기반 모델 회사 쪽 제품도 모델 하나에 고정돼 있지 않다. OpenAI 발표문의 11월 3일 갱신에 따르면 dot은 "can draw on different models for different parts of its work"다.

### 4.2 공급 중단 사례

2025년 6월 5일 TechCrunch 행사(TC Sessions: AI) 무대에서 Anthropic 공동창업자는 코딩 에이전트 회사 Windsurf의 Claude 직접 이용을 끊은 이유를 설명했다. Windsurf가 OpenAI에 인수된다는 보도가 배경이었고, 그의 말은 "I think it would be odd for us to be selling Claude to OpenAI"였다. 그는 연산 자원이 부족해 오래 갈 협력 관계에 용량을 돌린다고도 말했다. 같은 기사에 따르면 그는 Cursor 같은 회사와 경쟁 관계라는 견해는 부정했다. 기사는 Cursor가 자체 모델을 개발하고 있다고 적는다.

### 4.3 비용과 요금제

기반 모델의 토큰 비용이 에이전트 제품의 요금제에 반영된 사례가 있다. 코딩 에이전트 제품 Cursor는 2025년 7월 4일 자 공지에서 요금 체계 변경을 설명했다. "We moved from request-based pricing to $20 of included usage on Pro." 이유로는 요청마다 토큰 소모가 크게 달라졌다는 점을 들었다. 이 요금은 Cursor가 정한 것이다. 반대 방향의 발언도 있다. 지디넷코리아 인터뷰에서 피클 대표는 중급 이하 모델의 가격이 빠르게 낮아지고 있다고 말했다.

모델 공급사의 구독 요금제가 바뀔 뻔한 사례도 있다. InfoWorld의 2026년 5월 14일 자 보도에 따르면 Anthropic은 6월 15일부터 Agent SDK와 제3자 프레임워크를 통한 사용을 구독 한도에서 떼어 API 수준 요율의 월 크레딧으로 옮기겠다고 예고했다. Anthropic 지원 문서의 6월 15일 갱신은 이 변경을 보류했다고 적는다. "We've paused the previously-announced changes to Claude Agent SDK usage." 같은 문서의 10월 7일 갱신은 Max, Ultra, Team 요금제에 월 API 크레딧을 더했고, 요금제로 로그인한 Agent SDK 사용은 계속 구독 한도에서 차감된다고 적는다.

### 4.4 매출 집중도

기반 모델 회사 쪽 매출이 소수 고객에 얼마나 모여 있는지는 보도로 일부 알려져 있다. Anthropic이 2026년 10월 제출한 상장 신청서(S-1)를 다룬 Motley Fool의 10월 26일 자 기사에 따르면 2026년 3분기 매출의 79%가 상위 5개 고객 밖에서 나왔다. 상위 5개 고객 몫은 21%가 된다. Fortune의 같은 날 기사는 2026년 첫 9개월 기준 상위 5개 고객 비중을 약 25%로 적는다. 두 값은 집계 기간이 다르고, S-1 원문과 대조하지 않은 보도 값이다. 두 보도는 상위 5개 고객의 이름과 업종을 적지 않는다. 독립 에이전트 회사의 몫은 이 수치로 알 수 없다.

이 글의 정리: 외부 모델을 쓰는 에이전트 회사는 모델 공급사의 고객이다. 공급사가 같은 작업을 하는 에이전트 제품을 내면 경쟁자도 된다. 피클의 공급사가 어디인지는 공개되지 않아, 2절의 네 회사와 피클이 실제로 이 관계인지는 알 수 없다. 협력 사례는 있다. Sierra의 2026년 12월 15일 자 글에 따르면 개인 에이전트와 기업의 연결 규격인 포피(Personal Agent Protocol)는 Sierra와 Meta가 10월에 발표했고, 피클이 설계 파트너로 합류했다.

## 5. 인용한 사용 통계가 잰 것

- 대화 분류 비율: OpenAI 경제연구팀과 하버드대 연구자가 2025년 9월 15일 공개한 NBER 워킹페이퍼는 ChatGPT 대화 150만 건을 표본으로 삼았다. 개인용 요금제만 대상으로 한 값이다. 메시지는 묻기(Asking) 49%, 하기(Doing) 40%, 표현(Expressing) 11%로 분류됐고 합은 100%다. 「하기」는 글 초안, 계획, 프로그래밍처럼 산출물을 받아 가는 요청이다. 이 글은 이 값을 예약, 결제, 전화 같은 외부 실행의 비율로 읽지 않는다. 공개 시점도 dots 출시보다 약 1년 앞선다.
- 주간 활성 이용자: 같은 글(2025년 9월)은 ChatGPT의 주간 활성 이용자를 7억 명으로 적는다. OpenAI 발표 값이다. 에이전트 기능을 쓴 사람 수는 따로 나와 있지 않다.
- 월간 활성 이용자: 피클의 100만 명은 Sierra 글과 지디넷코리아 기사에 나온 회사 발표 값이다. 출시 때 약 4만 명에서 57일 만에 25배가 됐다(100만 / 4만). 같은 Sierra 글은 일간 활성 이용자가 120만 명을 넘었다고도 적는다. 두 값의 집계 시점과 방법이 없어 서로 맞춰 볼 수 없다. ChatGPT의 7억과는 주간 값과 월간 값이라는 차이에 더해 시점도 약 15개월 차이가 나므로 비교하지 않는다.
- 앱스토어 순위: 디지털데일리 기사는 2026년 11월 3일 국내 앱스토어 iPhone 생산성 무료 차트에서 피클이 3위였다고 적는다. 순위는 이용자 수가 아니다.

「에이전트 제품이 대화형 앱의 사용량을 얼마나 옮겨 갔는가」를 같은 표본에서 잰 공개 통계는 이 글의 참고 자료에는 없다.

## 6. 대화형 앱에 레거시라는 말이 성립하는 조건과 성립하지 않는 조건

이 절은 이 글의 정리다. 묻는 대상은 0절에서 정한 대화형 앱이다.

| 구분 | 조건 | 앞 절의 근거 |
|---|---|---|
| 성립 | 에이전트가 대화형 앱 밖의 별도 앱으로 나오고 사용자가 그쪽으로 옮길 때 | 3절: Meta와 Anthropic은 별도 앱을 냈다. 이용이 옮겨 갔는지 잰 값은 없다 |
| 성립 | 독립 에이전트 회사의 제품이 사용자 접점을 가져갈 때 | 1절: 피클은 6개 이상 모델을 조합한다(기사 서술). 5절: 한국 베타 57일 만에 월간 100만 명(회사 발표) |
| 성립 | 사용 수요가 묻기에서 맡기기로 옮겨 갈 때 | 5절: 이 이동을 잰 공개 통계는 참고 자료에 없다. 조건만 세울 수 있다 |
| 불성립 | 대화형 앱이 에이전트를 자기 안에 넣을 때 | 3절: dots는 ChatGPT 요금제에 포함되고, 새 Gemini 에이전트는 Gemini 앱의 Agent 탭에 있다 |
| 불성립 | 대화형 앱의 채팅과 계정 자산이 계속 쓰일 때 | 3절: Google 글은 개별 채팅이 그대로 남는다고 적는다. Claude Duet은 Claude 계정의 메모리와 연결 앱을 이어받는다 |
| 불성립 | 묻기 수요가 대화형 앱에 남을 때 | 5절: 2025년 표본에서 메시지의 49%가 묻기였다. 다만 dots와 새 Gemini 에이전트도 질문을 받으므로, 이 수요가 대화형 앱에 남는지는 이 값으로 알 수 없다 |

이 글이 다룬 네 회사는 모두 채팅에 그치지 않는 제품을 내놓았다. 이 사실은 채팅만으로는 부족하다고 네 회사가 판단했다는 해석을 뒷받침한다. 채팅만 있는 제품의 이용이 줄었는지는 이 글의 자료로 알 수 없다. 여섯 조건 가운데 제3자가 잰 수치로 확인된 것은 없고, 성립 쪽과 불성립 쪽 모두 발표문과 회사 발표 값에 기대고 있다.

기반 모델 회사의 지위는 별개의 질문이다. 4.2절에서 Windsurf의 Claude 직접 이용을 끊은 결정은 모델 공급사가 했다. 이 근거는 회사의 지위에 대한 것이고 대화형 앱의 이용량에 대한 것은 아니다.

판단을 보류할 지점도 있다. Anthropic은 Claude Duet 글에 개인 심부름 쪽이 아직 약하다고 적었다. "We built its core functionality around work, so personal errands, such as booking tickets, aren't quite as strong." 피클의 대상 작업은 예약과 전화다. 두 제품이 같은 작업에서 어느 쪽이 나은지는 제3자 측정이 나와야 말할 수 있다.

## 7. AI와 사람의 역할

이 글은 AI 에이전트와 함께 만들었다. 에이전트는 검색으로 각 회사의 발표문, 인터뷰 기사, 상장 서류 보도를 찾아 열었다. 그 뒤 출시일, 모델, 실행 환경, 승인 규칙, 요금 문구를 뽑아 표로 옮겼고 날짜 간격(43일, 57일)과 비율(25배, 21%)을 계산했다. 큰따옴표 인용은 초안 뒤 별도 검토 단계에서 내려받은 원문과 대조했다. 피클 공식 사이트의 본문과 S-1 원문은 대조 대상에 들지 못했다.

사람이 할 일은 두 가지다. 보도 기준으로 적은 S-1 수치를 원문에서 확인한다. 6절의 조건 가운데 어느 것을 자기 상황에 적용할지 정한다. 예를 들어 도입할 에이전트 제품을 고르는 경우라면 4절의 공급·요금 사례를 계약 조건으로 옮기는 일이 남는다.

## 참고 자료

1차 자료(회사 발표문·공식 문서)

- Meta, 세계 최초의 모두를 위한 개인 AI 에이전트, Muse를 소개합니다, https://about.fb.com/ko/news/2026/09/introducing-muse-the-worlds-first-personal-ai-agent-built-for-everyone/
- Meta, Meta의 개인 AI 에이전트 'Muse' 한국 출시, https://about.fb.com/ko/news/2026/12/meta-muse-launch-in-korea/
- OpenAI, Introducing dots, https://openai.com/index/introducing-dots/
- OpenAI, Introducing Operator, https://openai.com/index/introducing-operator/
- OpenAI, Introducing ChatGPT agent, https://openai.com/index/introducing-chatgpt-agent/
- OpenAI, How people are using ChatGPT, https://openai.com/index/how-people-are-using-chatgpt/
- Anthropic, Introducing Claude Duet, https://claude.com/resources/articles/claude-duet
- Anthropic, Introducing computer use, a new Claude 3.5 Sonnet, and Claude 3.5 Haiku, https://www.anthropic.com/news/3-5-models-and-computer-use
- Anthropic, Introducing Labs, https://www.anthropic.com/news/introducing-anthropic-labs
- Anthropic, Use the Claude Agent SDK with your Claude plan, https://support.claude.com/en/articles/15036540-use-the-claude-agent-sdk-with-your-claude-plan
- Google, The Gemini app becomes more agentic, delivering proactive, 24/7 help, https://blog.google/innovation-and-ai/products/gemini-app/next-evolution-gemini-app/
- Google, Meet the new Gemini agent, built to stay steps ahead, https://blog.google/innovation-and-ai/products/gemini-app/new-gemini-agent/
- Y Combinator, Pickle, https://www.ycombinator.com/companies/pickle-2
- Sierra, Pickle joins Poppy, https://sierra.ai/blog/pickle-joins-poppy
- Cursor 블로그, 2025년 6월 요금 변경 안내, https://cursor.com/blog/june-2025-pricing

공개 인터뷰·보도(본문에 보도임을 밝힌 것)

- 지디넷코리아, [AI 리더스] 이용자 90%가 한국인…피클, '전 국민 AI 비서' 노린다, https://zdnet.co.kr/view/?no=20261215150808
- 디지털데일리, [PLAY IT] 생활형 AI 라이징스타 '피클' 써보니, https://www.ddaily.co.kr/page/view/2026110303331226363
- TechCrunch, Anthropic co-founder on cutting access to Windsurf, https://techcrunch.com/2025/06/05/anthropic-co-founder-on-cutting-access-to-windsurf-it-would-be-odd-for-us-to-sell-claude-to-openai/
- InfoWorld, Anthropic puts Claude agents on a meter across its subscriptions, https://www.infoworld.com/article/4171274/anthropic-puts-claude-agents-on-a-meter-across-its-subscriptions.html
- Motley Fool, 5 Key Numbers From Anthropic's S-1 Filing, https://www.fool.com/investing/2026/10/26/5-key-numbers-from-anthropic-s-s-1-filing/
- Fortune, Anthropic S-1 risk factors, https://fortune.com/2026/10/26/anthropic-s1-risk-factors-existential-risk-pentagon-dario-amodei/
