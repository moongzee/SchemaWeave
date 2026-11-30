# 05. 온톨로지와 논리적 추론

[목차](README.md) · [이전](04-semantic.md) · [다음](06-agentic.md)

## 클래스와 개체
Class는 개체의 집합이다. Jacket ⊑ Outerwear는 모든 재킷이 아우터라는 의미다. 상품 p1은 실제 개체다. PART_OF와 subclass를 혼동하지 않는다.

```mermaid
flowchart BT
 P["p1: Individual"] -->|rdf:type| J["Jacket: Class"]
 J -->|subClassOf| O["Outerwear: Class"]
 O -->|subClassOf| C["Clothing: Class"]
 P -. inferred type .-> O
 P -. inferred type .-> C
```

TBox는 클래스 및 개념 정의, ABox는 개체와 사실, RBox는 관계의 논리적 성질을 설명한다.

## 공리와 제약
∃R.C는 R로 연결된 C가 적어도 존재함을, ∀R.C는 모든 R의 대상이 C임을 뜻한다. 후자는 관계가 반드시 존재한다는 의미가 아니다. OWL은 열린 세계 가정을 사용하며 서로 다른 이름이 반드시 다른 개체라고 가정하지 않는다. Domain/Range는 유형 추론을 일으킬 수 있다.


```mermaid
flowchart TD
 A["재킷 p2: 색상 누락"] --> B["OWL reasoning"]
 A --> C["SHACL validation"]
 B --> D["색상 미확인: UNKNOWN"]
 C --> E["minCount 1 위반"]
```

OWL은 의미와 논리적 함의를 정의하고 SHACL은 선택된 데이터 그래프를 명시적 규칙으로 검증한다. 서로 대체할 수 없다.

## 설계 절차
도메인 범위 → CQ → 기존 Vocabulary 검토 → Class/Property → Axiom → Individual → 추론 및 검증. 공리는 실제 근거가 있을 때만 정의한다.

## 실습

```bash
python -m pip install -r requirements-ontology.txt
python -m unittest discover -s tests -p 'test_ontology.py' -v
```

[OWL 모델](../../examples/ontology/model.ttl)과 [SHACL shape](../../examples/ontology/shapes.ttl)의 기대 결과는 p1의 아우터 유형 추론, p2의 색상 누락 검증 오류다. OWL RL materialization은 완전한 DL 일관성 검사가 아니다.

## 연습문제
- Q1. Jacket subclass Outerwear와 Jacket partOf Outfit의 차이는?
- Q2. Domain/Range를 입력 검증으로 사용하면 어떤 문제가 생기는가?
- Q3. 울 소재만으로 겨울 적합성을 추론해도 되는가?

[온톨로지 설계](../../references/ontology-patterns.md) · [해설](answers.md)
