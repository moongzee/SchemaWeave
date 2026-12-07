<div align="center">

![SchemaWeave — From Data to Meaning](docs/assets/banner.svg)

![Development version](https://img.shields.io/badge/development-v0.6.0-0d9488) ![Status](https://img.shields.io/badge/status-experimental-orange) [![Stars](https://img.shields.io/github/stars/moongzee/SchemaWeave?style=social)](https://github.com/moongzee/SchemaWeave/stargazers)

# SchemaWeave
**데이터 구조에서 의미와 지식으로.**

AI 에이전트를 위한 도메인 중심 데이터 모델링 및 지식 엔지니어링 Skill.

[English](README.md) · [학습 자료](docs/learning/README.md) · [Skill](SKILL.md) · [로드맵](ROADMAP.md) · [기여 가이드](CONTRIBUTING.md)

</div>

## 프로젝트 소개
데이터 모델링은 현실 세계의 구조를 표현하고, 시맨틱 모델링은 그 의미를 명시하며, 온톨로지는 도메인 지식을 형식화한다. SchemaWeave는 이 과정을 설계 지침, AI Agent Skill, 합성 실습 예제와 실행 코드로 연결한다. 독립 실행형 자율 에이전트나 DBMS, 완전한 추론 엔진은 아니다.

**핵심 철학:** 도메인 우선, 기술보다 질문, 추론보다 근거, 배포보다 검증.

## 추천 대상
데이터 엔지니어·아키텍트, 그래프 및 온톨로지를 구축하는 지식 엔지니어, 검색·메모리를 설계하는 AI 엔지니어, ERD부터 지식 그래프까지 단계적으로 학습하려는 사람.

## 제공 기능
| 영역 | 설계 기준 | 예제 |
|---|---|---|
| 관계형 | 식별자, 정규화, 트랜잭션 | [SQLite](examples/relational/schema.sql) |
| 차원 | Grain, Fact, Dimension, SCD | [가이드](references/dimensional.md) |
| 그래프 | 노드, 관계, 탐색 및 검색 | [Cypher](examples/graph/schema.cypher) |
| 시맨틱 | RDF, IRI, SPARQL | [Turtle](examples/semantic/catalog.ttl) |
| 온톨로지 | OWL 공리, 추론, SHACL | [모델](examples/ontology/model.ttl) |
| Agentic | 의도, 제약, 메모리, 도구 | [Memory](scripts/memory.py) |

## 설계 아키텍처

![architecture](docs/assets/diagrams/architecture.svg)

Skill은 필요한 참조 문서만 읽어 설계 결과, 가정, 대안, 질의, 검증 근거를 제공한다. 실제 운영 적용 전에는 사람의 검토가 필요하다.

## 빠른 시작
[SKILL.md](SKILL.md)를 확인한다. macOS/Linux에서 Git과 아래 사용자 Skill 경로를 지원하는 Codex를 사용하는 경우:

```bash
mkdir -p "$HOME/Projects"
git clone https://github.com/moongzee/SchemaWeave.git "$HOME/Projects/SchemaWeave"
mkdir -p "$HOME/.agents/skills"
if [ ! -e "$HOME/.agents/skills/schemaweave" ] && [ ! -L "$HOME/.agents/skills/schemaweave" ]; then
  ln -s "$HOME/Projects/SchemaWeave" "$HOME/.agents/skills/schemaweave"
fi
```

이미 같은 경로에 Skill이 있으면 덮어쓰지 말고 확인한다. [Codex 공식 Skill 문서](https://developers.openai.com/codex/skills/)에서 현재 버전의 경로를 확인하고 인식이 갱신되지 않으면 새 세션을 시작한다.

```text
$schemaweave
가격 이력과 소재 분류 체계를 갖는 상품 카탈로그를 설계해줘.
Competency Question을 정의하고 관계형과 그래프 모델을 비교한 뒤
설계 근거와 검증 시나리오를 작성해줘.
```

기존 설치자는 로컬 변경을 확인한 다음 `git -C "$HOME/Projects/SchemaWeave" pull --ff-only`로 갱신한다. 다른 Agent에서도 지침을 읽어 활용할 수 있으나 네이티브 연동은 보장하지 않는다.

## 학습 로드맵
한국어 설명과 영어 기술 용어를 병기했다. 각 강의는 개념, 도식, 설계 판단, 실습 및 연습문제로 구성된다.
| Chapter | 학습 주제 | 실습 |
|---|---|---|
| 01 | [데이터 모델링 기초](docs/learning/01-foundations.md) | 개념·논리·물리 모델, Grain |
| 02 | [ER 모델과 표기법](docs/learning/er-modeling.md) | Chen, IE, 속성 유형 |
| 03 | [식별자와 관계 설계](docs/learning/identity-relationships.md) | 약한 개체, 참여, ISA |
| 04 | [ER 모델의 관계형 사상](docs/learning/er-mapping.md) | 7단계 사상 |
| 05 | [함수 종속성과 관계형 이론](docs/learning/functional-dependency.md) | Armstrong 공리, 폐포, 후보키 |
| 06 | [정규화](docs/learning/normalization.md) | 이상현상, 1NF~BCNF |
| 07 | [무손실 분해 및 검증](docs/learning/lossless-decomposition.md) | 무손실, 종속성 보존 |
| 08 | [차원 모델링](docs/learning/02-relational.md) | Fact, Dimension, SCD |
| 09 | [그래프 데이터 모델링](docs/learning/03-graph.md) | Node, Edge, Cypher |
| 10 | [시맨틱 데이터 모델링](docs/learning/04-semantic.md) | RDF, SPARQL |
| 11 | [온톨로지 엔지니어링](docs/learning/05-ontology.md) | OWL, SHACL, Reasoning |
| 12 | [지식 그래프 엔지니어링](docs/learning/knowledge-graph.md) | 통합, 출처, 검증 |
| 13 | [Agentic Memory와 지식 아키텍처](docs/learning/06-agentic.md) | Memory, Tool, Skill |

[전체 학습 가이드 및 참고 문헌](docs/learning/README.md)

## 예제 검증
Python 3.10 이상을 권장한다. 격리된 가상환경에서 실행한다.

```bash
cd "$HOME/Projects/SchemaWeave"
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-ontology.txt
python scripts/validate.py
python -m unittest discover -s tests -v
```

총 24개 단위 테스트가 정의되어 있다. 의존성이 없으면 일부 테스트가 건너뛰어질 수 있으므로 출력 결과를 확인한다. SQLite 검증이 PostgreSQL 동작을 보장하지 않으며, Cypher는 별도 Neo4j 통합 테스트가 필요하다. OWL RL은 완전한 DL 추론기가 아니다. 현재 전체 테스트 실행은 독립적으로 확인되지 않았다.

## 저장소 구조

```text
SchemaWeave/
├── SKILL.md          # Agent workflow and reference routing
├── references/       # Design principles and technical patterns
├── docs/learning/    # Illustrated lessons and exercises
├── docs/assets/      # Original diagrams and branding
├── examples/         # Synthetic SQL, Cypher, RDF, OWL and memory fixtures
├── scripts/          # Integrity, retrieval and memory helpers
├── tests/            # Unit and semantic tests
├── templates/        # Design record and ADR
├── ROADMAP.md
└── CHANGELOG.md
```

## 개발 현황
현재 개발 버전은 0.6.0이다. 이후 평가 자동화, 모델 생성, 전문 Agent 분리, 검증된 프레임워크를 목표로 한다. [로드맵](ROADMAP.md)과 [변경 이력](CHANGELOG.md)을 참고한다. 개발 버전 표시는 정식 Git Tag 또는 운영 준비 완료를 의미하지 않는다.

## 기여 방법
오류, 잘못된 의미 정의, 실습 개선, 번역을 Issue 또는 PR로 제안할 수 있다. 합성 재현 데이터, 설계 근거, 참고 출처, 기대 결과와 실제 결과를 명시한다. [기여 가이드](CONTRIBUTING.md)를 참고한다. 회사 내부 자료, 개인정보, 비밀정보는 제출하지 않는다.

## 라이선스 및 참고
라이선스는 아직 선정되지 않았다. 공개 저장소라고 해서 재배포·수정 권한이 자동 부여되는 것은 아니므로 적용 가능한 권리 범위를 넘어 활용하려면 관리자에게 문의한다. 모든 예제는 합성 자료이며 회사 내부 정보는 포함하지 않는다. README 구조는 [System Design Primer](https://github.com/donnemartin/system-design-primer), [ML for Beginners](https://github.com/microsoft/ML-For-Beginners), [Mermaid](https://github.com/mermaid-js/mermaid)를 참고하되 내용을 복제하지 않았다.
