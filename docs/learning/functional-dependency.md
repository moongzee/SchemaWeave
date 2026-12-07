# 05 — Functional Dependency & Relational Theory | 함수 종속성

[학습 목차](README.md) · [설계 템플릿](../../templates/design.md)

## 정의
X → Y는 모든 허용된 두 튜플에서 X 값이 같으면 Y 값도 같음을 뜻한다. 표본의 반례는 FD를 반증하지만 표본 일치만으로 업무 규칙을 증명할 수 없다.
![완전, 부분, 이행 함수 종속](../assets/diagrams/fd-patterns.svg)

완전 종속은 결정자의 어떠한 진부분집합도 같은 종속을 만족하지 않는 경우, 부분 종속은 일부만으로도 결정되는 경우다. 이행은 X→Y, Y→Z에서 X→Z를 유도하는 성질이다.

## Armstrong 공리
| 규칙 | 식 |
|---|---|
| 부분집합(반사성) | Y⊆X ⇒ X→Y |
| 증가 | X→Y ⇒ XZ→YZ |
| 이행 | X→Y, Y→Z ⇒ X→Z |
| 결합 | X→Y, X→Z ⇒ X→YZ |
| 분해 | X→YZ ⇒ X→Y 및 X→Z |
| 유사이행 | X→Y, WY→Z ⇒ WX→Z |
앞 세 규칙이 기본 공리이며 나머지는 유도 가능하다.

## 속성 폐포 및 후보키
X+는 X에서 시작해 좌변이 포함되는 FD의 우변을 반복해서 추가한 결과다. 모든 속성을 포함하면 슈퍼키, 어떤 진부분집합도 슈퍼키가 아니면 후보키다. 주요 속성은 하나 이상의 후보키에 포함되는 속성이다.

예: R(A,B,C,D), F={A→B, B→C, C→D}. A+ = A → AB → ABC → ABCD. A가 유일한 후보키다.
![속성 폐포 계산](../assets/diagrams/attribute-closure.svg)
## 실습
R(A,B,C,D), F={AB→C,C→A,C→D}에서 AB+, BC+, C+를 계산한다. 후보키는 AB와 BC이고 C+는 ACD다. D는 비주요 속성이다. C→D가 후보키 BC 일부에 대한 부분 종속이므로 이 관계는 원자값 가정에서 1NF이며 2NF가 아니다.

