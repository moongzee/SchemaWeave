# 06 — Normalization | 정규화

[학습 목차](README.md) · [설계 템플릿](../../templates/design.md)

## 이상현상
하나의 테이블에 여러 종류의 사실이 혼재하면 삽입(독립 사실을 넣지 못함), 삭제(다른 사실까지 사라짐), 수정(중복 사실의 불일치) 이상이 발생할 수 있다.
![정규형 판단 기준](../assets/diagrams/normal-forms.svg)

| 정규형 | 정확한 판정 |
|---|---|
| 1NF | 도메인에 적합한 원자값 |
| 2NF | 모든 비주요 속성이 모든 후보키에 완전 함수 종속 |
| 3NF | 모든 비자명 FD X→A에서 X가 슈퍼키 또는 A가 주요 속성 |
| BCNF | 모든 비자명 FD의 결정자가 슈퍼키 |

4NF는 다치 종속, 5NF는 조인 종속을 다루며 후속 과정이다. 3NF와 BCNF는 후보키가 여러 개인 경우 특히 구분한다.

## 독립 합성 사례: 장비 신청
한 신청에 여러 자산을 담고 동일 자산은 한 번만 포함한다고 가정한다. 자산명은 현재 마스터 명칭이다. 신청자 한 명은 현재 이름 하나를 가진다.
R(request_id, asset_id, requested_at, requester_id, requester_name, asset_name, quantity)
FD: request_id→requested_at,requester_id; requester_id→requester_name; asset_id→asset_name; (request_id,asset_id)→quantity.

![단계별 정규화](../assets/diagrams/normalization-workshop.svg)
1NF: 반복 목록을 개별 행으로 펼친다. 후보키 (request_id,asset_id).
2NF: Request(request_id,requested_at,requester_id,requester_name), Asset(asset_id,asset_name), RequestLine(request_id,asset_id,quantity). 부분 종속을 제거한다.
3NF: Requester(requester_id,requester_name)를 분리하고 Request에 requester_id만 남긴다. 이행 종속을 제거한다.
주어진 FD만 가정하면 최종 릴레이션은 BCNF도 만족한다. 실제 거래 당시 명칭 스냅샷이라면 같은 FD로 취급하지 않는다.

## 실습
[합성 SQLite 데이터](../../examples/relational/normalization.sql)와 [검증 테스트](../../tests/test_normalization.py)를 사용해 분해 전후 조인 결과 및 제약 위반을 비교한다.

```bash
python -m unittest discover -s tests -p 'test_normalization.py' -v
```

실행 상태는 실제 테스트 출력에서 확인한다. SQLite 검증이 다른 DBMS의 동작을 보장하지 않는다.

