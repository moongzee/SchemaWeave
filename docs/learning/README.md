# SchemaWeave Academy — Data Modeling & Knowledge Engineering

[프로젝트 홈](../../README.ko.md) | [English README](../../README.md)

데이터 모델링 기초부터 관계형 이론, 그래프, RDF, 온톨로지 및 Agentic Knowledge까지 단계적으로 학습한다. 가상 쇼핑 및 자산 관리 등 독립적인 합성 사례를 활용한다. 모든 예제는 합성 데이터다. 각 강의는 60~120분 정도를 권장하며 학습 속도에 맞춰 조정한다.

![learning roadmap](../assets/diagrams/learning-roadmap.svg)

| Chapter | 학습 주제 | 목표 |
|---|---|---|
| 01 | [데이터 모델링 기초](01-foundations.md) | 개념·논리·물리 모델, Grain |
| 02 | [ER 모델과 표기법](er-modeling.md) | Chen, IE, 속성 유형 |
| 03 | [식별자와 관계 설계](identity-relationships.md) | 약한 개체, 참여, ISA |
| 04 | [ER 모델의 관계형 사상](er-mapping.md) | 7단계 사상 |
| 05 | [함수 종속성과 관계형 이론](functional-dependency.md) | Armstrong 공리, 폐포, 후보키 |
| 06 | [정규화](normalization.md) | 이상현상, 1NF~BCNF |
| 07 | [무손실 분해 및 검증](lossless-decomposition.md) | 무손실, 종속성 보존 |
| 08 | [차원 모델링](02-relational.md) | Fact, Dimension, SCD |
| 09 | [그래프 데이터 모델링](03-graph.md) | Node, Edge, Cypher |
| 10 | [시맨틱 데이터 모델링](04-semantic.md) | RDF, SPARQL |
| 11 | [온톨로지 엔지니어링](05-ontology.md) | OWL, SHACL, Reasoning |
| 12 | [지식 그래프 엔지니어링](knowledge-graph.md) | 통합, 출처, 검증 |
| 13 | [Agentic Memory와 지식 아키텍처](06-agentic.md) | Memory, Tool, Skill |

## 일별 심화 학습
- [DAY 01 — 데이터 모델링의 본질과 Entity 설계](daily/day-01.md)

- [DAY 02 — ER 모델과 표기법](daily/day-02.md)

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

## 관계형 심화 실습
[정규화 SQL 실습](../../examples/relational/normalization.sql) · [검증 테스트](../../tests/test_normalization.py)
