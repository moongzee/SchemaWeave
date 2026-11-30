# 01. 데이터 모델링의 본질

[목차](README.md) · [다음 강의](02-relational.md)

## 학습 목표
현실 세계의 대상을 추상화하고 Entity, Attribute, Relationship, Cardinality를 구분한다. 개념 모델과 구현 모델을 혼동하지 않는다.

## 1. 세 단계
고객이 검은 재킷을 구매했다고 하자. 상품, 고객, 구매 행위는 관리 대상이고 색상, 수량은 특성이다. 구매는 반복 가능하므로 독립 이벤트로 설계할 수 있다.

```mermaid
flowchart TD
 A["현실: 고객이 재킷을 구매"] --> B["개념: 고객 / 상품 / 구매"]
 B --> C["논리: 식별자 / 관계 / 제약"]
 C --> D["물리: 테이블 / 그래프 / 인덱스"]
```

개념 모델은 의미, 논리 모델은 구조, 물리 모델은 구현 방법을 설명한다. 개념 단계에서 DB를 결정할 필요는 없다.

## 2. Entity vs Attribute
독립 식별, 생명주기, 관계, 공통 참조, 자체 메타데이터가 필요하면 Entity 후보가 된다. 단순한 값은 Attribute를 우선한다. 소재를 여러 상품이 참조하고 소재 계층을 탐색한다면 Material을 분리할 이유가 있다. 그렇지 않으면 문자열로도 충분하다.


```mermaid
erDiagram
 CUSTOMER ||--o{ PURCHASE : makes
 PRODUCT ||--o{ PURCHASE : appears_in
 BRAND ||--o{ PRODUCT : owns
```

위 예제는 구매 이벤트 하나에 상품 하나가 들어가는 단순화된 모델이다. 실제 주문에 여러 상품이 들어가면 Order와 OrderLine을 분리한다.

## 3. 질문 기반 설계
CQ01: 고객이 구매한 상품은? CQ02: 특정 소재의 상품은? CQ03: 상품 가격 변경 이력은?
질문마다 기대 결과를 작성하고, 그 질문을 해결하지 못하는 모델은 수정한다.

## 4. 실습 및 연습문제
- Q1. 상품 가격을 Product에 둘 때와 Offer에 둘 때의 조건을 설명하라.
- Q2. 구매를 단순 Customer→Product 관계로만 두면 어떤 정보가 유실될 수 있는가?
- Q3. 브랜드와 상품의 관계를 1:N으로 가정했을 때 공동 브랜드 상품은 어떻게 처리할 것인가?

[설계 원칙](../../references/principles.md) · [해설](answers.md)
