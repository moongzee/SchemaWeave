# DAY 01 — 데이터 모델링의 본질과 Entity 설계

[학습 목차](../README.md) · [기초 요약](../01-foundations.md)

학습 권장 시간: 90~120분. 모든 사례는 합성 사례이며 학습자의 답변 및 실습 결과는 아직 제출되지 않았다.

## 1. 추상화와 목적
같은 재킷도 물류에서는 SKU와 재고, 쇼핑에서는 가격과 색상, 추천에서는 스타일과 소재 지식이 중요하다. 모델은 현실의 복제가 아니라 목적에 맞는 추상화다.

```mermaid
flowchart TD
 R["현실: 재킷"] --> L["물류: SKU / 창고 / 재고"]
 R --> S["쇼핑: 상품 / 가격 / 판매 조건"]
 R --> A["추천: 소재 / 스타일 / 사용자 조건"]
```

데이터 모델에는 구조, 연산, 무결성 규칙이 필요하다. 관계형 모델은 relation과 관계형 연산, property graph는 노드와 관계 탐색, RDF는 triple과 그래프 질의를 제공한다. OWL의 의미적 공리와 SHACL의 검증 규칙은 동일하지 않다.

## 2. 모델링의 세 수준
```mermaid
flowchart TD
 C["Conceptual: 고객, 구매, 상품"] --> L["Logical: 식별자, 속성, 관계, cardinality"]
 L --> P["Physical: DBMS, 타입, 인덱스, 제약 구현"]
```
개념 모델은 업무 개념과 규칙, 논리 모델은 선택한 모델 계열의 표현 구조, 물리 모델은 실제 엔진의 구현이다. 논리 모델은 반드시 관계형일 필요가 없다.

## 3. Entity type과 instance, attribute
상품(Product)은 유형이고 P001은 개별 상품이다. 색상은 해당 상품의 특성이다. 독립 식별, 공통 참조, 별도 생명주기, 자체 메타데이터, 관계 탐색 중 무엇이 필요한지 검토한다. 속성으로 저장할 때의 단순성과 개체로 분리할 때의 관리 비용을 비교한다. 모든 명사가 Entity는 아니다.

```mermaid
flowchart LR
 A["Product: color=black"] 
 B["Product P001"] -->|HAS_COLOR| C["Color Black"]
 C -->|IN_FAMILY| D["Neutral colors"]
```

단순 필터만 필요하면 문자열도 충분하다. 색상 표준, 별칭, 계층을 관리해야 하면 독립 Color 개체를 검토한다.

## 4. 식별자와 Grain
상품 스타일(디자인), SKU(색상·사이즈별 판매 단위), Offer(판매자·가격·기간), OrderLine(거래 내 구매 단위)를 구분한다. 상품명은 중복·변경 가능하므로 업무상 유일하다고 보장되지 않으면 키로 쓰지 않는다.

```mermaid
erDiagram
 PRODUCT ||--o{ SKU : has
 SKU ||--o{ OFFER : marketed_as
 CUSTOMER ||--o{ ORDERS : places
 ORDERS ||--|{ ORDER_LINE : contains
 SKU ||--o{ ORDER_LINE : purchased_as
```
위 모델은 주문에 최소 한 행이 있고 SKU는 하나의 상품에 속한다는 가정이다. 주문 초안이나 공동 브랜드 등 실제 규칙에 따라 달라진다.

## 5. 관계의 의미와 참여 수
카디널리티는 현재 데이터 분포가 아니라 업무 규칙이다. 최소 0 또는 1, 최대 1 또는 N을 양쪽 관점에서 정의한다. 반복 구매는 단순 관계 한 개로 합치면 거래 시점, 수량, 가격을 잃을 수 있다. Event 또는 OrderLine으로 표현한다.

## 6. 질문에서 모델로
CQ1: 검정 M 사이즈 재킷을 찾는다 → SKU 색상·사이즈.
CQ2: 특정 날짜에 판매 가능한 가격을 찾는다 → Offer 유효 기간·통화.
CQ3: 과거 구매 당시 가격과 수량을 찾는다 → OrderLine 거래 가격·수량.
CQ4: 천연섬유 계열 소재 상품을 찾는다 → Material 분류 및 관계, 필요 시 온톨로지.
모든 질문에 기대 결과를 작성하고 확인할 데이터와 검증 방식을 연결한다.

## 7. 실습 (미실행)
합성 데이터: 상품 P001 재킷, SKU S01 검정 M, S02 검정 L, S03 회색 M. S01의 판매 가격은 1일 90000 KRW, 10일 80000 KRW로 변경된다. 고객 C01이 S01을 2일 1개, 12일 2개 구매한다. 재고 수량은 제공되지 않는다.

과제:
1. Entity/Attribute 후보를 구분하고 이유를 작성한다.
2. 개념 ERD, 각 유형의 grain과 식별자, 관계 최소·최대 수를 정의한다.
3. 5일과 12일의 가격을 조회하는 CQ 및 기대 결과를 작성한다.
4. 반복 구매를 잃지 않는 모델을 설계한다.
5. 재고 미확인과 품절을 구분한다.
6. 소재를 Node로 분리할 조건을 설명한다.

스스로 설계한 후 [설계 템플릿](../../../templates/design.md)으로 기록한다. 예상 결과: 5일 90000, 12일 80000; 두 거래는 별도 기록, 재고는 UNKNOWN. 실제 구매 가격은 별도로 제공되지 않았으므로 판매 가격과 일치한다고 단정하지 않는다.

## 8. 복습 기준
왜 Entity인지, 한 레코드의 의미가 무엇인지, 관계 수의 근거가 무엇인지, 어떤 질문을 해결하는지 설명할 수 있어야 한다. 모델을 실제 데이터와 질의로 검증하기 전에는 완성되었다고 판단하지 않는다.

심화 참고: [Ontology Development 101](https://protege.stanford.edu/publications/ontology_development/ontology101-noy-mcguinness.html), [기존 설계 원칙](../../../references/principles.md). 외부 문서 전체의 최신 상태는 별도로 검증하지 않았다.

## 9. 실습 해설: 가격과 판매 조건의 분리

다음은 합성 시나리오에 대한 하나의 적절한 설계안이며 유일한 정답은 아니다. 고객, 상품, SKU, 판매 조건, 구매 이벤트를 Entity로 두고 색상, 사이즈, 가격, 구매 날짜, 구매 수량을 Attribute로 두는 단순 모델을 사용할 수 있다.

| Entity | Grain | 주요 속성 / 참조 |
|---|---|---|
| Customer | 고객 한 명 | customer_id |
| Product | 상품 디자인 하나 | product_id |
| SKU | 판매 가능한 옵션 조합 하나 | sku_id, product_id, color, size |
| OfferVersion | SKU별 판매 조건의 유효 기간 한 구간 | offer_version_id, sku_id, amount, currency, valid_from, valid_to |
| Purchase | 고객이 SKU를 구매한 이벤트 한 건 | purchase_id, customer_id, sku_id, purchased_at, quantity |

```mermaid
erDiagram
 PRODUCT ||--o{ SKU : has
 SKU ||--o{ OFFER_VERSION : priced_by
 CUSTOMER ||--o{ PURCHASE : makes
 SKU ||--o{ PURCHASE : purchased_as
```

OfferVersion은 판매자와 판매 채널이 하나라는 가정의 단순한 모델이다. 실제로 동일 Offer의 조건이 반복 변경되고 판매 조건 자체의 식별 및 생명주기가 필요하면 Offer와 OfferVersion을 분리한다. 단순 가격 이력만 필요하면 SKUPriceHistory라는 명칭도 적절하다. 가격은 금액과 통화라는 값이지 반드시 독립 Entity일 필요는 없다.

| SKU | 금액 (KRW) | valid_from (11월) | valid_to (11월, 미포함) |
|---|---:|---|---|
| S01 | 90000 | 1일 | 10일 |
| S01 | 80000 | 10일 | NULL |

유효 기간은 [start,end)로 가정한다. 동일 SKU·판매자·채널·가격 유형에서 단일 활성 가격을 요구한다면 기간 중복을 막아야 한다. NULL 종료일은 이 예제에서 열린 기간을 의미하며 미래의 변경이 없음을 보장하지 않는다. 정정 입력의 기록 시점을 별도로 관리해야 한다면 transaction time도 고려한다.

```sql
SELECT amount, currency
FROM offer_version
WHERE sku_id = :sku_id
  AND valid_from <= :as_of
  AND (valid_to IS NULL OR :as_of < valid_to);
```

위 질의는 단일 가격 범위와 기간 무중복 규칙을 전제로 한 예시이며 실행하지 않았다.

구매 이벤트의 grain이 단일 SKU 거래라는 가정에서 구매 날짜와 수량은 Purchase의 속성이다. 여러 SKU를 한 주문에 담을 수 있는 경우 Order와 OrderLine을 분리하고 수량을 OrderLine에 둔다. 실제 거래 가격은 판매 가격과 구분한다. 과거 결제액과 재고는 주어진 데이터만으로 확정할 수 없다.

### 설계 판단 연습
- 색상 별칭과 계층이 필요해지면 Color Entity를 검토한다. 단순 표준화만 필요하면 코드나 제약조건으로도 해결할 수 있다.
- 기간 경계(10일), 시작일 이전, 중복 기간, 가격 공백, 반복 구매를 검증 대상으로 정의한다.
- 속성의 소속과 Entity의 grain을 설명할 수 있어야 한다. 분류 자체보다 설계 근거가 중요하다.

상태: 교육용 해설 / 설계 및 SQL 예시 미실행. 학습자 개인의 답변이나 점수는 공개 문서에 기록하지 않는다.
