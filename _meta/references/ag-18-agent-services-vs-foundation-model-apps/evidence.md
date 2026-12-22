# evidence: ag-18-agent-services-vs-foundation-model-apps

열람일은 모두 2026-12-23. 「원문」 칸의 큰따옴표는 페이지에 있는 문자열 그대로다. 열람은 WebFetch(페이지를 내려받아 요약 모델이 발췌)로 했으므로, 발행 전 사람이 큰따옴표 문자열을 원문 페이지와 한 번 더 대조한다.

## A. 피클·뮤즈 확인

| ID | 주장 | 출처 URL | 원문·근거 |
|---|---|---|---|
| A1 | 뮤즈는 Meta가 2026-09-08 공개한 개인 AI 에이전트 | https://about.fb.com/ko/news/2026/09/introducing-muse-the-worlds-first-personal-ai-agent-built-for-everyone/ | 게시일 2026년 9월 8일(페이지에 9월 11일도 표시). "Muse(뮤즈)는 질문에 답하는 데 그치지 않고, 실제로 업무를 수행하는 개인 AI 에이전트입니다." |
| A2 | 뮤즈의 기반 모델은 Muse Spark | 위와 같음 | "그 기반이 되는 Meta의 Muse Spark는 이와 같은 실제 환경의 에이전트형 작업을 위해 개발된" |
| A3 | 뮤즈 실행 환경 | 위와 같음 | "Muse는 전용 브라우저를 갖춘 독립적인 보안 컴퓨터인 'Muse Secure VM'에서 구동됩니다." |
| A4 | 뮤즈 메모리·권한·승인 | 위와 같음 | "Muse는 사용자에게 중요한 정보를 기억하며, 사용자는 Muse가 학습한 특정 정보를 언제든지 "잊도록" 요청할 수 있습니다." / "사용자는 Muse와 연결할 앱과 허용할 접근 범위를 직접 선택할 수 있습니다." / "Muse는 이메일 전송이나 구매와 같은 민감한 작업을 수행하기 전에 사용자에게 확인을 요청합니다." |
| A5 | 뮤즈 요금 | 위와 같음 | "대부분의 기능은 무료로 제공되며, 더 많은 기능을 이용하려는 사용자를 위한 구독 요금제도 예정되어 있습니다." |
| A6 | 뮤즈 한국 출시 2026-12-10, 무료 기본 기능 + 유료 구독(가격 표기 없음), 국내 파트너 9곳 | https://about.fb.com/ko/news/2026/12/meta-muse-launch-in-korea/ | 게시일 2026년 12월 10일. "iOS 및 안드로이드 모바일 앱과 muse.ai 웹사이트에서 이용할 수 있습니다". 파트너: 11번가, 마이리얼트립, 무신사/29CM, 쏘카, 요기요, 지니뮤직, CJ온스타일, CJ올리브영, G마켓. 기반 모델·이용자 수 언급 없음 |
| A7 | 피클은 Y Combinator 2025년 겨울 배치, 샌프란시스코, 창업자 4명 | https://www.ycombinator.com/companies/pickle-2 | Batch: Winter 2025. Founders: Daniel Park (Founder/CEO), Sanio Jung, Emmett Kim, Hojin Yu. Location: San Francisco. "The personal AI agent network for Asia." 웹사이트 https://www.pickle.com |
| A8 | 피클 한국 베타 2026-10-14, 대표 박채근 | https://zdnet.co.kr/view/?no=20261215150808 | 2026-12-15 게시(12-16 수정). "박채근 피클 대표", "지난 10월 14일 국내 베타 출시" |
| A9 | 피클은 작업 난이도별로 6개 이상 AI 모델을 조합, 모델명 비공개, 외부 모델 공급사와 ZDR 계약 진행 중. 둘 다 대표 발언이 아니라 기사 서술 | 위와 같음 | "작업 난이도별로 6개 이상의 AI 모델을 조합한다", "'제로 데이터 리텐션(ZDR)' 계약을 진행하고 있다". 공급사 이름 없음 |
| A9-2 | 피클 실행 환경: 이용자별 가상 머신 분리, 엔클레이브 기술, 한국용 브라우저 자체 구축, 기억을 이용자별 가상 머신에 저장 (기사 서술과 대표 발언) | 위와 같음 | "이용자별로 가상머신(VM)을 분리하고 내부 직원도 이용자 비밀번호를 열람할 수 없도록 엔클레이브 기술을 적용하고 있다", "브라우저도 직접 바닥부터 구축해 운영하고 있다", "이용자별 가상머신에 기억을 저장한다" |
| A9-3 | 피클은 미국에서 먼저 서비스 (날짜 없음) | 위와 같음 | "미국에서 먼저 서비스를 선보인" |
| A9-4 | 대표 발언: 중급 이하 모델 가격 하락 | 위와 같음 | "중급 혹은 그보다 조금 낮은 수준의 모델 가격은 기하급수적으로 낮아지고 있다" |
| A10 | 피클 MAU: 베타 3주 뒤 10만, 57일째 100만. 집계 주체·방법 기사에 없음 | 위와 같음 | 기사 수치. 대표의 「전체 이용자의 90% 이상이 한국인일 것」은 추정 발언 |
| A11 | 피클 구독제는 내년 상반기 계획, 무료 유지 | 위와 같음 | 인터뷰 내용 |
| A12 | 피클 MAU 100만(2026-12-10), 출시 때 약 4만에서 25배 | https://sierra.ai/blog/pickle-joins-poppy (영문 12-15), https://sierra.ai/kr/blog/pickle-joins-poppy (국문 12-16) | "Pickle, Korea's #1 personal AI agent that's used by more than 1 million people in Korea each month". 검산: 1,000,000 / 40,000 = 25. 10-14 + 57일 = 12-10 (A10과 일치) |
| A13 | 피클 기능·요금(체험 기사) | https://www.ddaily.co.kr/page/view/2026110303331226363 | 2026-11-03 게시. 전화 대행, KTX 예매(최종 결제 승인은 사용자), 정부24 등본 발급(PASS 인증은 사용자 승인). 일일 기본 사용량 새벽 4시 초기화, 절반 초기화권 2,900원, 전체 초기화권 5,800원. 2026-11-03 국내 앱스토어 iPhone 생산성 무료 차트 3위 |
| A14 | pickle.com 본문은 열람 도구에서 제목만 읽힘 | https://pickle.com | 제목 "피클: 나만의 AI 에이전트" 만 확인. 약관·개인정보처리방침 본문 미확인 |

## B. 비교표 셀

| 셀 | 값 | 출처 |
|---|---|---|
| Muse 전 열 | A1~A6 | Meta 뉴스룸 2건 |
| dots 출시·정의 | 2026-09-29, "always-on agents" | https://openai.com/index/introducing-dots/ ("remarkably capable, always-on agents built to handle everything.") |
| dots 모델 | "Powered by GPT‑6 Astra." 11-03 갱신에 "GPT‑6.1 Terra", "can draw on different models for different parts of its work" | 위와 같음 |
| dots 실행 환경 | "their own cloud computer, their own browser, and the apps you've connected." | 위와 같음 |
| dots 승인 | "Dots start with built-in rules for when to act independently and when to ask for approval." / "Custom Rules let you allow specific actions, require approval, or block them." / "Certain sensitive tasks, such as changing a password, always stay with you." | 위와 같음 |
| dots 요금 | "Your first dot is included in your Pro or Business Premium plan at no extra cost." 달러 가격 없음. 12-14 갱신: Plus, Pro, 모든 Business 요금제 | 위와 같음 |
| dots Pro 월 100달러부터 | TechCrunch 2026-10-26 보도 | https://techcrunch.com/2026/10/26/how-openai-turned-its-coding-tools-into-dots-an-always-on-personal-assistant/ |
| Duet 출시 | 2026-10-21 게시, 12-10 research preview 해제 | https://claude.com/resources/articles/claude-duet ("a new app where Claude works as a proactive agent") |
| Duet 모델 | "We designed it around Claude Opus 5.5." | 위와 같음 |
| Duet 실행 환경 | "Claude Duet has a virtual machine with its own browser, so it doesn't require your laptop or phone to be on." | 위와 같음 |
| Duet 메모리 | "Claude Duet carries over your memory, skills, and connected apps from your Claude account." | 위와 같음 |
| Duet 승인 | "Actions are approved by our auto mode classifier." / "A few things are off-limits even with your approval, like trading securities or moving money between accounts." 이메일 전송·구매 전 확인, 단 예약 작업 등에서는 항상 묻지 않음("won't always ask first") | 위와 같음 |
| Duet 요금 | "Claude Duet is included in Pro, Max, Ultra, and Team plans and uses the same usage limits as the rest of Claude." 가격 없음. EEA·영국·스위스 제외 | 위와 같음 |
| Duet 한계 | "We built its core functionality around work, so personal errands, such as booking tickets, aren't quite as strong." | 위와 같음 |
| Gemini 에이전트 정의·게시일 | "a personal, proactive, and powerful way to get things done in one continuous conversation." 게시일은 본문에 없고 페이지 메타데이터 article:published_time 이 2026-12-14T17:00:00+00:00 (독립 검토에서 확인). "you can open the Gemini app and select the Agent tab to try it" | https://blog.google/innovation-and-ai/products/gemini-app/new-gemini-agent/ |
| Gemini 기존 채팅 유지 | "Your individual, focused chats aren't going anywhere." | 위와 같음 |
| Gemini 에이전트 모델 | 표기 없음 (Gemini Live는 "powered by our new Gemini 4 Live model") | 위와 같음 |
| Gemini 에이전트 실행 환경 | "Background web work runs inside dedicated, hardware-isolated virtual machines powered by Google Cloud's Agent Compute" | 위와 같음 |
| dots 도 질문을 받음 (6절 묻기 행) | "You can ask questions, explore ideas, and give feedback along the way" | https://openai.com/index/introducing-dots/ |
| Muse 승인 인용 (2절) | A4 의 셋째 문장 | Meta 뉴스룸 2026-09 |
| Gemini 에이전트 승인·요금·국가 | 메시지 전송·구매는 음성 또는 1탭 승인. 미국·캐나다·호주·한국 대상 사용자 무료. 업체 전화는 미국·캐나다·호주·뉴질랜드, Google Pay 결제는 미국 | 위와 같음 |
| 피클 전 열 | A7~A13 | YC, 지디넷코리아, 디지털데일리, Sierra |

## C. 경과 표

| 날짜 | 사건 | 출처 |
|---|---|---|
| 2024-10-22 | Anthropic computer use 공개 베타. "public beta", "experimental". 초기 사용 기업 "Asana, Canva, Cognition, DoorDash, Replit, and The Browser Company" | https://www.anthropic.com/news/3-5-models-and-computer-use |
| 2025-01-23 | OpenAI Operator. "A research preview of an agent that can use its own browser to perform tasks for you." "Available to Pro users in the U.S." | https://openai.com/index/introducing-operator/ |
| 2025-07-17 | ChatGPT agent. "using its own virtual computer". Operator는 ChatGPT agent로 통합 | https://openai.com/index/introducing-chatgpt-agent/ , Operator 글의 2025-07-17 갱신 |
| 2026-01-12 | Anthropic Cowork research preview. Labs 글(2026-01-13): "which launched as a research preview yesterday to bring Claude's agentic capabilities to desktop." | https://www.anthropic.com/news/introducing-anthropic-labs |
| 2026-05-19 | Google Gemini Spark. "a 24/7 personal AI agent designed to proactively manage tasks", "Gemini Spark runs on Gemini 3.5", "uses the Antigravity harness". 베타는 발표일에 나온 것이 아님: "we're planning to roll it out as a Beta for U.S. Google AI Ultra subscribers next week" | https://blog.google/innovation-and-ai/products/gemini-app/next-evolution-gemini-app/ |
| 2026-09-08 | Meta Muse 미국 | A1 |
| 2026-09-29 | OpenAI dots | B |
| 2026-10-14 | 피클 한국 베타 | A8 |
| 2026-10-21 | Claude Duet | B |
| 2026-12-10 | Muse 한국 | A6 |
| 2026-12-14 | 새 Gemini 에이전트 (게시 메타데이터 기준, UTC) | B |

## D. 관계(고객·경쟁·가격)

| ID | 주장 | 출처 | 원문·근거 |
|---|---|---|---|
| D1 | Anthropic 공동창업자 Jared Kaplan, 2025-06-05 TC Sessions: AI 무대 인터뷰, Windsurf 공급 축소 이유 | https://techcrunch.com/2025/06/05/anthropic-co-founder-on-cutting-access-to-windsurf-it-would-be-odd-for-us-to-sell-claude-to-openai/ | "I think it would be odd for us to be selling Claude to OpenAI." / "quite computing-constrained today" / "lasting partnerships". 조치는 "cut Windsurf's direct access to Anthropic's Claude AI models". 반대 근거: "Kaplan rejected the idea that Anthropic was in competition with companies like Cursor, which is developing its own AI models." 본문에는 실명 없이 직책만 |
| D2 | Cursor 요금 변경과 사과 | https://cursor.com/blog/june-2025-pricing | 2025-07-04 게시. "We moved from request-based pricing to $20 of included usage on Pro." / "API-based pricing is the best way to reflect that." / "We recognize that we didn't handle this pricing rollout well, and we're sorry." / "we will refund any unexpected charges you may have incurred for usage over the past 3 weeks" |
| D3 | Anthropic, Agent SDK 사용 과금 변경 보류 | https://support.claude.com/en/articles/15036540-use-the-claude-agent-sdk-with-your-claude-plan | "We've paused the previously-announced changes to Claude Agent SDK usage." / "Claude Agent SDK, `claude -p`, and third-party app usage still draw from your subscription limits." 보류 공지는 "Update June 15, 2026". 같은 문서 "Update October 7, 2026: Claude Max, Ultra, and Team plans now include monthly API credits", 요금제로 로그인한 사용은 계속 구독 한도 차감 |
| D4 | 보류 전 예고 내용(보도) | https://www.infoworld.com/article/4171274/anthropic-puts-claude-agents-on-a-meter-across-its-subscriptions.html | InfoWorld 2026-05-14. "Beginning June 15", 프로그램 방식 사용을 월 크레딧으로 분리, "API-style rates", Pro 20달러, Max 5x 100달러, Max 20x 200달러. Anthropic 측 발언 인용 없음 |
| D5 | Anthropic S-1 수치(보도) | https://www.fool.com/investing/2026/10/26/5-key-numbers-from-anthropic-s-s-1-filing/ | Motley Fool 2026-10-26. 2026년 3분기 매출의 79%가 상위 5개 고객 밖. 9월 30일까지 9개월 동안 매출 10% 넘는 단일 고객 없음. 매출 대부분이 사용량 기반. 검산: 100 - 79 = 21 |
| D6 | Anthropic S-1 수치(보도) | https://fortune.com/2026/10/26/anthropic-s1-risk-factors-existential-risk-pentagon-dario-amodei/ | Fortune 2026-10-26. 2026년 첫 9개월 상위 5개 고객 약 25%, 상반기에 한 고객이 11%, 상반기 매출의 48%가 Amazon·Google·Microsoft 클라우드 마켓플레이스 경유 |
| D7 | S-1 원문 | https://www.sec.gov/Archives/edgar/data/2130357/000162828026067168/anthropicpbc-sx1.htm | EDGAR 검색 색인에서 2026-10-26 제출 S-1 존재만 확인. 본문은 용량 초과와 접근 거부(403)로 열지 못함. 그래서 D5·D6은 「보도」로 표기 |
| D8 | (본문에서 삭제, 미사용) 마스코트 질문에 대한 답이라 경과 해석에 쓸 수 없음. OpenAI 기업용 제품 책임자 발언 | https://techcrunch.com/2026/10/26/how-openai-turned-its-coding-tools-into-dots-an-always-on-personal-assistant/ | "There's kind of this convergent evolution happening," |
| D9 | 포피(Personal Agent Protocol) | https://sierra.ai/blog/pickle-joins-poppy | "Poppy is an open specification for how personal agents and companies connect." Sierra와 Meta가 2026년 10월 발표, 설계 파트너 100곳 이상, 피클 합류 |

## E. 사용 통계

| ID | 값 | 출처 | 정의 |
|---|---|---|---|
| E1 | 대화 150만 건 표본, 주간 활성 이용자 7억 | https://openai.com/index/how-people-are-using-chatgpt/ | 2025-09-15 게시. OpenAI 경제연구팀과 David Deming, NBER 워킹페이퍼. "1.5 million conversations", "700 million weekly active users of ChatGPT" |
| E2 | Asking 49%, Doing 40%, Expressing 11% | 위와 같음 | 메시지 분류 비율. 합 49 + 40 + 11 = 100. Doing은 글 초안, 계획, 프로그래밍처럼 산출물을 만드는 요청 |
| E3 | 비업무 약 70% | 위와 같음 | "Approximately 70% is non-work." |
| E4 | 피클 MAU | A10, A12 | 회사 발표·대표 인터뷰 수치, 집계 주체 표기 없음 |
| E5 | 앱스토어 순위 | A13 | 순위이며 이용자 수가 아님 |
| E6 | 연구 대상은 개인용 요금제만 | E1 과 같음 | "while the study covers consumer plans only" |
| E7 | 피클 일간 활성 이용자 120만 초과 (날짜·방법 없음) | https://sierra.ai/kr/blog/pickle-joins-poppy | "최근에는 일간 활성 이용자 수(DAU)도 120만 명을 넘어서며 역대 최고치를 기록했다" |

## F. 뺀 주장

- 피클이 쓰는 기반 모델의 이름: 공개 자료 없음
- (검토 반영으로 본문에 실음) 피클 일간 활성 이용자 120만: 월간 100만과 집계 시점·방법을 맞춰 볼 수 없다는 설명과 함께 5절에 적음
- OpenAI 기업용 제품 책임자의 "convergent evolution" 발언: 마스코트 질문의 답이라 삭제. TechCrunch 2026-10-26 기사는 참고 자료에서 뺌
- 「모델 공개 여부가 회사 구분과 겹친다」「의존은 양쪽으로 걸린다」「과금 변경의 결정권은 기반 모델 회사」「외부 실행은 묻기 수요를 대체하지 않는다」「하반기 발표에서 중심이 아니었다」: 근거 범위를 넘어 삭제
- 상위 5개 고객이 에이전트 회사인지: 두 보도에 이름·업종 없음
- 피클 미국판 프리미엄 월 8.99달러: 2차 자료 한 곳뿐이라 뺌
- 피클이 일본에서 지시 없이 전화를 걸었다는 논란과 사과: 검색 요약으로만 접했고 원문을 열지 않아 뺌
- Muse 13일 만에 250만 다운로드: 원문 기사 미열람
- Gemini 앱 9억 명: 무엇을 센 값인지 표기 없어 뺌
- Anthropic 2026년 4월 「구독으로 제3자 도구 사용 불가」 공지: X 게시물 원문 미열람
- 새 Gemini 에이전트와 Gemini Spark의 관계: 열람 페이지에 표기 없음
- S-1의 「고객과 경쟁」 위험 요인 문구: 원문 미열람
- 독립 에이전트 회사가 기반 모델 회사에 내는 API 비용 규모: 공개 자료 없음
