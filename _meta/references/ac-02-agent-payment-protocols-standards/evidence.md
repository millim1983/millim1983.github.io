# ac-02-agent-payment-protocols-standards 근거 메모

- 작성일 2026-12-23. 아래 URL 은 모두 2026-12-23 에 열람했다.
- 「원문」 칸의 큰따옴표 안은 원문 문자열 그대로다. 굵게 표시용 별표(`**`)만 뺐다.
- 검증 방식: WebFetch 로 열람한 뒤, 본문에 큰따옴표로 옮긴 문자열은 원문 파일을 내려받아 grep 으로 대조했다(ACP RFC 2종, x402 v2 명세, Verifiable Intent README, Visa TAP README, Web Bot Auth 초안 txt, AP2 보안·명세·Payment Mandate 페이지, mpp.dev/protocol).

## 1. MCP

| 본문 주장 | 원문 | URL |
|---|---|---|
| 최신 개정판 2026-07-28, JSON-RPC 2.0 | schema 경로 `schema/2026-07-28/schema.ts`, "The protocol uses JSON-RPC 2.0 messages" | https://modelcontextprotocol.io/specification/latest |
| 기능 목록 Resources, Prompts, Tools, Elicitation (결제 항목 없음) | Features 절 목록 | 위와 같음 |
| 직전 개정판 2025-11-25, initialize 절차와 Mcp-Session-Id 제거, 요청마다 버전·능력 포함, server/discover 추가 | "Remove protocol-level sessions and the `Mcp-Session-Id` header", "Make MCP stateless: remove the `initialize`/`notifications/initialized` handshake", "Add `server/discover`" | https://modelcontextprotocol.io/specification/2026-07-28/changelog |
| 인가는 선택 사항, OAuth 2.1 초안(draft-ietf-oauth-v2-1-13) 기반 | "Authorization is OPTIONAL for MCP implementations." | https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization |
| resource 매개변수(RFC 8707) 필수, 서버는 자기 앞으로 발급된 접근 토큰인지 검증 | "MCP clients MUST implement Resource Indicators for OAuth 2.0", "MCP servers MUST validate that access tokens were issued specifically for them as the intended audience" | 위와 같음 |
| 다른 접근 토큰 수용·전달 금지 | "MCP servers MUST NOT accept or transit any other tokens." | 위와 같음 |
| 도구 호출 전 사용자 동의 | "Hosts must obtain explicit user consent before invoking any tool" | https://modelcontextprotocol.io/specification/latest |
| 도구 설명은 신뢰하지 않음 | "descriptions of tool behavior such as annotations should be considered untrusted, unless obtained from a trusted server." | 위와 같음 |
| 프로토콜 수준에서 강제 못 함 | "While MCP itself cannot enforce these security principles at the protocol level" | 위와 같음 |
| 문서 페이지 머리가 llms.txt 주소를 안내 | "Fetch the complete documentation index at: https://modelcontextprotocol.io/llms.txt" | 위와 같음 |

## 2. A2A

| 본문 주장 | 원문 | URL |
|---|---|---|
| 최신 배포판 1.0.0, 바인딩 JSON-RPC, gRPC, HTTP+JSON/REST | "Latest Released Version" 1.0.0, 9~11절 | https://a2a-protocol.org/latest/specification/ |
| Agent Card 위치 | "https://{server_domain}/.well-known/agent-card.json" | 위와 같음 (8.2절) |
| Agent Card 서명은 JCS(RFC 8785) 정규화 뒤 JWS(RFC 7515) | 8.4.1, 8.4.2절 | 위와 같음 |
| 작업 상태 TASK_STATE_AUTH_REQUIRED, 자격 증명은 대역 밖 전달이 기본 | 4.1.3절, 7.6.1절 "via an out-of-band means" | 위와 같음 |
| 1.0 은 첫 안정 판, 지원 조직 150곳 초과(2026-04-09 리눅스 재단 발표) | "release of version 1.0, its first stable specification", "more than 150 organizations supporting the standard" | https://www.linuxfoundation.org/press/a2a-protocol-surpasses-150-organizations-lands-in-major-cloud-platforms-and-sees-enterprise-production-use-in-first-year |
| 2026-08-17 AAIF 소속 프로젝트로 편입, AAIF 는 리눅스 재단 산하 | "Agent2Agent (A2A), the open standard for inter-agent communication, is joining the Agentic AI Foundation (AAIF) as a hosted project." | https://aaif.io/blog/a2a-joins-aaif |
| MCP 도 AAIF 프로젝트 | 같은 글의 프로젝트 목록(AGENTS.md, goose, MCP, agentgateway, A2A) | 위와 같음 |

## 3. ACP

| 본문 주장·표 셀 | 원문 | URL |
|---|---|---|
| OpenAI 와 Stripe 가 유지, beta | "The specification is maintained by OpenAI and Stripe and is currently in `beta`." | https://github.com/agentic-commerce-protocol/agentic-commerce-protocol |
| 명세 판(날짜 디렉터리) 2025-09-29, 2025-12-12, 2026-01-16, 2026-01-30, 2026-04-17. Apache 2.0 | spec/ 디렉터리 목록, "Licensed under the Apache 2.0 License." | 위와 같음 |
| 판매자가 merchant of record, REST 와 MCP 지원, Stripe SPT 가 첫 호환 PSP | "businesses maintain their customer relationships as the merchant of record", "REST and MCP compatible", "Stripe is the first compatible PSP with its Shared Payment Token" | https://www.agenticcommerce.dev/ |
| 위임 결제 RFC 버전 2025-09-29, Draft | "Version:** 2025-09-29" | https://raw.githubusercontent.com/agentic-commerce-protocol/agentic-commerce-protocol/main/rfcs/rfc.delegate_payment.md |
| Allowance 필드 reason, max_amount, currency, checkout_session_id, merchant_id, expires_at | 3절 목록. "`reason`: MUST be `one_time`" | 위와 같음 |
| 위임 결제 토큰은 Allowance 안에서만, 만료 시각 이후 무효 | "The returned token MUST ONLY be usable within the provided Allowance (reason, max_amount, currency, expiry).", "The token MUST become invalid at or after `allowance.expires_at`." | 위와 같음 (2.5절) |
| Idempotency-Key 필수, 같은 키 다른 본문은 422 idempotency_conflict | "Clients MUST include an `Idempotency-Key` header", 5절 표 | 위와 같음 |
| Timestamp 표기가 절마다 다름 | 2.2절 "Client MUST include `Timestamp` (RFC 3339)", 2.3절 "`Timestamp: <RFC3339>` (RECOMMENDED)", 6절 "`Timestamp` SHOULD be required and checked within an acceptable clock-skew window." | 위와 같음 |
| 위험 신호 type 은 card_testing | "`type`: MUST be `card_testing`" | 위와 같음 |
| 주문 RFC 버전 2026-01-16, 재전송 시 부작용 재실행 금지, TLS 1.3 | "Version:** 2026-01-16", "Servers MUST NOT re-execute side effects (e.g., payment capture, inventory reservation) on replay.", "TLS 1.3 MUST be used." | https://raw.githubusercontent.com/agentic-commerce-protocol/agentic-commerce-protocol/main/rfcs/rfc.agentic_checkout.md |
| 주문 RFC 의 Signature, Timestamp 는 SHOULD 검증 | "`Signature` over canonical JSON and `Timestamp` SHOULD be verified with a bounded clock-skew window." | 위와 같음 (7절) |
| SPT 사용 한도 currency, max_amount, expires_at. resolve 는 1회 | `usage_limits[currency]`, `usage_limits[max_amount]`, `usage_limits[expires_at]`, "You can only resolve an SPT one time." | https://docs.stripe.com/agentic-commerce/concepts/shared-payment-tokens |
| SPT 가 카드망 프로그램 토큰을 쓸 수 있음 | "Stripe might use tokens issued through network programs such as Mastercard's Agent Pay, Visa's Intelligent Commerce, and American Express ACE Kit on your behalf." | 위와 같음 |

## 4. UCP

| 본문 주장·표 셀 | 원문 | URL |
|---|---|---|
| 공동 개발사 목록(일부): Google, Shopify, Walmart, Stripe 등 | "Co-developed by industry leaders" 아래 목록 | https://ucp.dev/ |
| 출시일 표기 없음 | 페이지에 날짜 없음, "Copyright 2026 UCP Authors" | 위와 같음 |
| 명세 판 2026-08-25, 판매자 프로필 /.well-known/ucp | 예시 `"version": "2026-08-25"` | https://ucp.dev/latest/specification/overview/ |
| 전송 REST, MCP, A2A, Embedded. 서명 RFC 9421, 키는 프로필 keys (JWK Set) | 명세 개요 | 위와 같음 |
| AP2 위임장 확장 이름, 판매자 승인 서명(detached JWS), 협상 뒤 무보호 흐름 복귀 금지 | `dev.ucp.common.payment.ap2_mandate`, "Neither party may revert to a standard (unprotected) checkout flow." | https://ucp.dev/latest/specification/payment/extensions/ap2-mandates/ |
| 오류 코드 mandate_expired, mandate_scope_mismatch | 오류 코드 목록 | 위와 같음 |
| 라이선스 | 확인하지 못함 | |

## 5. AP2

| 본문 주장·표 셀 | 원문 | URL |
|---|---|---|
| 2025-09-17 발표, 참여 조직 60곳 초과 | "more than 60 organizations" | https://cloud.google.com/blog/products/ai-machine-learning/announcing-agents-to-payments-ap2-protocol |
| A2A, MCP 의 확장으로 사용 가능 | "The protocol can be used as an extension of the Agent2Agent (A2A) protocol and Model Context Protocol (MCP)." | 위와 같음 |
| 발표 당시 이름은 Intent Mandate, Cart Mandate | 같은 글 | 위와 같음 |
| 2026-04-28 FIDO Alliance 이관, v0.2 에서 Human Not Present 추가 | "Transitioning ownership to the FIDO Alliance ensures AP2 remains platform-agnostic and community-led." | https://blog.google/products-and-platforms/platforms/google-pay/agent-payments-protocol-fido-alliance/ |
| FIDO 작업반 2개, Payments 작업반 의장은 Mastercard, Visa | 2026-04-28 발표문 | https://fidoalliance.org/fido-alliance-to-develop-standards-for-trusted-ai-agent-interactions/ |
| v0.2 역할 5개(Shopping Agent, Credential Provider, Merchant, Merchant Payment Processor, Trusted Surface) | 명세 역할 절. Trusted Surface 는 비에이전트 UI | https://ap2-protocol.org/ap2/specification/ |
| 자율 구매 흐름 단계(5절 본문) | "It then MUST provide both the user-signed open Mandate and the agent-signed closed Mandate to the Verifying Parties", "Shopping Agents MUST NOT present any subsequent open Payment or Checkout Mandates without receiving a rejection receipt from the previous one." | 위와 같음 |
| exp 는 짧게 권고 | "It is RECOMMENDED to set the exp claim" 로 시작하는 문장 | 위와 같음 |
| 형식 SD-JWT, Checkout JWT 는 판매자 서명 | 명세 | 위와 같음 |
| Checkout 제약 2종 | `checkout.allowed_merchants`, `checkout.line_items` | https://ap2-protocol.org/ap2/checkout_mandate/ |
| Payment 제약 8종 | `payment.agent_recurrence`, `payment.allowed_payees`, `payment.allowed_payment_instruments`, `payment.allowed_pisps`, `payment.amount_range`, `payment.budget`, `payment.reference`, `payment.execution_date` | https://ap2-protocol.org/ap2/payment_mandate/ |
| 닫힌 Payment Mandate 의 transaction_id 는 checkout_jwt 해시 | 스키마 표 | 위와 같음 |
| 초기 판은 카드 등 pull 방식, 로드맵에 지갑·실시간 이체·디지털 화폐 | "common \"pull\" payment methods like credit and debit cards" | https://ap2-protocol.org/ |
| 프롬프트 주입 방지 불가 전제 | "AP2 assumes that preventing prompt injection attacks is infeasible. Therefore, all LLMs and Agents MUST be considered potential attackers and are explicitly included in the threat model." | https://ap2-protocol.org/ap2/security_and_privacy_considerations/ |
| 판매자 서명과 제약 검사로 피해 상한 | "The Merchant signature ensures the integrity of the offering.", "constraint enforcement during closed Mandate verification ensures that the worst-case financial and logical impacts are strictly bounded." | 위와 같음 |
| 금액·수취인 제약 검사 | "Constraint evaluation ensures the payment amounts and payees comply with the authorized limits." | 위와 같음 |
| 키 결속 | "Open Mandates MUST contain the Agent's key (via a cnf claim)", "Closed Mandates MUST contain the sd_hash claim to bind them to the presented open Mandate" | 위와 같음 |
| 이중 지출 | "MUST avoid signing multiple, overlapping closed Mandates for the same open Mandate without receiving Receipts rejecting the previously released Mandates." | 위와 같음 |
| 이 페이지에 replay, nonce 단어 없음 | grep 결과 0건 | 위와 같음 |

## 6. Verifiable Intent

| 본문 주장·표 셀 | 원문 | URL |
|---|---|---|
| Draft v0.1, Mastercard 유지 | "Status: Draft (v0.1). Maintained by Mastercard; open to multi-stakeholder contribution." | https://raw.githubusercontent.com/agent-intent/verifiable-intent/main/README.md |
| 3층 구조와 수명: L1 약 1년, L2 약 15분 또는 24시간~30일, L3 약 5분 | README 도식 "Lifetime: ~15 minutes", "Lifetime: 24 hours - 30 days", "Lifetime: ~5 minutes" (원문의 범위 기호는 대시 규칙에 따라 하이픈으로 옮김) | 위와 같음 |
| SD-JWT 사슬, Apache 2.0, AP2·ACP·UCP 연동 매핑 | "SD-JWT delegation chain binding issuer, user, and agent through key confirmation claims", "Integration mappings for AP2, ACP, and UCP" | https://verifiableintent.dev/ |
| 2026-03 Mastercard 와 Google 이 함께 공개 | "an open-source cryptographic framework that adds a tamper-resistant audit trail to intent data" | https://developer.mastercard.com/merchant-cloud/documentation/tutorials-and-guides/agentic-commerce-guide/23/ |
| 2026-04-28 FIDO 에 기여 | FIDO 발표문 | https://fidoalliance.org/fido-alliance-to-develop-standards-for-trusted-ai-agent-interactions/ |
| 제약 유형 개수 | 사이트는 8, README 예제 설명은 5 로 적어 본문에 개수를 쓰지 않음 | |

## 7. x402, MPP

| 본문 주장·표 셀 | 원문 | URL |
|---|---|---|
| x402 v2 명세 2025-12-09 | 버전 이력 "v2.0 / 2025-12-9" | https://raw.githubusercontent.com/x402-foundation/x402/main/specs/x402-specification-v2.md |
| 헤더 PAYMENT-REQUIRED, PAYMENT-SIGNATURE, PAYMENT-RESPONSE. facilitator /verify, /settle. 저장소 이전 | "Our repo (coinbase/x402) is now a development fork." | https://github.com/coinbase/x402 |
| 재전송 방지 | "Each authorization includes a unique 32-byte nonce to prevent replay attacks", "Authorizations have explicit valid time windows to limit their lifetime" | x402 v2 명세 10.1절 |
| 서명 필드 from, to, value, validAfter, validBefore, nonce | exact 스킴 EVM 문서 | https://raw.githubusercontent.com/x402-foundation/x402/main/specs/schemes/exact/scheme_exact_evm.md |
| 스테이블코인 중심, EVM·Solana | "Stablecoin payments are the primary use case.", "supports all EVM-compatible chains, Solana, and more" | https://www.x402.org/ |
| 2026-07-14 x402 Foundation 운영 개시, Coinbase 기여, 회원 40곳(Premier 17, General 18, Associate 5. 17+18+5=40 으로 일치) | "the completed contribution of the x402 protocol by Coinbase" | https://www.linuxfoundation.org/press/linux-foundation-announces-operational-launch-of-x402-foundation-to-standardize-internet-native-payments-for-ai-agents-and-applications |
| General 회원에 KakaoPay, Hecto Financial, Galaxia Moneytree | 같은 발표문 회원 명단 | 위와 같음 |
| MPP 는 Stripe 와 Tempo 공동 작성 | "co-authored by Stripe and Tempo" | https://docs.stripe.com/payments/machine/mpp |
| 카드(SPT) 최소 0.50 USD, 예제 API 버전 2026-07-29.preview | "For card payments through Shared Payment Tokens (SPTs), the minimum amount is 0.50 USD." | 위와 같음 |
| 흐름 402 + WWW-Authenticate: Payment, Authorization, Payment-Receipt. intent charge, session, subscription | mpp.dev/protocol | https://mpp.dev/protocol |
| 1회 사용 | "A payment proof can be used exactly once", "Cryptographic Challenge binding prevents modification, not reuse." | 위와 같음 |
| IETF 초안 draft-httpauth-payment-01, 2026-09-09, 개인 제출, 저자 Tempo Labs 3명·Stripe 2명 | Datatracker "Active Internet-Draft (individual)" | https://datatracker.ietf.org/doc/draft-httpauth-payment/ |

## 8. Web Bot Auth, Visa, Mastercard, llms.txt

| 본문 주장 | 원문 | URL |
|---|---|---|
| IETF webbotauth 작업반, 마일스톤 2026-04-30 IESG 제출 | 작업반 About 페이지 | https://datatracker.ietf.org/wg/webbotauth/about/ |
| 작업반 문서는 draft-ietf-webbotauth-httpsig-protocol-01 (2026-10-29) 1건 | 문서 목록 | https://datatracker.ietf.org/wg/webbotauth/documents/ |
| Standards Track, 저자 Cloudflare, Google. @authority 또는 @target-uri 포함, created, expires, keyid, tag 필수 | "Agents MUST include at least one of the following components", "tag  MUST be web-bot-auth" | https://datatracker.ietf.org/doc/html/draft-ietf-webbotauth-httpsig-protocol-01 |
| expires 는 created 뒤 24시간 이내 권고, nonce 추가 요구 없음 | "RECOMMENDED that expires be no more than 24 hours after", "This document defines no additional nonce requirements." | 위와 같음 |
| 키 디렉터리 /.well-known/http-message-signatures-directory (JWKS) | 초안 | 위와 같음 |
| Visa Trusted Agent Protocol 2025-10-14 발표, Cloudflare 와 개발, 초기 명세는 Visa 망 대상 | 보도자료 | https://investor.visa.com/news/news-details/2025/Visa-Introduces-Trusted-Agent-Protocol-An-Ecosystem-Led-Framework-for-AI-Commerce/default.aspx |
| TAP 서명은 도메인과 작업에 결속, 재전송 방지 | "the signature is bound to your domain and the specific operation being performed", "prevent relays or replays" | https://github.com/visa/trusted-agent-protocol |
| 카드망별 tag: agent-pay-auth(Mastercard), agent-browser-auth, agent-payer-auth(Visa) | Mastercard 개발자 가이드 참조 표 | https://developer.mastercard.com/merchant-cloud/documentation/tutorials-and-guides/agentic-commerce-guide/24/ |
| llms.txt 는 2024-09-03 Jeremy Howard 제안, H1 만 필수 | "A proposal to standardise on using an `/llms.txt` file" | https://llmstxt.org/ |
| IETF AIPREF 작업반 초안 2건(attach-05 2026-08-18, vocab-09 2026-12-14) | 문서 목록 | https://datatracker.ietf.org/wg/aipref/documents/ |

## 9. 국내

| 본문 주장 | 원문 | URL |
|---|---|---|
| 2026-04-01 에이전틱AI 얼라이언스 출범, 기술 분과가 MCP, A2A 등 표준 동향 분석 예정 (언론 보도, 1차 자료 아님) | 디지털데일리 2026-04-01 기사 | https://www.ddaily.co.kr/page/view/2026040116574579357 |
| 2026-08-25 과기정통부 보도자료: ETRI 의 AAIF 가입 | 「에이전틱 AI 글로벌 표준 선점을 위해 에이전트형 인공지능 재단(AAIF)과의 협력 추진」 | https://eiec.kdi.re.kr/policy/materialView.do?num=285769 |

## 10. 확인하지 못해 뺀 주장

- 에이전틱AI 얼라이언스가 공개한 표준 연계 발표자료: 검색에서 찾지 못함. 본문에는 「확인하지 못했다」로 적음.
- Mastercard Agent Pay 공식 소개 페이지와 Verifiable Intent 소개 글(mastercard.com): HTTP 403 으로 열지 못함. Agentic Token 정의, Agent Pay 출시일, Know Your Agent 등록 절차는 뺌.
- developer.mastercard.com 의 Agent Pay 사용 사례 페이지: HTTP 404.
- ap2-protocol.org/specification/ (옛 주소): HTTP 404. v0.1 명세 본문은 열지 못해 v0.1 구조는 발표 글의 이름(Intent Mandate, Cart Mandate)만 적음.
- UCP 출시일(2026년 1월로 알려짐): ucp.dev 에 날짜가 없어 「확인하지 못함」.
- MPP 공개일(2026-03-18 로 검색 요약에 나옴): 원문을 열지 못해 뺌.
- x402 v1 공개 시점, x402 처리 건수(사이트 문구 "processed millions of transactions" 는 기준일이 없어 뺌).
- OpenAI 측 ACP 적용 서비스(Instant Checkout)의 현재 제공 범위: developers.openai.com/commerce 색인 페이지에 내용이 없어 뺌.
- Visa TAP 의 Signature-Input 세부 매개변수와 nonce 처리: 열람한 README 와 개요 페이지에 없음.
- American Express ACE Developer Kit: Mastercard 가이드와 Stripe 문서에 이름만 나와 본문에서 뺌.
- Verifiable Intent 제약 유형 개수(사이트 8, README 5 로 엇갈림).
- 2026년 7월 「3개 플랫폼 33개 취약점」 연구(검색 요약에만 나옴): 원문 미확인으로 뺌.
- 각 프로토콜의 실제 거래량·가맹점 수: 1차 자료 없음.

## 11. 독립 검토 반영으로 추가한 출처 행 (2026-12-23 열람, 원문을 내려받아 문자열 대조)

| 본문 주장·표 셀 | 원문 | URL |
|---|---|---|
| x402 명세 상태 셀: 사이트 FAQ는 production-ready 로 표기 | "Yes, x402 is production-ready and has processed millions of transactions." (처리 건수는 기준일이 없어 본문에 쓰지 않음) | https://www.x402.org/ |
| x402 첫 공개 v0.1 2025-08-29 | 버전 이력 "v0.1 / 2025-8-29 / Initial draft" | https://raw.githubusercontent.com/x402-foundation/x402/main/specs/x402-specification-v2.md |
| x402 명세는 법정화폐 코드도 허용 | "`asset` ... Token contract address or ISO 4217 currency code for fiat" | 위와 같음 |
| x402 는 클라이언트 쪽 예산 관리를 범위 밖으로 둠 | Out of Scope 목록 "Client-side budget management" | 위와 같음 |
| x402 nonce 는 EIP-3009 방식 기준 | 10.1절 "EIP-3009 Nonce: Each authorization includes a unique 32-byte nonce to prevent replay attacks" | 위와 같음 |
| x402 저장소 라이선스 Apache 2.0 | GitHub API `"spdx_id":"Apache-2.0"` | https://github.com/x402-foundation/x402 |
| MPP 결제 방식 11종, Production 4종(Tempo, Stripe, Card, Lightning), Available 7종(EVM, Solana, XRPL, Stellar, Monad, NEAR Intents, RedotPay). 4+7=11 | 표의 Status 열, "Production : used for live payments today." | https://mpp.dev/payment-methods |
| MPP 2026-03-18 발표 | 글 제목 "Introducing the Machine Payments Protocol", 게시일 2026-03-18, "we're launching the Machine Payments Protocol (MPP)" | https://stripe.com/blog/machine-payments-protocol |
| UCP 라이선스 Apache 2.0 | "Copyright 2026 UCP Authors. Licensed under the Apache License, Version 2.0." GitHub API `"spdx_id":"Apache-2.0"` | https://ucp.dev/ |
| UCP 첫 명세 판 2026-01-11, 판 4개(v2026-01-11, v2026-01-23, v2026-04-08, v2026-08-25) | GitHub 배포 기록 tag_name. v2026-01-11 의 배포 시각은 2026-01-23 | https://github.com/Universal-Commerce-Protocol/ucp/releases |
| UCP 소개 글 2026-01-11 | 게시일 "JAN. 11, 2026" | https://developers.googleblog.com/under-the-hood-universal-commerce-protocol-ucp/ |
| UCP 서명은 선택 | "Profiles MAY include public JSON Web Keys used for HTTP Message" 로 시작하는 문장 | https://ucp.dev/latest/specification/overview/ |
| UCP 재전송 방지 수단은 서명 대상의 idempotency-key | 구조도 "Replay Protection: idempotency-key (business layer)", 예제 주석 "Replay protection handled by the signed idempotency-key header" | https://ucp.dev/latest/specification/signatures/ |
| ACP 위임 결제 RFC 2.2절은 Signature 도 MUST | "Client MUST compute a detached signature with its private key, base64url-encode it, and place it in the `Signature` header." | https://raw.githubusercontent.com/agentic-commerce-protocol/agentic-commerce-protocol/main/rfcs/rfc.delegate_payment.md |
| ACP 2026-04-17 OpenAPI 는 Signature, Timestamp 를 선택 항목으로 둠 | 두 헤더 모두 `required: false` | https://raw.githubusercontent.com/agentic-commerce-protocol/agentic-commerce-protocol/main/spec/2026-04-17/openapi/openapi.delegate_payment.yaml |
| ACP 위임 결제 RFC 상태 Draft | "Status: Draft" | 위 RFC |
| AP2 는 주문 프로토콜 안의 보안 기능 | "AP2 operates as a security feature within a Commerce Protocol." | https://ap2-protocol.org/ap2/specification/ |
| AP2 열린 위임장 서명 주체 두 가지 | "open Mandates that are signed by the User or a trust list of Agent Providers" | 위와 같음 |
| 판매자의 제약 평가 | "If open Checkout Mandates are included, verify that the closed Checkout conforms to all of the Constraints by evaluating each Constraint." | 위와 같음 |
| AP2 v0.2 는 결제 수단을 한정하지 않음 | "AP2 is agnostic to the particular payment instrument used." | 위와 같음 |
| AP2 흐름 예시는 비규범, 에이전트가 결제 토큰과 Checkout Mandate 를 판매자에게 보냄, 에이전트 제공사 키 | "All flows below are non-normative examples.", "The Shopping Agent sends this token and the Checkout Mandate to the Merchant.", "The user_sk would be the Agent Provider's key in the Trusted Agent Provider model." | https://ap2-protocol.org/ap2/flows/ |
| 현재 AP2 사이트는 A2A 와 UCP 의 확장으로 소개 | "available as an extension for the open-source Agent2Agent (A2A) protocol and Universal Commerce Protocol" | https://ap2-protocol.org/ |
| AP2 닫힌 Payment Mandate 예시에 nonce, aud | 예시 `"aud": "credential-provider"`, `"nonce": "a8b7c6d5e4f3a2b1c0d9e8f7a6b5c4d3"` | https://ap2-protocol.org/ap2/payment_mandate/ |
| FIDO 에 기여되어 검토 대상, 승인된 표준 아님. Verifiable Intent 는 Google 과 공동 개발 | "drawing from initial contributions from Google (AP2) and Mastercard (Verifiable Intent)", "These contributions will be reviewed and further developed through the FIDO Alliance's collaborative standards process", "co-developed with Google and designed to work with AP2" (WebFetch 로 확인, curl 은 차단됨) | https://fidoalliance.org/fido-alliance-to-develop-standards-for-trusted-ai-agent-interactions/ |
| Verifiable Intent 참조 프로필은 카드, 다른 프로필 정의 가능 | "The claims `pan_last_four`, `scheme`, and `card_id` are defined by the Mastercard reference profile ... Other credential profiles MAY define different required and optional claims" | https://raw.githubusercontent.com/agent-intent/verifiable-intent/main/spec/credential-format.md |
| Verifiable Intent nonce 필수 | "`nonce` / string / REQUIRED / Cryptographically random nonce. Prevents replay attacks." | 위와 같음 |
| 검증자가 이미 본 nonce 인지 확인 | 4.1절 "Verify `nonce` has not been seen before within the credential's validity window." | https://raw.githubusercontent.com/agent-intent/verifiable-intent/main/spec/security-model.md |
| 즉시 구매 2층, 자율 구매 3층 | README "Immediate (2 layers, L1 + L2)", "Autonomous (3 layers)" | https://raw.githubusercontent.com/agent-intent/verifiable-intent/main/README.md |
| Web Bot Auth: Signature-Agent 헤더 필수, 검증자는 그 HTTPS 주소를 조회, well-known 은 특수한 경우 | 5.5절 "A verifier fetches that URL directly and interprets the response as a JWK Set.", 4.5절 "A well-known URL is a special case of the above. ... the domain operator stands behind the key set." | https://datatracker.ietf.org/doc/html/draft-ietf-webbotauth-httpsig-protocol-01 |
| @authority 만 덮은 서명의 재사용 범위 | "a signature covering @authority alone is reusable against that authority for any method, path, and body until it expires." | 위와 같음 |
| A2A Agent Card 서명은 선택 | "MAY be digitally signed using JSON Web Signature (JWS) as defined in RFC 7515" | https://a2a-protocol.org/latest/specification/ |
| A2A 합류 표현 | "is joining the Agentic AI Foundation (AAIF) as a hosted project" (글 게시일 2026-08-17) | https://aaif.io/blog/a2a-joins-aaif |
| llms.txt 현재 v2.1 | 페이지 표기 v2.1 (WebFetch 요약으로 확인) | https://llmstxt.org/ |
| 2026-04-01 과기정통부 보도자료, 기술 분과 서술 | 첨부 hwpx: 보도 시점 2026.4.1.(수) 14:00. "MCP), 대리인 간 연동(Agent to Agent, A2A) 등 능동형 인공지능(에이전틱 AI) 간 상호운용성 확보를 위한 기술 표준과 통신 규약(프로토콜)이 빠르게 진화하는 상황에서 국내외 기술 동향을 분석하고" | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156752328 |

### 검토 반영 뒤 달라진 점
- 국내 동향의 디지털데일리 링크는 과기정통부 보도자료로 교체했다(9절의 디지털데일리 행은 더 쓰지 않음).
- 본문에서 뺀 것: MCP 인가 문단, Verifiable Intent 층별 수명, Intent/Cart Mandate 이름, UCP mandate_scope_mismatch, AIPREF 문장, MPP 초안의 개인 제출 서술 문장(표 셀에는 남음).
- Mastercard 가이드 23쪽의 "OpenAI discontinued ChatGPT Instant Checkout in March 2026." 은 문자열을 확인했으나 OpenAI 공식 발표를 확인하지 못했고 분량 한도 때문에 본문에 넣지 않았다.
- AP2 「공식 예제는 카드와 x402」: 예제 저장소를 직접 열지 않아 표 셀에 넣지 않았다.
- IETF 개인 초안 Delegate SD-JWT 만료 상태, AP2 이슈 268: 열지 않아 넣지 않았다.
