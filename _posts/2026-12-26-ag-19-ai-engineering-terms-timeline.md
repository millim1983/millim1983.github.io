---
layout: post
title: "AI 에이전트 엔지니어링 용어 변천 (프롬프트 엔지니어링, 컨텍스트 엔지니어링, 하네스 엔지니어링)"
subtitle: "2020~2026년 논문과 공식 글에서 각 용어가 어떤 뜻으로 쓰였는지 날짜와 원문으로 정리하고, 관심 대상이 문장에서 컨텍스트, 실행 환경으로 옮겨 간 범위를 근거가 있는 만큼만 적는다"
categories: [building-with-ai]
tags: [prompt-engineering, chain-of-thought, rag, function-calling, mcp, context-engineering, harness-engineering, loop-engineering, agent-evals, conditional-probability]
toc: true
mermaid: false
math: true
status: published
date: 2026-12-26 15:50:11 +09:00
---

이 글은 AI 서비스와 에이전트 분야의 용어가 2020년부터 2026년까지 어떻게 바뀌었는지 정리한 스터디 노트다. 근거는 글 끝 참고 자료의 논문, 기반 모델 회사의 공식 글, 용어를 쓴 당사자의 글이다. 표의 날짜는 해당 출처의 게시일이며 용어가 처음 쓰인 날이 아니다. 검색 추이나 논문 수처럼 유행 정도를 재는 지표는 출처 있는 값을 찾지 못해 싣지 않았다. 그래서 「유행했다」 대신 「해당 출처에서 쓰였다」로 적는다. 참고 자료 34건 중 12건이 Anthropic 의 글과 문서다. 2024년 이후 서술에는 한 회사의 용어 사용이 많이 반영돼 있다.

## 1. 연도별 용어와 출처

표 1. 2020~2024년

| 게시일 | 용어 | 출처 | 출처에서의 뜻 | 풀려던 문제 |
|---|---|---|---|---|
| 2020-05 | RAG | [Lewis 외](https://arxiv.org/abs/2005.11401) | 생성 모델에 검색기와 문서 색인을 붙인 구조 | 파라미터에 든 지식은 갱신과 출처 제시가 어렵다 |
| 2020-05 | few-shot | [Brown 외](https://arxiv.org/abs/2005.14165) | 과제와 시연 몇 개를 텍스트로만 준다 | 과제마다 하던 미세조정 |
| 2021-07 | 프롬프트 기반 학습 | [Liu 외](https://arxiv.org/abs/2107.13586) | 입력을 틀에 넣어 프롬프트로 바꾼다. 4절에서 프롬프트 엔지니어링을 정의 | 프롬프트 방법의 체계 정리 |
| 2022-01 | chain-of-thought | [Wei 외](https://arxiv.org/abs/2201.11903) | 최종 출력에 이르는 중간 추론 단계 | 산술, 상식, 기호 추론 |
| 2022-10 | ReAct | [Yao 외](https://arxiv.org/abs/2210.03629) | 추론 기록과 행동을 번갈아 생성한다 | 계획 수정과 외부 정보 조회 |
| 2023-02 | 프롬프트 엔지니어링 | [White 외](https://arxiv.org/abs/2302.11382) | LLM 과 대화하는 기술, 패턴 목록으로 정리 | 프롬프트 작성 지식의 재사용 |
| 2023-06 | 함수 호출 | [OpenAI](https://openai.com/index/function-calling-and-other-api-updates/) | 함수를 기술하면 모델이 인자를 JSON 으로 낸다 | 모델 출력을 외부 도구에 연결 |
| 2023-06 | LLM 기반 자율 에이전트 | [Weng](https://lilianweng.github.io/posts/2023-06-23-agent/) | LLM 을 제어기로 두고 계획, 메모리, 도구 사용을 붙인다 | 글 생성을 넘는 문제 해결 |
| 2023-08 | 멀티에이전트 대화 | [Wu 외](https://arxiv.org/abs/2308.08155) | 서로 대화하는 여러 에이전트로 과제를 푼다 | LLM 응용 개발 틀 |
| 2023-12 | 미세조정 대 RAG | [Ovadia 외](https://arxiv.org/abs/2312.05934) | 비지도 미세조정과 RAG 를 지식 주입 방법으로 비교 | 새 지식을 넣는 방법 선택 |
| 2024-03 | 에이전틱 워크플로 | [Ng](https://www.deeplearning.ai/the-batch/issue-241/) | 반성, 도구 사용, 계획, 멀티에이전트 협업 네 패턴 | 한 번에 답을 쓰는 zero-shot 사용 |
| 2024-03 | 평가(evals) | [Husain](https://hamel.dev/blog/posts/evals/) | 단위 테스트, 모델과 사람 평가, A/B 테스트 세 수준 | 평가 체계 없이 만든 제품의 실패 |
| 2024-11 | MCP | [Anthropic](https://www.anthropic.com/news/model-context-protocol) | AI 어시스턴트와 데이터 시스템을 잇는 개방 표준 | 데이터원마다 따로 짜던 연결 |
| 2024-12 | 워크플로와 에이전트 | [Anthropic](https://www.anthropic.com/engineering/building-effective-agents) | 정해진 코드 경로면 워크플로, 모델이 과정을 정하면 에이전트 | 두 구조의 구분과 선택 |

표 2. 2025~2026년

| 게시일 | 용어 | 출처 | 출처에서의 뜻 | 풀려던 문제 |
|---|---|---|---|---|
| 2025-03 | 바이브 코딩 | [Willison](https://simonwillison.net/2025/Mar/19/vibe-coding/) (Karpathy 2월 글 인용) | 코드를 검토하지 않고 LLM 으로 소프트웨어를 만든다 | 주말용 일회성 프로젝트(Karpathy) |
| 2025-04 | A2A | [Google](https://developers.googleblog.com/en/a2a-a-new-era-of-agent-interoperability/) | 에이전트끼리 협업하는 개방 프로토콜, MCP 를 보완 | 프레임워크가 다른 에이전트의 연동 |
| 2025-06 | 컨텍스트 엔지니어링 | [Willison](https://simonwillison.net/2025/Jun/27/context-engineering/) (Lutke, Karpathy 인용) | 과제를 풀 수 있게 컨텍스트를 모두 주는 일 | 프롬프트 엔지니어링이라는 이름의 좁은 인상 |
| 2025-07 | 컨텍스트 부패(context rot) | [Hong 외](https://www.trychroma.com/research/context-rot) | 입력이 길어질수록 성능이 불안정해진다 | 긴 입력의 성능 측정(LLM 18개) |
| 2025-09 | 컨텍스트 엔지니어링 | [Anthropic](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) | 추론 때 넣을 토큰 집합을 고르고 유지하는 전략 | 유한한 컨텍스트 창 |
| 2025-10 | 에이전트 스킬 | [Anthropic](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills) | SKILL.md 가 든 디렉터리, 이름과 설명만 먼저 읽는다 | 절차 지식을 필요할 때만 불러오기 |
| 2025-11 | 하네스 | [Anthropic](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents) | Claude Agent SDK 를 범용 에이전트 하네스로 부른다 | 세션마다 기억 없이 시작하는 장기 작업 |
| 2026-02 | 하네스 엔지니어링 | [Hashimoto](https://mitchellh.com/writing/my-ai-adoption-journey) | 에이전트가 같은 실수를 반복하지 않게 환경을 고친다 | 에이전트의 반복 실수 |
| 2026-02 | 하네스 엔지니어링 | [OpenAI](https://openai.com/index/harness-engineering/) | 제목에 쓰고 본문에서 정의하지 않는다. 엔지니어의 일은 환경 설계, 의도 명세, 피드백 루프 구축 | 에이전트의 안정적 작업 |
| 2026-06 | 루프 엔지니어링 | [Osmani](https://addyosmani.com/blog/loop-engineering/) | 사람 대신 에이전트에 프롬프트를 넣는 시스템을 설계한다 | 사람이 한 차례씩 지시하고 결과를 읽는 사용 방식 |
| 2026-11 | 골 엔지니어링 | [Chase 외](https://www.langchain.com/blog/goal-engineering) | 검토와 피드백이 쉽도록 에이전트의 목표와 범위를 정한다 | 에이전트가 사람의 피드백에서 배우는 단계가 병목 |
| 표기 없음(순서 밖) | 서브에이전트 | [Claude Code 문서](https://code.claude.com/docs/en/sub-agents) | 자체 컨텍스트 창과 도구 권한을 가진 보조 에이전트 | 주 대화의 컨텍스트 보존 |

프롬프트 엔지니어링이라는 말을 처음 쓴 글은 찾지 못했다. 표에 실은 논문 가운데서는 Liu 외(2021)가 가장 이르다. Liu 외는 4절 제목으로 이 말을 쓰고, 후속 과제에서 성능이 가장 좋은 프롬프트 함수를 만드는 과정으로 정의한다. Wei 외(2022)에도 "did not undergo prompt engineering" 이라는 구절이 있다. White 외(2023)는 이 말을 논문 제목에 쓰고 패턴 목록으로 정리한다. 표의 2023-02 는 White 외의 게시일이며 이 말이 처음 쓰인 날이 아니다.

에이전틱 AI 와 에이전틱 엔지니어링은 표에 넣지 않았다. 전자는 시장조사 회사의 2024년 10월 보도자료, 후자는 Karpathy 의 2026년 2월 X 글이 출처로 전해지지만 두 원 출처를 확인하지 못했다. 루프 엔지니어링도 Osmani 의 글에 쓰였다는 것까지만 적는다. Osmani 는 Peter Steinberger 와 Boris Cherny 의 발언을 인용하며 이 개념을 설명하고, 용어를 누가 처음 썼는지는 밝히지 않는다.

## 2. 관심 대상의 이동

표의 용어를 관심 대상에 따라 셋으로 묶는다. 묶음 자체는 이 글의 정리다. 원문이 직접 말한 연결은 따로 밝힌다.

### 2-1. 모델에게 주는 문장

입력 문장을 다룬 글로 Brown 외(2020), Wei 외(2022), White 외(2023)를 묶는다. Brown 외의 few-shot 은 시연을 입력에 넣는 방식이다. Wei 외는 시연마다 중간 추론을 덧붙인다. White 외는 프롬프트를 규칙을 강제하고 절차를 자동화하는 지시문으로 정의한다. 세 논문 모두 모델 파라미터는 그대로 두고 입력 텍스트를 바꾼다.

### 2-2. 모델에게 주는 정보 전체

Lewis 외(2020)의 RAG 는 입력에 검색 문서를 더한다. OpenAI 의 함수 호출 글(2023)은 모델이 외부 함수의 인자를 JSON 으로 내는 기능을 소개한다. 함수의 실행 결과를 다시 입력에 넣으면 도구 출력도 컨텍스트가 된다. 뒤 문장은 이 글의 정리다. Anthropic 의 MCP 발표(2024)는 데이터 시스템과의 연결을 표준으로 묶는다.

Willison 의 2025년 6월 글이 옮긴 Lutke 의 문장은 "I really like the term “context engineering” over prompt engineering." 이다. Anthropic 의 2025년 9월 글도 "In contrast to the discrete task of writing a prompt, context engineering is iterative" 라고 쓴다. 이 대비는 원문에 있다. 검색 품질 쪽 기법은 [RAG 검색 품질 개선 기법](/building-with-ai/rag-advanced-retrieval/), 프로토콜 구조는 [MCP 프로토콜과 아키텍처](/building-with-ai/mcp-01-protocol-architecture/)에 정리돼 있다.

### 2-3. 모델을 둘러싼 실행 환경

Yao 외(2022)의 ReAct 는 추론과 행동을 번갈아 내는 반복 구조다. Anthropic 의 2024년 12월 글은 에이전트를 "LLMs using tools based on environmental feedback in a loop" 로 요약한다. Anthropic 의 2025년 11월 글은 Claude Agent SDK 를 에이전트 하네스라고 부른다. Anthropic 의 2026년 1월 글은 하네스를 모델이 에이전트로 동작하게 하는 시스템으로 정의한다. Anthropic 의 2026년 4월 글은 "the loop that calls Claude and routes Claude's tool calls to the relevant infrastructure" 로 정의한다. ReAct 의 반복 구조와 하네스를 잇는 것은 이 글의 정리다.

OpenAI 의 2026년 2월 글은 하네스 엔지니어링을 제목에 쓰지만 본문에서 정의하지 않는다. 본문에 나오는 harness 는 에이전트가 만든 산출물 목록의 "Evaluation harnesses" 한 곳이다. Osmani 는 2026년 6월 글에서 루프 엔지니어링이 하네스의 "one floor above" 에 있다고 쓴다. 운영 설계는 [멀티에이전트 아키텍처 운영 설계](/building-with-ai/ma-01-multiagent-architecture-map/)에서 다뤘다.

### 2-4. 이 흐름과 맞지 않는 근거

세 묶음은 시간 순서로 나뉘지 않는다. RAG 논문과 few-shot 논문은 같은 2020년 5월에, 반복 구조인 ReAct 는 2022년에 나왔다. 검색 문서를 입력에 넣는 방식과 반복 구조는 컨텍스트 엔지니어링, 하네스 엔지니어링이라는 이름보다 먼저 나왔다. 이 순서 비교는 이 글의 정리다.

용어를 쓴 당사자도 확정적으로 말하지 않는다. Hashimoto 는 2026년 2월 글에서 업계가 받아들인 용어가 있는지 모르겠다고 적고 하네스 엔지니어링이라는 말을 쓴다. Chase 외의 2026년 11월 글은 "Prompt engineering and context engineering will disappear, but goal engineering will remain." 이라고 쓴다. 이 문장은 저자의 전망이다. Anthropic 의 2024년 12월 글은 가장 단순한 해법을 찾고 필요할 때만 복잡도를 올리라고 권한다. Anthropic 의 2026년 4월 글은 하네스에 담긴 가정이 모델이 좋아지면 낡는다고 적는다.

## 3. 통계적 배경: 조건부 분포로 본 세 기법

LLM 은 입력 $$x$$ 가 주어졌을 때 출력 $$y$$ 의 조건부 분포 $$p_\theta(y\mid x)$$ 에서 표본을 뽑는다. $$\theta$$ 는 모델 파라미터다. 범주형 분포와 소프트맥스는 [확률분포와 AI 모델 출력](/questions/st-01-probability-distributions-model-outputs/)에 정리돼 있다. few-shot 과 chain-of-thought 는 $$\theta$$ 를 고정하고 조건을 바꾼다. Lewis 외(2020)의 RAG 는 조건을 바꾸면서 검색기와 생성기를 함께 학습한다. 학습이 끝난 뒤 답을 생성할 때는 $$\theta$$ 가 고정된다.

few-shot 은 조건에 시연 집합 $$D$$ 를 더한다.

$$
p_\theta(y\mid x)\ \rightarrow\ p_\theta(y\mid D,x),\qquad D=\{(x_1,y_1),\dots,(x_k,y_k)\}
$$

Brown 외(2020)는 이 과정을 "without any gradient updates or fine-tuning" 으로 적는다.

chain-of-thought 는 출력 앞에 중간 추론 $$r$$ 을 생성하게 한다. 시연도 추론이 든 집합 $$D_r$$ 로 바뀐다. 이 글은 $$r$$ 을 잠재 변수로 놓고, 추론을 거쳐 낸 답의 분포를 $$q_\theta$$ 로 적는다. Wei 외(2022)에는 이 식이 없다.

$$
q_\theta(y\mid D_r,x)=\sum_{r}p_\theta(r\mid D_r,x)\,p_\theta(y\mid r,D_r,x),\qquad D_r=\{(x_1,r_1,y_1),\dots,(x_k,r_k,y_k)\}
$$

$$q_\theta$$ 는 추론 없이 바로 답하는 분포 $$p_\theta(y\mid D,x)$$ 와 일반적으로 다르다. 실제 생성은 합을 계산하지 않고 $$r$$ 하나를 뽑은 뒤 $$p_\theta(y\mid r,D_r,x)$$ 에서 답을 낸다. 뽑힌 $$r$$ 이 틀리면 답의 분포도 그 조건을 따른다.

RAG 는 검색 문서 $$z$$ 를 조건에 더한다. Lewis 외(2020)는 검색 문서를 잠재 변수로 두고 상위 $$K$$ 개로 주변화한다. 아래는 Lewis 외의 두 모델 중 출력 전체에 같은 문서를 쓰는 RAG-Sequence 의 식이다. $$p_\eta$$ 는 검색기다.

$$
p(y\mid x)\approx\sum_{z\in\text{top-}K}p_\eta(z\mid x)\,p_\theta(y\mid x,z)
$$

예를 들어 검색 문서가 둘이고 $$p_\eta(z_1\mid x)=0.7$$, $$p_\eta(z_2\mid x)=0.3$$, 정답 확률이 각각 0.9, 0.2 라고 가정하자. 정답 확률은 $$0.7\times0.9+0.3\times0.2=0.69$$ 다. 이 식에서는 검색기 분포가 문서별 정답 확률의 가중치가 된다. 검색 문서 여러 개를 한 입력에 이어 붙이는 구성에는 이 가중합이 그대로 적용되지 않는다.

이 관점에서 컨텍스트 엔지니어링은 조건에 넣을 항을 고르는 일이다. 이것은 이 글의 해석이다. Anthropic 의 2025년 9월 글은 목표를 "the smallest set of high-signal tokens that maximize the likelihood of your desired outcome" 로 적는다.

## 4. 2025~2026년 공식 글의 주제와 수치

Anthropic Engineering 목록 페이지에 표시된 2026년 글은 14편이다. 제목에 eval 또는 evaluation 이 들어간 글은 5편이고, 이 가운데 1편은 채용 시험 설계를 다룬다. AI 모델이나 에이전트의 평가를 다룬 글은 4편이다. 한 회사 블로그의 제목을 센 값이므로 분야 전체의 비중으로 읽을 수 없다. 표 3의 수치는 모두 글을 낸 회사의 자체 발표다.

표 3. 주제별 공식 글 (수치는 제조사 발표)

| 주제 | 출처 | 내용 |
|---|---|---|
| 평가 | [Anthropic 2026-01-09](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) | 에이전트 평가는 하네스와 모델을 함께 평가한다. 실제 실패에서 뽑은 과제 20~50개로 시작 |
| 하네스 설계 | [OpenAI 2026-02-11](https://openai.com/index/harness-engineering/) | 사내 베타 제품을 5개월 개발. 수작업 코드 0줄, 엔지니어 3명이 풀 리퀘스트 약 1,500건 병합 |
| 하네스 비용 | [Anthropic 2026-03-24](https://www.anthropic.com/engineering/harness-design-long-running-apps) | 단독 실행 20분, 9달러. 계획, 생성, 평가 3개 에이전트 하네스 6시간, 200달러 |
| 멀티에이전트 비용 | [Anthropic 2025-06-13](https://www.anthropic.com/engineering/multi-agent-research-system) | 토큰 사용이 채팅 대비 에이전트 약 4배, 멀티에이전트 약 15배 |
| 권한 | [Anthropic 2026-03-25](https://www.anthropic.com/engineering/claude-code-auto-mode) | 사용자가 권한 요청의 93% 를 승인. 분류기 대체 시 미탐률 17%(실제 과잉 행동 52건), 오탐률 0.4%(실제 도구 호출 1만 건) |
| 목표 | [LangChain 2026-11-16](https://www.langchain.com/blog/from-tasks-to-goals) | 에이전트에 과제 대신 목표를 주는 쪽으로 옮겨 간다 |
| 목표 완료 판정 | [OpenAI Cookbook](https://developers.openai.com/cookbook/examples/codex/using_goals_in_codex)(날짜 표기 없음) | 파일, 테스트, 로그 같은 증거와 대조한 뒤에만 완료로 처리한다 |

하네스 비용 행의 9달러와 200달러는 같은 과제를 단독 실행과 하네스로 돌린 값이고, 원문은 "over 20x more expensive" 라고 적는다. 멀티에이전트 비용 행의 배수는 다른 글의 토큰 사용량이므로 하네스 비용 행의 금액과 비교할 수 없다. 평가 방법은 [AI 에이전트 평가와 관측성](/building-with-ai/agent-05-eval-observability/), 권한 설계는 [AI 에이전트 보안 위협과 권한 설계](/building-with-ai/agent-08-security/)에 이어진다.

## 5. 용어가 바뀌어도 남는 것 (이 글의 정리)

연도와 용어가 달라도 반복되는 항목은 넷이다.

- 평가: Husain(2024)은 실패한 제품의 공통 원인으로 평가 체계의 부재를 든다. Anthropic 의 2026년 1월 글은 같은 주제를 에이전트로 옮겨 채점기를 코드, 모델, 사람 세 종류로 나눈다.
- 근거 자료 관리: Lewis 외(2020)는 지식 갱신과 출처 제시를 RAG 의 동기로 든다. OpenAI 의 2026년 2월 글은 저장소 안 문서 폴더를 기록의 정본으로 둔다.
- 권한과 확인: OpenAI 의 2023년 6월 글은 도구 출력이 모델에 의도하지 않은 행동을 시킬 수 있다고 경고하고 실제 영향이 있는 행동 앞에 사용자 확인을 권한다. Anthropic 의 2026년 3월 25일 자동 모드 글은 그 확인을 분류기로 대체한 결과를 미탐률과 함께 공개한다. Anthropic 의 자동 모드 글은 사람이 모든 행동을 꼼꼼히 승인하던 경우와 비교하면 후퇴일 수 있다고 적는다.
- 완료의 검증: Anthropic 의 2026년 3월 24일 하네스 설계 글은 에이전트가 자기 작업을 채점하면 점수가 후해진다고 적는다. OpenAI Cookbook 은 모델이 끝났다고 믿는다는 이유로 목표를 완료 처리하지 말라고 적는다. Chase 외(2026)는 사람의 검토가 시간이 들지만 가치가 크다고 쓴다.

## 6. AI와 사람의 역할

이 글의 자료 검색, 원문 구절 추출, 날짜 대조, 3절의 산술은 AI 에이전트가 했다. 논문 3편(Lewis 외, Liu 외, Wei 외)은 PDF 본문에서, 나머지는 웹 페이지에서 구절을 뽑아 원문과 글자 단위로 대조했다. X 게시물 원문은 열리지 않아 Willison 과 Osmani 의 글에 옮겨진 인용으로만 실었다. 세 묶음 구분이 타당한지, 표에서 뺀 용어를 다시 넣을지는 사람이 원문을 열어 판단해야 한다.

## 참고 자료

- Lewis, P. 외 (2020). Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks. https://arxiv.org/abs/2005.11401
- Brown, T. B. 외 (2020). Language Models are Few-Shot Learners. https://arxiv.org/abs/2005.14165
- Liu, P. 외 (2021). Pre-train, Prompt, and Predict. https://arxiv.org/abs/2107.13586
- Wei, J. 외 (2022). Chain-of-Thought Prompting Elicits Reasoning in Large Language Models. https://arxiv.org/abs/2201.11903
- Yao, S. 외 (2022). ReAct: Synergizing Reasoning and Acting in Language Models. https://arxiv.org/abs/2210.03629
- White, J. 외 (2023). A Prompt Pattern Catalog to Enhance Prompt Engineering with ChatGPT. https://arxiv.org/abs/2302.11382
- OpenAI (2023-06-13). Function calling and other API updates. https://openai.com/index/function-calling-and-other-api-updates/
- Weng, L. (2023-06-23). LLM Powered Autonomous Agents. https://lilianweng.github.io/posts/2023-06-23-agent/
- Wu, Q. 외 (2023). AutoGen: Enabling Next-Gen LLM Applications via Multi-Agent Conversation. https://arxiv.org/abs/2308.08155
- Ovadia, O. 외 (2023). Fine-Tuning or Retrieval? Comparing Knowledge Injection in LLMs. https://arxiv.org/abs/2312.05934
- Ng, A. (2024-03-20). The Batch 241호 서신. https://www.deeplearning.ai/the-batch/issue-241/
- Husain, H. (2024-03-29). Your AI Product Needs Evals. https://hamel.dev/blog/posts/evals/
- Anthropic (2024-11-25). Introducing the Model Context Protocol. https://www.anthropic.com/news/model-context-protocol
- Anthropic (2024-12-19). Building effective agents. https://www.anthropic.com/engineering/building-effective-agents
- Willison, S. (2025-03-19). Not all AI-assisted programming is vibe coding. https://simonwillison.net/2025/Mar/19/vibe-coding/
- Google (2025-04-09). Announcing the Agent2Agent Protocol (A2A). https://developers.googleblog.com/en/a2a-a-new-era-of-agent-interoperability/
- Anthropic (2025-06-13). How we built our multi-agent research system. https://www.anthropic.com/engineering/multi-agent-research-system
- Willison, S. (2025-06-27). Context engineering. https://simonwillison.net/2025/Jun/27/context-engineering/
- Hong, K., Troynikov, A., Huber, J. (2025-07-14). Context Rot. https://www.trychroma.com/research/context-rot
- Anthropic (2025-09-29). Effective context engineering for AI agents. https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- Anthropic (2025-10-16). Equipping agents for the real world with Agent Skills. https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills
- Claude Code 문서. Subagents. https://code.claude.com/docs/en/sub-agents
- Anthropic (2025-11-26). Effective harnesses for long-running agents. https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents
- Anthropic (2026-01-09). Demystifying evals for AI agents. https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents
- Hashimoto, M. (2026-02-05). My AI Adoption Journey. https://mitchellh.com/writing/my-ai-adoption-journey
- OpenAI (2026-02-11). Harness engineering: leveraging Codex in an agent-first world. https://openai.com/index/harness-engineering/
- Anthropic (2026-03-24). Harness design for long-running application development. https://www.anthropic.com/engineering/harness-design-long-running-apps
- Anthropic (2026-03-25). How we built Claude Code auto mode. https://www.anthropic.com/engineering/claude-code-auto-mode
- Anthropic (2026-04-08). Scaling Managed Agents: Decoupling the brain from the hands. https://www.anthropic.com/engineering/managed-agents
- Osmani, A. (2026-06-07). Loop Engineering. https://addyosmani.com/blog/loop-engineering/
- Chase, H., Garimella, M., Gupta, A. (2026-11-14). Goal Engineering: How to Design Goals. https://www.langchain.com/blog/goal-engineering
- Chase, H. (2026-11-16). From tasks to goals. https://www.langchain.com/blog/from-tasks-to-goals
- OpenAI Cookbook. Using Goals in Codex. https://developers.openai.com/cookbook/examples/codex/using_goals_in_codex
- Anthropic Engineering 글 목록. https://www.anthropic.com/engineering
