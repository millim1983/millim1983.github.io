---
layout: post
title: "에이전트 커머스 프로토콜 비교 (MCP, A2A, AP2, ACP, UCP, x402, Web Bot Auth)"
subtitle: "도구 연결, 에이전트 간 통신, 주문과 위임 증명, HTTP 402 결제, 에이전트 식별 계층의 공개 명세를 주체, 위임 표현, 서명과 검증, 명세 상태로 맞대어 본다"
categories: [design-architecture]
tags: [agentic-commerce, mcp, a2a, ap2, acp, ucp, x402, web-bot-auth, verifiable-intent, mandate, payment-protocol]
toc: true
mermaid: false
status: published
date: 2026-12-24 15:52:25 +09:00
---

## 0. 이 글의 범위

에이전트 커머스는 AI 에이전트가 사용자를 대신해 상품을 찾고 주문과 결제를 끝내는 거래다. 에이전트가 사이트마다 개별 연동 계약 없이 접속하려면 접속, 주문, 결제 승인, 신원 확인의 규약이 공개되어 있어야 한다. 이 글은 그 규약들을 공개 명세와 공식 발표(열람일 2026-12-23)로 정리한 조사 노트다. 구현해 시험한 결과는 없다.

이 글에서는 프로토콜을 다섯 계층으로 나눠 설명한다(이 글의 정리).

- 도구·데이터 연결: MCP(Model Context Protocol)
- 에이전트 간 통신: A2A(Agent2Agent)
- 주문과 위임 증명: ACP(Agentic Commerce Protocol), UCP(Universal Commerce Protocol), AP2(Agent Payments Protocol), Verifiable Intent
- HTTP 요청 단위 결제: x402, MPP(Machine Payments Protocol)
- 에이전트 식별과 사이트 안내: Web Bot Auth, Visa Trusted Agent Protocol, llms.txt

MCP와 A2A의 구조는 [MCP 프로토콜과 아키텍처](/building-with-ai/mcp-01-protocol-architecture/), [A2A 프로토콜과 MCP 비교](/building-with-ai/agent-06-a2a-protocol/)에서 다뤘다.

## 1. 연결 계층과 에이전트 간 통신 (MCP, A2A)

MCP 명세의 최신 개정판은 2026-07-28이다. 직전 개정판 2025-11-25에 있던 `initialize` 절차와 세션 헤더가 빠졌다. 명세의 기능 목록은 Resources, Prompts, Tools, Elicitation이고 결제 항목은 없다. 3절의 ACP와 UCP는 MCP를 전송 방식의 하나로 쓴다.

A2A 명세의 최신 배포판은 1.0.0이고, 리눅스 재단의 2026년 4월 9일 발표는 이를 첫 안정 판으로 소개한다. 리눅스 재단 산하 AAIF(Agentic AI Foundation)는 2026년 8월 17일 글에서 A2A가 소속 프로젝트로 합류한다고 알렸다. MCP도 같은 재단의 프로젝트다. A2A 명세는 에이전트 소개 문서인 Agent Card를 `/.well-known/agent-card.json`에 두고, JSON 서명 형식인 JWS(RFC 7515)로 서명하는 방식을 정한다(서명은 선택). 멀티에이전트 논문은 [멀티에이전트 연구 동향 2026](/building-with-ai/ma-02-multiagent-research-directions/)에 있다.

Google의 2025년 9월 17일 AP2 발표 글은 AP2를 A2A와 MCP의 확장으로 쓸 수 있다고 적는다. 현재 AP2 사이트는 A2A와 UCP의 확장으로 소개한다. 이 글은 이를 근거로 MCP와 A2A를 전송 계층으로, 결제 승인 구조를 그 위 계층으로 본다.

## 2. 위임장(mandate)과 용어

사용자가 에이전트에게 준 구매 권한을 제3자가 검증할 수 있게 서명한 문서를 이 글에서는 위임장이라 부른다. AP2 v0.2는 위임장을 두 단계로 나눈다.

- 열린 위임장(open mandate): 사용자가 승인한 제약 조건을 담는다.
- 닫힌 위임장(closed mandate): 특정 거래 한 건에 묶인다. 검증자는 항상 닫힌 위임장을 받는다.

AP2와 Verifiable Intent는 위임장을 SD-JWT로 적는다. SD-JWT는 서명된 JSON 토큰(JWT)에서 필요한 항목만 골라 공개하는 형식이다. `cnf` 클레임은 그 문서를 쓸 수 있는 쪽의 공개 키를 담는다. merchant(AP2, ACP)와 business(UCP)는 이 글에서 모두 판매자로 적는다.

## 3. 주문과 위임 증명 계층 비교

AP2 명세는 AP2를 주문 프로토콜 안에서 동작하는 보안 기능으로 설명한다. 표의 ACP와 UCP는 주문 프로토콜이고, AP2와 Verifiable Intent는 그 안에 싣는 권한 증명이다.

| 항목 | ACP | UCP | AP2 | Verifiable Intent |
|---|---|---|---|---|
| 역할 | 주문과 결제 API | 주문 API | 주문 프로토콜 안의 권한 증명 | 권한 증명 형식 |
| 주체 | OpenAI와 Stripe 유지 | 공동 개발사 목록에 Google, Shopify, Walmart, Stripe 등(일부) | Google 공개, 2026-04-28 FIDO Alliance에 기여 | Mastercard 유지, Google과 공동 개발, 2026-04-28 FIDO Alliance에 기여 |
| 공개 시점 | 첫 명세 판 2025-09-29, 최신 판 2026-04-17 | 첫 명세 판 2026-01-11, 최신 판 2026-08-25 | 2025-09-17 발표, v0.2는 2026-04-28 | 2026년 3월(Mastercard 개발자 문서) |
| 위임·권한 표현 | Allowance 객체 | AP2 위임장 확장 `dev.ucp.common.payment.ap2_mandate` | Checkout Mandate와 Payment Mandate(각각 열린·닫힌 단계) | SD-JWT 사슬. 즉시 구매 2층(발급자, 사용자), 자율 구매 3층(에이전트 추가) |
| 결제 수단 | 카드(위임 결제 RFC 범위) | payment handler로 수단을 고르는 구조 | v0.2는 수단을 한정하지 않음 | 참조 프로필은 카드(Mastercard), 다른 프로필 정의 가능 |
| 서명·검증 | Idempotency-Key 필수. Signature와 Timestamp는 위임 결제 RFC 안에서 MUST(2.2절)와 RECOMMENDED(2.3절)가 엇갈림 | RFC 9421 서명(선택), 키는 프로필의 JWK Set | SD-JWT, 판매자 서명 Checkout JWT에 해시로 결속 | SD-JWT, 자율 구매는 `cnf.jwk`로 에이전트 키를 결속 |
| 명세 공개 | GitHub, Apache 2.0 | GitHub, Apache 2.0 | GitHub, Apache 2.0 | GitHub, Apache 2.0 |
| 명세 상태(주체 표기) | beta | 표기 없음 | v0.2, 상태 표기 없음 | Draft v0.1 |

*확인일 2026-12-23. 출처는 글 끝 참고 자료의 각 프로토콜 문서다. JWK Set은 공개 키 묶음 형식이다.*

ACP의 위임 결제 RFC(버전 2025-09-29, 상태 표기 Draft)는 Allowance 객체에 필드 여섯 개를 둔다. `reason`, `max_amount`, `currency`, `checkout_session_id`, `merchant_id`, `expires_at`이다. `reason` 값은 `one_time`만 허용한다. 결제 서비스 사업자는 이 범위 안에서만 쓸 수 있는 위임 결제 토큰을 발급한다. ACP 사이트는 Stripe를 첫 호환 결제 서비스 사업자로 들고, 수단은 Shared Payment Token(SPT)이다.

AP2에서 열린 Payment Mandate의 제약은 Payment Mandate 문서 기준 여덟 종류다. 그중 네 개가 `payment.amount_range`, `payment.budget`, `payment.allowed_payees`, `payment.agent_recurrence`다. 열린 Checkout Mandate의 제약은 `checkout.allowed_merchants`와 `checkout.line_items` 두 종류다.

UCP 확장 문서에 따르면 AP2 확장을 협상한 세션은 위임장 없는 주문 완료 요청을 거부해야 한다.

## 4. AP2 자율 구매의 요청 흐름

AP2 v0.2 명세의 Human Not Present(사용자 부재) 절과 Flows 문서의 예시 흐름(비규범)을 7단계로 옮긴다(단계 구분은 이 글의 정리). 역할은 Shopping Agent(이하 에이전트), Credential Provider, 판매자, Merchant Payment Processor(이하 결제 처리자), Trusted Surface 다섯이다. Trusted Surface는 사용자 동의를 받는 화면이고 에이전트가 아니어야 한다.

1. 에이전트가 열린 Checkout Mandate와 열린 Payment Mandate의 내용을 만들고, 사용자가 Trusted Surface에서 승인하면 서명된다. 서명 키는 사용자 자격 증명의 키이거나 에이전트 제공사의 키다. 열린 위임장에는 에이전트 공개 키가 `cnf` 클레임으로 들어간다.
2. 판매자가 확정된 주문에 서명한 Checkout JWT를 에이전트에게 준다.
3. 에이전트가 닫힌 위임장 두 개를 만들고 에이전트 키로 서명한다. 닫힌 Checkout Mandate는 `checkout_hash`로, 닫힌 Payment Mandate는 `transaction_id`로 Checkout JWT의 해시를 담는다.
4. 에이전트가 열린 Payment Mandate와 닫힌 Payment Mandate를 Credential Provider에게 낸다. Credential Provider는 닫힌 쪽을 열린 쪽의 제약과 대조하고, 통과하면 결제 자격 증명을 내준다.
5. 에이전트가 결제 자격 증명과 Checkout Mandate(열린 것과 닫힌 것)를 판매자에게 보낸다.
6. 판매자가 닫힌 Checkout Mandate의 해시를 자기 Checkout JWT와 맞춰 보고 열린 Checkout Mandate의 제약을 평가한다. 결제 처리자는 결제 자격 증명이 이 주문에 한정됐는지 확인한다.
7. 판매자는 Checkout Receipt를, 결제 처리자는 Payment Receipt를 서명해 돌려준다.

사용자가 자리에 있는 흐름에서는 사용자가 Trusted Surface에서 닫힌 위임장을 바로 승인하고, 에이전트 키 서명은 쓰지 않는다. 승인 지점 설계 일반은 [멀티에이전트 아키텍처 운영 설계](/building-with-ai/ma-01-multiagent-architecture-map/)에서 다뤘다.

## 5. HTTP 요청 단위 결제 계층 비교

x402와 MPP에서는 서버가 상태 코드 402로 결제 조건을 알리고 클라이언트가 결제 증명을 붙여 다시 요청한다. facilitator는 서버 대신 결제 검증과 블록체인 정산을 맡는 서비스다.

| 항목 | x402 | MPP |
|---|---|---|
| 주체 | Coinbase 기여, 2026-07-14 리눅스 재단 x402 Foundation 운영 개시(회원 40곳) | Stripe와 Tempo 공동 작성 |
| 공개 시점 | v0.1 2025-08-29, v2 2025-12-09 | 2026-03-18 발표, IETF 초안 -01은 2026-09-09 |
| 위임·권한 표현 | 지불자가 요청마다 서명한 송금 승인(exact 스킴 기준) | Challenge의 intent(`charge`, `session`, `subscription`) |
| 결제 수단 | 스테이블코인 중심(사이트 표기), 명세는 법정화폐 코드도 허용 | mpp.dev 목록 11종(Tempo, Stripe, Card, Lightning 등) |
| 서명·검증 | `PAYMENT-REQUIRED`, `PAYMENT-SIGNATURE`, `PAYMENT-RESPONSE` 헤더, facilitator의 `/verify`와 `/settle` | `WWW-Authenticate: Payment` Challenge, `Authorization` 헤더, `Payment-Receipt` |
| 명세 공개 | GitHub x402-foundation/x402, Apache 2.0 | IETF 개인 초안 draft-httpauth-payment-01, mpp.dev |
| 명세 상태(주체 표기) | v2. 사이트 FAQ는 production-ready로 표기 | IETF 개인 초안 -01. mpp.dev는 11종 중 4종을 Production으로 표기 |

*확인일 2026-12-23.*

x402 v2 명세는 클라이언트 쪽 예산 관리를 범위 밖으로 적는다. MPP의 IETF 초안에서는 사용자가 에이전트에게 한도를 맡기는 형식을 확인하지 못했다.

## 6. 에이전트 식별과 사이트 안내

자동화 클라이언트의 신원 확인은 인터넷 표준화 기구 IETF의 webbotauth 작업반이 다룬다. 작업반 문서는 draft-ietf-webbotauth-httpsig-protocol-01(2026-10-29, Standards Track) 한 건이고 HTTP Message Signatures(RFC 9421)를 쓴다. 서명 대상에 `@authority` 또는 `@target-uri`를 넣어야 하고, 매개변수 `created`, `expires`, `keyid`, `tag`가 필수다. `tag` 값은 `web-bot-auth`다. 서명한 요청에는 `Signature-Agent` 헤더도 필수다. 검증자는 이 헤더가 가리키는 HTTPS 주소에서 공개 키 묶음(JWKS)을 받는다. 그 주소가 `/.well-known/http-message-signatures-directory`이면 키 묶음이 도메인 운영자의 것임을 함께 나타낸다.

Visa는 2025년 10월 14일 Trusted Agent Protocol을 Cloudflare와 함께 개발했다고 발표했다. RFC 9421 서명으로 에이전트를 확인하고, 에이전트 의도, 소비자 식별 정보, 선택 항목인 결제 정보를 함께 전달하는 구조다. 발표문은 초기 명세가 Visa 망에 적용된다고 적는다. Mastercard 개발자 가이드가 적은 카드망별 `tag` 값은 Mastercard `agent-pay-auth`, Visa `agent-browser-auth`와 `agent-payer-auth`다. 세 값 모두 IETF 초안의 `web-bot-auth`와 달라, 판매자 쪽 검증기는 `tag`별로 처리를 나눠야 한다(이 글의 정리).

사이트가 에이전트에게 주는 안내로는 llms.txt가 있다. 2024년 9월 3일 Jeremy Howard가 낸 제안이고 현재 v2.1이다. `/llms.txt`에 마크다운으로 사이트 요약과 링크 목록을 둔다.

## 7. 보안: 세 가지 위협과 명세의 대책

에이전트 일반의 위협 모형은 [AI 에이전트 보안 위협과 권한 설계](/building-with-ai/agent-08-security/)에서 다뤘다. 여기서는 명세 원문에 적힌 대책만 옮긴다.

프롬프트 주입으로 인한 오주문

- AP2 보안 절은 프롬프트 주입 방지가 불가능하다고 가정하고, 모든 LLM과 에이전트를 잠재 공격자로 위협 모형에 넣는다. 대책은 판매자 서명으로 제시 내용의 무결성을 지키고, 닫힌 위임장 검증 때 제약을 검사해 피해 상한을 묶는 것이다.
- MCP 명세는 호스트가 도구 호출 전에 사용자의 명시적 동의를 받게 한다. 같은 절은 이 원칙을 프로토콜 수준에서 강제할 수 없다고 밝힌다.

위임 범위 초과

- AP2에서 열린 위임장은 `cnf`로 에이전트 키에, 닫힌 위임장은 `sd_hash`로 열린 위임장에 묶인다. 검증자는 닫힌 위임장을 제약과 대조한다. 에이전트는 앞서 낸 닫힌 위임장의 거부 영수증을 받기 전에는 같은 열린 위임장으로 겹치는 닫힌 위임장에 서명하면 안 된다.
- ACP 위임 결제 RFC는 위임 결제 토큰이 Allowance 범위 안에서만 쓰여야 하고 `expires_at` 이후 무효가 되어야 한다고 정한다.

재전송 공격

- ACP 두 RFC는 `Idempotency-Key`를 필수로 둔다. 같은 키에 다른 본문이 오면 422 `idempotency_conflict`를 돌려주고, 같은 요청이 다시 오면 부작용을 재실행하지 않는다. Signature와 Timestamp는 위임 결제 RFC 2.2절이 MUST, 2.3절이 RECOMMENDED로 적어 서로 어긋난다. 2026-04-17 판 OpenAPI 문서는 두 헤더를 선택 항목으로 둔다.
- UCP 서명 문서는 서명 대상에 넣은 `idempotency-key`를 재전송 방지 수단으로 든다.
- Verifiable Intent v0.1은 사용자 층과 에이전트 층 자격 증명에 nonce를 필수로 두고, 검증자가 이미 본 nonce인지 확인하게 한다.
- AP2 보안 절에는 재전송 항목이 없다. Payment Mandate 문서의 닫힌 위임장 예시에는 nonce와 aud가 들어 있다.
- x402 v2 명세 10.1절은 EIP-3009 방식 기준으로 승인마다 32바이트 nonce와 유효 시간 창을 둔다고 적는다.
- mpp.dev는 결제 증명을 한 번만 쓸 수 있어야 하고, Challenge 결속은 변조만 막을 뿐 재사용은 막지 못한다고 적는다.
- Web Bot Auth 초안은 `expires`를 `created` 뒤 24시간 이내로 권고하고 nonce는 추가로 요구하지 않는다. 같은 초안은 `@authority`만 덮은 서명이 만료 전까지 그 사이트의 어떤 메서드, 경로, 본문에도 다시 쓰일 수 있다고 적는다.

## 8. 국내 동향

과학기술정보통신부는 2026년 4월 1일 [보도자료](https://www.korea.kr/briefing/pressReleaseView.do?newsId=156752328)에서 에이전틱 AI 얼라이언스 출범을 알렸다. 기술 분과는 MCP, A2A 같은 표준과 프로토콜이 빠르게 바뀌는 상황에서 국내외 기술 동향을 분석할 예정이다. 같은 부처는 2026년 8월 25일 ETRI가 AAIF에 가입했다고 밝혔다. x402 Foundation 회원 명단에는 일반 회원으로 KakaoPay, Hecto Financial, Galaxia Moneytree가 있다.

## 9. 이 글의 정리

- AP2, Verifiable Intent, UCP의 AP2 확장은 SD-JWT 서명 사슬을 쓰고, ACP는 결제 서비스 사업자가 지키는 Allowance 객체를 쓴다.
- MCP와 A2A(AAIF), x402(x402 Foundation)는 모두 리눅스 재단 산하다. AP2와 Verifiable Intent는 2026년 4월 인증 표준 단체 FIDO Alliance에 기여되어 Payments 작업반의 검토 대상이 됐고, 승인된 FIDO 표준은 아니다. Web Bot Auth는 IETF 작업반 초안, MPP는 IETF 개인 초안, llms.txt는 개인 제안이다.
- 3절과 5절 표에서 주체가 명세를 beta, Draft, 개인 초안으로 적은 것이 셋이다(ACP, Verifiable Intent, MPP). 연동 설계에서는 명세 판 날짜를 고정하고 변경을 추적해야 한다.

## 10. AI와 사람의 역할

이 글의 자료 조사는 AI 에이전트가 맡았다. 에이전트는 공식 명세와 발표문을 열어 표의 항목별 값을 뽑았고, 원문을 그대로 옮긴 문자열은 내려받은 파일과 대조했다. 사람이 확인할 일은 표의 값과 출처의 대조, 계층 구분과 9절 정리의 타당성 판단이다. 가맹 조건, 책임 분담, 국내 결제 규제 적합성은 이 글의 범위 밖이다.

## 참고 자료

- Model Context Protocol, Specification 2026-07-28, https://modelcontextprotocol.io/specification/latest
- Model Context Protocol, Key Changes, https://modelcontextprotocol.io/specification/2026-07-28/changelog
- Model Context Protocol, Authorization, https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
- A2A Protocol, Specification 1.0.0, https://a2a-protocol.org/latest/specification/
- Linux Foundation, A2A Protocol Surpasses 150 Organizations (2026-04-09), https://www.linuxfoundation.org/press/a2a-protocol-surpasses-150-organizations-lands-in-major-cloud-platforms-and-sees-enterprise-production-use-in-first-year
- AAIF, A2A joins AAIF (2026-08-17), https://aaif.io/blog/a2a-joins-aaif
- Agentic Commerce Protocol, GitHub 저장소, https://github.com/agentic-commerce-protocol/agentic-commerce-protocol
- Agentic Commerce Protocol, 소개 사이트, https://www.agenticcommerce.dev/
- Agentic Commerce Protocol, RFC Delegate Payment, https://raw.githubusercontent.com/agentic-commerce-protocol/agentic-commerce-protocol/main/rfcs/rfc.delegate_payment.md
- Agentic Commerce Protocol, RFC Agentic Checkout, https://raw.githubusercontent.com/agentic-commerce-protocol/agentic-commerce-protocol/main/rfcs/rfc.agentic_checkout.md
- Agentic Commerce Protocol, OpenAPI Delegate Payment 2026-04-17, https://raw.githubusercontent.com/agentic-commerce-protocol/agentic-commerce-protocol/main/spec/2026-04-17/openapi/openapi.delegate_payment.yaml
- Stripe, Shared payment tokens, https://docs.stripe.com/agentic-commerce/concepts/shared-payment-tokens
- Universal Commerce Protocol, https://ucp.dev/
- Universal Commerce Protocol, Specification Overview, https://ucp.dev/latest/specification/overview/
- Universal Commerce Protocol, AP2 Mandates Extension, https://ucp.dev/latest/specification/payment/extensions/ap2-mandates/
- Universal Commerce Protocol, Signatures, https://ucp.dev/latest/specification/signatures/
- Universal Commerce Protocol, GitHub 배포 기록, https://github.com/Universal-Commerce-Protocol/ucp/releases
- Google for Developers, Under the Hood: Universal Commerce Protocol (2026-01-11), https://developers.googleblog.com/under-the-hood-universal-commerce-protocol-ucp/
- Google Cloud, Announcing Agent Payments Protocol (AP2) (2025-09-17), https://cloud.google.com/blog/products/ai-machine-learning/announcing-agents-to-payments-ap2-protocol
- Google, Agent Payments Protocol and FIDO Alliance (2026-04-28), https://blog.google/products-and-platforms/platforms/google-pay/agent-payments-protocol-fido-alliance/
- FIDO Alliance, FIDO Alliance to Develop Standards for Trusted AI Agent Interactions (2026-04-28), https://fidoalliance.org/fido-alliance-to-develop-standards-for-trusted-ai-agent-interactions/
- AP2, 소개, https://ap2-protocol.org/
- AP2, Specification v0.2, https://ap2-protocol.org/ap2/specification/
- AP2, Checkout Mandate, https://ap2-protocol.org/ap2/checkout_mandate/
- AP2, Payment Mandate, https://ap2-protocol.org/ap2/payment_mandate/
- AP2, Security and Privacy Considerations, https://ap2-protocol.org/ap2/security_and_privacy_considerations/
- AP2, Flows, https://ap2-protocol.org/ap2/flows/
- Verifiable Intent, https://verifiableintent.dev/
- Verifiable Intent, README, https://raw.githubusercontent.com/agent-intent/verifiable-intent/main/README.md
- Verifiable Intent, Credential Format, https://raw.githubusercontent.com/agent-intent/verifiable-intent/main/spec/credential-format.md
- Verifiable Intent, Security Model, https://raw.githubusercontent.com/agent-intent/verifiable-intent/main/spec/security-model.md
- Mastercard Developers, Level 3 Agentic Commerce, https://developer.mastercard.com/merchant-cloud/documentation/tutorials-and-guides/agentic-commerce-guide/23/
- Mastercard Developers, Testing, Validation, and Reference Guide, https://developer.mastercard.com/merchant-cloud/documentation/tutorials-and-guides/agentic-commerce-guide/24/
- x402, https://www.x402.org/
- x402 Foundation, GitHub 저장소, https://github.com/x402-foundation/x402
- x402, Protocol Specification v2, https://raw.githubusercontent.com/x402-foundation/x402/main/specs/x402-specification-v2.md
- x402, Scheme exact (EVM), https://raw.githubusercontent.com/x402-foundation/x402/main/specs/schemes/exact/scheme_exact_evm.md
- Linux Foundation, Operational Launch of x402 Foundation (2026-07-14), https://www.linuxfoundation.org/press/linux-foundation-announces-operational-launch-of-x402-foundation-to-standardize-internet-native-payments-for-ai-agents-and-applications
- MPP, Protocol overview, https://mpp.dev/protocol
- MPP, Payment methods, https://mpp.dev/payment-methods
- Stripe, Introducing the Machine Payments Protocol (2026-03-18), https://stripe.com/blog/machine-payments-protocol
- Stripe, MPP, https://docs.stripe.com/payments/machine/mpp
- IETF Datatracker, draft-httpauth-payment, https://datatracker.ietf.org/doc/draft-httpauth-payment/
- IETF Datatracker, Web Bot Auth WG, https://datatracker.ietf.org/wg/webbotauth/about/
- IETF Datatracker, Web Bot Auth WG documents, https://datatracker.ietf.org/wg/webbotauth/documents/
- IETF, draft-ietf-webbotauth-httpsig-protocol-01, https://datatracker.ietf.org/doc/html/draft-ietf-webbotauth-httpsig-protocol-01
- Visa, Visa Introduces Trusted Agent Protocol (2025-10-14), https://investor.visa.com/news/news-details/2025/Visa-Introduces-Trusted-Agent-Protocol-An-Ecosystem-Led-Framework-for-AI-Commerce/default.aspx
- Visa, Trusted Agent Protocol 저장소, https://github.com/visa/trusted-agent-protocol
- llms.txt, https://llmstxt.org/
- 과학기술정보통신부 보도자료(KDI 경제정책정보 게재, 2026-08-25), https://eiec.kdi.re.kr/policy/materialView.do?num=285769
- 과학기술정보통신부 보도자료, 에이전틱 AI 얼라이언스 출범 (2026-04-01), https://www.korea.kr/briefing/pressReleaseView.do?newsId=156752328
