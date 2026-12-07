# 04 — ER-to-Relational Mapping | ER 모델의 관계형 사상

[학습 목차](README.md) · [설계 템플릿](../../templates/design.md)

## 7단계
| 단계 | 대상 | 변환 규칙 |
|---|---|---|
| 1 | 강한 개체 | 릴레이션 생성, 키 및 단순 속성 |
| 2 | 약한 개체 | 소유자 PK를 FK 및 복합 PK 일부로 포함 |
| 3 | 1:1 | 한쪽 FK + UNIQUE, 또는 통합/별도 관계 |
| 4 | 1:N | N쪽에 1쪽 PK를 FK로 추가 |
| 5 | N:M | 교차 릴레이션에 참여 FK와 관계 속성 |
| 6 | N진 | 참여 FK를 가진 별도 릴레이션, 실제 FD로 키 결정 |
| 7 | 다중값 | 소유자 키와 값의 별도 릴레이션 |

![관계형 사상 패턴](../assets/diagrams/mapping-patterns.svg)

1:1은 필수 참여 쪽 FK를 우선 검토하고 NOT NULL과 UNIQUE를 조합한다. 양쪽 전체 참여를 FK만으로 모두 강제할 수는 없다. 1:N에서는 필수 참여인 자식 FK에 NOT NULL을 둔다. 부모의 최소 자식 수는 별도 트랜잭션 검증이 필요할 수 있다.
N:M에서 두 FK 조합은 동일 쌍이 한 번만 존재할 때 후보키다. 반복 이벤트는 event_id 또는 발생 식별자를 추가한다. N진 관계는 모든 참여 키가 반드시 최소 후보키인 것은 아니다.
복합 속성은 필요한 단순 속성으로 펼치고 유도 속성은 계산을 우선 검토한다. 다중값의 개수가 고정되고 역할이 명확하면 컬럼 방식도 비교할 수 있다.
ISA는 상위 테이블 + 하위 PK/FK, 단일 테이블 + 유형 구분자, 구체 유형별 테이블을 비교한다.

## 합성 예제
Department(dept_id PK), Employee(emp_id PK, dept_id FK), Project(project_id PK), Assignment(emp_id PK/FK, project_id PK/FK, allocation_pct). 동일 직원-프로젝트에 여러 배정 기간이 허용되면 기간 또는 배정 ID를 키 설계에 반영한다.
## 실습
1:1 장비 배정, 1:N 부서 소속, N:M 프로젝트 참여, 다중값 기술 태그를 관계형 스키마로 변환한다. PK/FK/UNIQUE/NOT NULL과 추가 검증 규칙을 기록한다.

