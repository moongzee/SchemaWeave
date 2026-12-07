# 07 — Lossless Decomposition & Model Validation | 무손실 분해

[학습 목차](README.md) · [설계 템플릿](../../templates/design.md)

## 무손실 분해
R을 R1,R2로 이진 분해할 때 F+에서 공통 속성(R1∩R2)이 R1 또는 R2 전체를 결정하면 무손실이다. 자연 조인으로 원래 관계를 복원할 수 있고 가짜 튜플이 생기지 않는다.
![무손실 분해 조건](../assets/diagrams/lossless-join.svg)

## 3NF와 BCNF의 차이
R(A,B,C), F={AB→C,C→A}. 후보키는 AB와 BC. 모든 속성이 주요 속성이므로 3NF지만 C는 슈퍼키가 아니므로 BCNF가 아니다. AC, BC로 분해하면 C→AC이므로 무손실이다. 그러나 AB→C는 일반적으로 분해된 릴레이션의 FD만으로 보존되지 않는다. 무손실과 종속성 보존은 별개다.

## 손실 분해 예시
R={(u1,x,p1),(u2,x,p2)}에서 (user,topic)과 (topic,provider)로 분해하면 조인 시 (u1,x,p2),(u2,x,p1)이라는 가짜 행이 생긴다. topic이 어느 쪽 전체도 결정하지 않기 때문이다.
## 검증 체크리스트
Grain, 후보키, FD, 정규형, 참조 제약, 무손실, 종속성 보존, NULL 의미, 경계 조건, 실제 질의 패턴을 기록한다. 표본 조인 검증은 일반적인 무손실 증명과 구분한다.
## 연습
R(A,B,C,D), A→B,B→C,C→D의 후보키는 A, 최고 정규형은 2NF(원자값 가정). ABC와 CD 분해는 C→CD로 무손실이나 ABC에 이행 종속이 남는다. 최종 AB, BC, CD를 검토한다.

