# 02. 관계형 및 차원 모델링

[목차](README.md) · [이전](01-foundations.md) · [다음](03-graph.md)

## 핵심 개념
Grain은 한 행이 무엇을 뜻하는지 정의한다. Candidate key는 최소 유일 식별자, PK는 선택된 후보키, FK는 참조 무결성을 나타낸다.

함수적 종속성 X → Y는 X 값이 같으면 Y도 같아야 한다는 업무 규칙이다. 예를 들어 product_id → product_name. 관측 데이터가 우연히 유일하다는 이유로 종속성을 확정하지 않는다.

## 정규화 전후

```mermaid
flowchart TD
 A["OrderLine: order_id, line_no, product_id, product_name, qty"] -->|product_id determines product_name| B["Product: product_id, product_name"]
 A --> C["OrderLine: order_id, line_no, product_id, qty"]
 B -->|FK| C
```

1NF: 도메인에 맞는 원자적 값. 2NF: 비주요 속성의 후보키 일부에 대한 종속 제거. 3NF: 비자명 FD에서 결정자가 슈퍼키이거나 종속 속성이 주요 속성. BCNF: 모든 비자명 FD의 결정자가 슈퍼키. 무손실 분해와 종속성 보존은 별도로 검증한다.


```mermaid
erDiagram
 ORDERS ||--o{ ORDER_LINE : contains
 PRODUCT ||--o{ ORDER_LINE : references
 ORDERS {
 int id PK
 string ordered_at
 }
 PRODUCT {
 int id PK
 string name
 }
 ORDER_LINE {
 int order_id PK, FK
 int line_no PK
 int product_id FK
 int quantity
 int unit_price_minor
 }
```

가격은 거래 당시 가격이므로 주문 행에 저장해도 의미가 있다. 현재 상품 가격과 구분한다.

## 차원 모델

```mermaid
flowchart TD
 F["Fact Sales: 주문 행 Grain"] --- P["Dim Product"]
 F --- C["Dim Customer"]
 F --- D["Dim Date"]
 F --- S["Dim Store"]
```

판매 금액은 같은 통화 내 합산 가능하지만 비율이나 재고는 모든 축에 합산할 수 없다. SCD2는 유효 기간이 겹치지 않도록 설계하고 사실의 발생 시점 기준으로 조인한다.

## 실습
저장소 루트에서 실행:

```bash
python -m unittest discover -s tests -p 'test_relational.py' -v
```

[SQL](../../examples/relational/schema.sql)의 기대 합계는 260000 KRW이며 FK 위반, 중복 PK, 0 수량은 거부되어야 한다.

## 연습문제
- Q1. 상품명 수정 시 발생하는 갱신 이상을 설명하라.
- Q2. 주문 행과 재고 일별 스냅샷을 그대로 조인하면 왜 중복 집계될 수 있는가?
- Q3. 상품 가격 변경 이력과 주문 당시 가격의 차이를 설명하라.

[관계형 설계](../../references/relational-patterns.md) · [해설](answers.md)
