# DAY 01 — 과제 1~3 모범 답안

[강의로 돌아가기](day-01.md)

모든 데이터는 합성 예제다. 아래는 현재 요구사항에 적합한 하나의 모델이며 유일한 정답은 아니다.

## 과제 1. Entity / Attribute

| 항목 | 분류 | 근거 / 소속 |
|---|---|---|
| 고객 | Entity | 독립 식별, 구매 이력 |
| 상품 | Entity | 디자인 단위 |
| SKU | Entity | 판매 옵션 단위 |
| 색상 | Attribute | SKU의 단순 필터 특성 |
| 사이즈 | Attribute | SKU의 옵션 |
| 가격 | Attribute | OfferVersion의 금액과 통화 |
| 판매 조건 | Entity | 가격 변경 및 유효 기간 |
| 구매 | Entity | 반복 가능한 이벤트 |
| 구매 날짜 | Attribute | Purchase 발생 시점 |
| 구매 수량 | Attribute | 단일 SKU 구매 이벤트 수량 |

색상 계층·별칭 관리가 필요하면 Color Entity를 검토한다. 단순 표준화는 코드 또는 제약조건으로도 충분하다. 판매 조건 자체의 독립적인 생명주기가 필요하면 Offer와 OfferVersion을 분리한다.

## 과제 2. 개념 모델 및 논리 모델

![개념 ERD](../../assets/diagrams/offer-purchase-erd.svg)

가정: 판매자·채널·가격 유형이 각각 하나이며 한 구매 이벤트는 단일 SKU를 대상으로 한다. 고객, 상품, SKU는 아직 구매나 판매 조건이 없어도 존재할 수 있다.

| Entity | Grain | PK 후보 | FK |
|---|---|---|---|
| Product | 상품 디자인 하나 | product_id | - |
| SKU | 판매 옵션 하나 | sku_id | product_id |
| Customer | 고객 한 명 | customer_id | - |
| OfferVersion | SKU별 판매 조건의 유효 구간 | offer_version_id | sku_id |
| Purchase | 단일 SKU 구매 이벤트 하나 | purchase_id | customer_id, sku_id |

모든 자식은 부모 하나를 참조하고 부모는 자식 0개 이상을 가질 수 있다. Customer와 SKU의 다대다 관계는 Purchase로 해소된다. (customer_id, sku_id)는 반복 구매를 식별할 수 없으므로 PK가 될 수 없다. 복수 SKU 주문이라면 Order와 OrderLine을 분리한다.

![상품과 SKU, 주문의 Grain](../../assets/diagrams/product-sku-order.svg)

### 합성 인스턴스

| SKU | 상품 | 색상 | 사이즈 |
|---|---|---|---|
| S01 | P001 | 검정 | M |
| S02 | P001 | 검정 | L |
| S03 | P001 | 회색 | M |

![가격 변경 이력](../../assets/diagrams/offer-timeline.svg)

| 이력 | SKU | 가격 (KRW) | 시작일 | 종료일 미포함 |
|---|---|---:|---|---|
| O01 | S01 | 90000 | 2026-11-01 | 2026-11-10 |
| O02 | S01 | 80000 | 2026-11-10 | NULL |

| 구매 | 고객 | SKU | 날짜 | 수량 |
|---|---|---|---|---:|
| T01 | C01 | S01 | 2026-11-02 | 1 |
| T02 | C01 | S01 | 2026-11-12 | 2 |

가격 이력은 [start,end)로 표현한다. 동일 SKU·판매자·채널·가격 유형에서 단일 활성 가격이 요구되면 기간 중복을 방지한다. 실제 결제 가격은 판매 가격과 별개다.

## 과제 3. CQ 및 검증

| 질문 | 기대 결과 |
|---|---|
| 11/5 S01 판매 가격 | 90000 KRW |
| 11/12 S01 판매 가격 | 80000 KRW |
| C01 총 구매 수량 | 3개 |
| C01 구매 이벤트 수 | 2회 |
| C01 실제 결제액 | UNKNOWN |
| S01 현재 재고 | UNKNOWN |

```sql
SELECT amount, currency
FROM offer_version
WHERE sku_id = 'S01'
  AND valid_from <= '2026-11-05'
  AND (valid_to IS NULL OR '2026-11-05' < valid_to);
```

```sql
SELECT SUM(quantity) AS total_quantity, COUNT(*) AS purchase_events
FROM purchase WHERE customer_id = 'C01';
```

판매 가격을 기준으로 한 참고 금액은 250000 KRW이나 할인·쿠폰·결제 정보가 없으므로 실제 결제액은 확정할 수 없다. 재고 정보가 없다는 것은 0개라는 의미가 아니다. SQL NULL과 도메인 UNKNOWN의 의미는 구분한다.

추가 검증: 11/10 경계에서 80000원 한 건, 10/31과 S02 가격은 미확인, 기간 중복 및 잘못된 기간 거부, 반복 구매 보존, 존재하지 않는 SKU 참조와 0 수량 거부. 위 SQL은 논리 예시로 실제 실행하지 않았다.

## 핵심 인사이트

목적에 맞는 추상화, Domain-first, Entity 선정 기준, Grain before Identity, 속성의 귀속, Identity vs Version, 업무 규칙 기반 Cardinality, CQ 기반 검증, UNKNOWN 보존. 모든 새로운 규칙을 무조건 Skill에 승격하지 않고 적용 범위와 검증 근거를 먼저 확인한다.
