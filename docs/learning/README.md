# SchemaWeave 학습 가이드

[프로젝트 홈](../../README.ko.md) | [English README](../../README.md)

하나의 가상 패션 쇼핑 도메인을 관계형, 그래프, RDF, 온톨로지, Agentic Memory로 발전시킨다. 모든 예제는 합성 데이터다. 각 강의는 60~120분 정도를 권장하며 학습 속도에 맞춰 조정한다.

```mermaid
flowchart LR
 A["01 기초"] --> B["02 관계형"]
 B --> C["03 그래프"]
 C --> D["04 RDF"]
 D --> E["05 온톨로지"]
 E --> F["06 Agentic Memory"]
```

| 단계 | 강의 | 목표 |
|---|---|---|
| 1 | [데이터 모델링의 기초](01-foundations.md) | 개체와 관계 구분 |
| 2 | [관계형 및 차원 모델링](02-relational.md) | 키·정규화·Grain |
| 3 | [그래프 데이터 모델링](03-graph.md) | 노드·관계·탐색 |
| 4 | [RDF와 SPARQL](04-semantic.md) | 트리플·IRI·질의 |
| 5 | [온톨로지와 추론](05-ontology.md) | 공리·추론·검증 |
| 6 | [Agentic Memory와 지식 설계](06-agentic.md) | 메모리·도구·평가 |

## 일별 심화 학습
- [DAY 01 — 데이터 모델링의 본질과 Entity 설계](daily/day-01.md)

## 학습법
1. 강의의 도식을 읽고 스스로 설명한다.
2. 실습을 실행하기 전에 기대 결과를 적는다.
3. 실제 결과와 비교하고 실패 원인을 기록한다.
4. [설계 템플릿](../../templates/design.md)에 판단 근거를 기록한다.
5. 일반화 가능한 규칙만 references에 반영한다.

[용어 사전](glossary.md) · [종합 실습](capstone.md) · [복습 문제 해설](answers.md)

## 참고 문헌 및 공식 학습 자료
- [PostgreSQL constraints](https://www.postgresql.org/docs/current/ddl-constraints.html)
- [SQLite foreign keys](https://www.sqlite.org/foreignkeys.html)
- [Kimball dimensional techniques](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/)
- [Neo4j GraphAcademy](https://graphacademy.neo4j.com/)
- [W3C RDF 1.1 Concepts](https://www.w3.org/TR/rdf11-concepts/)
- [W3C SPARQL 1.1 Query](https://www.w3.org/TR/sparql11-query/)
- [W3C OWL 2 Primer](https://www.w3.org/TR/owl2-primer/)
- [W3C SHACL](https://www.w3.org/TR/shacl/)
- [Stanford Ontology Development 101](https://protege.stanford.edu/publications/ontology_development/ontology101-noy-mcguinness.html)
- [Protégé](https://protege.stanford.edu/)
- [RDFLib](https://rdflib.readthedocs.io/)
- [Model Context Protocol](https://modelcontextprotocol.io/)

문서는 독립적으로 작성한 학습 초안이다. 외부 링크는 심화 학습을 위한 참고 목록이며 모든 페이지의 최신 상태를 개별 검증한 것은 아니다.
