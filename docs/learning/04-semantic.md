# 04. RDF와 SPARQL

[목차](README.md) · [이전](03-graph.md) · [다음](05-ontology.md)

## Triple
RDF는 주어, 술어, 목적어의 트리플로 사실을 표현한다. 자원 식별자는 IRI를 사용하고 문자열이나 숫자는 Literal로 표현할 수 있다.

```mermaid
flowchart LR
 S["Subject: ex:p1"] -->|ex:color| O["Literal: black"]
 S -->|rdf:type| J["Resource: ex:Jacket"]
 J -->|rdfs:subClassOf| W["Resource: ex:Outerwear"]
```

동일한 이름의 상품이 반드시 동일한 개체는 아니다. IRI 정책과 원천 ID 매핑을 분리하고 유사하다는 이유로 owl:sameAs를 사용하지 않는다.


```turtle
@prefix ex: <https://example.org/schemaweave/> .
ex:p1 a ex:Jacket ; ex:color "black" .
```

## SPARQL

```sparql
PREFIX ex: <https://example.org/schemaweave/>
SELECT ?p WHERE { ?p a ex:Jacket ; ex:color "black" . }
```

패턴을 만족하는 바인딩을 찾는다. OPTIONAL은 누락 정보를 보존하지만 FILTER 위치에 따라 결과가 제외될 수 있다. 추론이 활성화되지 않은 질의에서 상위 클래스가 자동으로 조회된다고 가정하지 않는다.

## 데이터 통합

```mermaid
flowchart LR
 A["Source A: SKU"] --> M["Identity mapping"]
 B["Source B: item_id"] --> M
 M --> I["Stable IRI"]
 I --> T["RDF triples"]
 T --> N["Named graph / provenance policy"]
```

Named Graph는 그래프를 구분하는 수단이다. 출처 의미는 별도 정책과 메타데이터로 정의한다.

## 실습

```bash
python -m pip install -r requirements-semantic.txt
python -m unittest discover -s tests -p 'test_semantic.py' -v
```

[예제](../../examples/semantic/catalog.ttl)에서 검은색 재킷의 기대 바인딩은 ex:p1이다.

## 연습문제
- Q1. IRI와 DB 내부 ID의 차이는?
- Q2. 색상 트리플이 없으면 해당 상품이 검정이 아니라고 결론 내릴 수 있는가?
- Q3. SPARQL에서 OPTIONAL과 FILTER를 함께 쓸 때 무엇을 주의해야 하는가?

[시맨틱 설계](../../references/semantic.md) · [해설](answers.md)
