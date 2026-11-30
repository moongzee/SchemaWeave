# 06. Agentic Memory와 지식 설계

[목차](README.md) · [이전](05-ontology.md) · [종합 실습](capstone.md)

## 세 종류의 지식

```mermaid
flowchart TD
 D["Domain: 상품 / 분류 / 규칙"] --> R["Context resolution"]
 U["User: 선호 / 요구 / 이력"] --> R
 O["Operational: Tool / Skill / 권한"] --> R
 R --> P["계획 및 검색"]
 P --> V["조건 및 권한 검증"]
 V --> E["실행 결과 / 근거"]
```

도메인 사실, 사용자 진술, 추론된 선호, 실행 상태는 독립적으로 관리한다. Tool이 존재한다는 것과 실행 권한이 있다는 것은 다르다.

## 시간과 맥락

```mermaid
sequenceDiagram
 participant U as User
 participant M as Memory
 participant A as Agent
 U->>M: 1일 출근복 검정 선호
 U->>M: 2일 출근복 파랑으로 변경
 A->>M: 3일 출근복 선호 조회
 M-->>A: 파랑, 명시적 최신 정보
 A->>M: 3일 주말복 선호 조회
 M-->>A: UNKNOWN, 다른 범위
```

Observation time과 validity time을 분리한다. 철회, 만료, 충돌, 삭제를 고려한다. 현재 구현은 제한적인 정확한 scope 매칭 예제이며 완전한 장기 메모리 시스템은 아니다.

## 평가 설계
동일 모델·상품 데이터·검색 설정에서 메모리 없음, 단기 메모리, 검색 기반 장기 메모리를 비교한다. 독립 평가셋에서 조건 충족률, 잘못된 메모리 적용률, UNKNOWN 비율, 지연과 토큰 비용을 측정한다. 분모와 평가 기준을 사전에 정의하고 결과를 꾸며내지 않는다.

## 실습

```bash
python -m unittest discover -s tests -p 'test_memory.py' -v
```

[메모리 코드](../../scripts/memory.py)는 명시적 최신 진술, scope, 유효 기간, 철회, 동일 시점 충돌에 대한 기본 규칙을 구현한다. [평가 시나리오](../../examples/agentic/evaluation.json)는 미실행 초안이다.

## 연습문제
- Q1. 과거 선호와 현재 요청이 충돌하면 무엇을 우선해야 하는가?
- Q2. 장기 메모리 검색 성공률과 실제 추천 정확도가 다른 이유는?
- Q3. Tool Ontology의 precondition과 권한 검증의 차이는?

[Agentic 설계](../../references/memory-patterns.md) · [해설](answers.md)
