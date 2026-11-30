# 03. 그래프 데이터 모델링

[목차](README.md) · [이전](02-relational.md) · [다음](04-semantic.md)

## 구조
Property Graph는 노드, 방향 있는 관계, 양쪽의 속성으로 표현한다. 노드 Label은 유형을 나타내지만 OWL Class와 동일하지 않다.

```mermaid
flowchart LR
 C["Customer A"] -->|PURCHASED| P["Product p1"]
 P -->|HAS_BRAND| B["Brand B"]
 P -->|MADE_OF| M["Wool"]
 P -->|IN_CATEGORY| K["Jacket"]
```

색상은 단순 필터면 Property, 색상 계층 및 상호 관계를 관리하면 Node 후보가 된다. 관계는 방향·카디널리티·중복 정책을 설계한다. 모든 컬럼을 노드로 바꾸면 복잡도만 증가할 수 있다.

## 관계형과 그래프 비교
SQL은 FK 기반 조인, Cypher는 패턴 매칭을 사용한다. 그래프가 항상 빠르지는 않다. 실제 탐색 깊이, fanout, 인덱스, 갱신 비용을 측정한다.


```cypher
MATCH (p:Product)-[:MADE_OF]->(m:Material)
WHERE p.color = 'black'
RETURN p.id, m.id
```

## 하이브리드 검색

```mermaid
flowchart TD
 Q["사용자 질의"] --> C["의도 및 필수 조건"]
 C --> L["Lexical"]
 C --> D["Dense"]
 C --> G["Graph"]
 L --> R["Rank fusion"]
 D --> R
 G --> R
 R --> V["조건 재검증"]
 V --> E["근거와 결과"]
```

RRF는 순위별 점수 1/(k+rank)를 합산한다. 서로 다른 검색 점수의 스케일 차이를 피하지만 정확도를 보장하지 않는다. 미확인 색상을 검정으로 판정하지 않는다.

## 실습

```bash
python -m unittest discover -s tests -p 'test_retrieval.py' -v
```

[Cypher 예제](../../examples/graph/schema.cypher)는 별도 폐기 가능한 Neo4j 환경에서 실행한다.

## 연습문제
- Q1. Material을 Property와 Node로 모델링하는 각각의 장단점은?
- Q2. 인기 브랜드에 관계가 집중될 때 어떤 문제를 점검해야 하는가?
- Q3. 그래프에서 두 노드가 연결되어 있다는 것이 논리적 함의를 보장하는가?

[그래프 설계](../../references/graph-patterns.md) · [해설](answers.md)
