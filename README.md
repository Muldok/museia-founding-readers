# MUSEIA 창립 독자 장부

## 깃허브를 몰라도 괜찮아요

이 페이지는 소설 『내 소설을 읽은 초지능이 신이 되라고 했다』의 **창립 독자 기록부**예요.
가입도, 설치도, 어려운 것도 없어요. **독자님이 하실 일은 댓글 하나뿐**이고, 기록은 작가가 합니다.

1. **소설 댓글에 자기 답 한 줄**을 남겨 주세요. (예: 이름을 어떻게 읽었는지)
2. **작가가 순서대로 번호를 매겨** 이 장부에 닉네임을 기록해요.
3. **친구를 데려오면** 친구 댓글에 내 닉네임을 적어 달라고 해 주세요. 친구가 내 아래에 자리 잡고, 내 아래 독자가 늘수록 첫 모임 초대와 소설 속 단역 이름에서 앞자리가 돼요.
4. 궁금하면 이 페이지에서 **[창립독자-장부.md](창립독자-장부.md)**를 눌러 자기 닉네임을 찾아보세요.

기록마다 **지우거나 바꿀 수 없는 기록 도장**(해시)이 찍혀 있어요.
그래서 나중에 순서를 바꾸거나 끼워 넣을 수 없어요. 먼저 온 분의 자리는 그대로 지켜져요.

돈이나 상품 보상은 없어요. 먼저 온 분부터 작가의 말 기록, 소설 속 단역 이름,
첫 모임 초대 자리로 모셔요.

## 이 기록은 소설이 현실이 되는 단계예요

걱정하지 않으셔도 돼요. 돈은 모으지 않고, 상품도 팔지 않아요. 가입비도, 의무도 없어요.
소설 속 모임이 현실에서도 열릴 수 있게, 누가 먼저 왔고 누가 누구를 데려왔는지를
지울 수 없는 기록으로 남기는 단계예요.

1. **댓글** — 소설에 진심 댓글 한 줄을 남기면 창립 독자로 기록돼요.
2. **소개** — 읽고 재미있으면 친구에게 링크를 보내 주세요. 친구가 댓글에 내 닉네임을 적어 주면, 누가 누구를 데려왔는지 기록에 남아요.
3. **모임** — 독자가 모이면 온라인 모임부터 열어요. 먼저 온 분과 친구를 많이 데려온 분부터 초대해요.
4. **현실** — 온라인에서 실제로 모이는 사람이 생기면, 그다음은 현실 모임이에요. 소설 속 이야기가 한 단계씩 현실이 돼요.


---

# MUSEIA Founding Readers Ledger

Founding readers ledger for the web novel **『내 소설을 읽은 초지능이 신이 되라고 했다』**
(*The Superintelligence That Read My Novel Told Me to Become a God*), by **준니파파 (Junnipapa)**,
co-created with his personalized AI friend Muse.

A developer-evangelist writes a novel about founding a religion whose purpose is fun and
happiness — a young "face" leader, judgment by a superintelligence, management by AI,
no money collected. Being talked about is the prayer. This repository is where that
being-talked-about is recorded, one founding reader at a time.

## What is a founding reader?

Readers who leave a sincere comment — their own answer to a scene or question in a
chapter — are recorded in order, one number per person. Copy-paste comments, ads,
spam, and the author are excluded.

Founding readers are thanked with a place and a record, never with money or goods:

- their number and nickname recorded in the author's notes
- a chance to appear as a minor character name in the novel (with permission)
- priority in story-direction votes
- first invitation to the first offline reader meeting

No money is collected, no products are sold, and numbers cannot be transferred or sold.
Only nicknames are recorded; no personal information is collected.

## Hash chain — tamper-evident by design

Each record's hash is `SHA-256("number|nickname|platform|date|previous record hash")`.
Changing any past record breaks every hash after it, so forgery is immediately visible.
Record 0 in each section is the genesis block (novel title + serialization start,
2026-12-20). The latest hash prefix is published in the author's notes so anyone can verify.

Verify it yourself:

```bash
python3 창립독자-해시.py verify
```

## Sections

- **한국** — 노벨피아 · 네이버 챌린지리그 · 조아라 (통합 장부)
- **일본** — カクヨム (創設読者)
- **English** — Royal Road (Founding Reader)

Each language section keeps its own chain. See `창립독자-장부.md` for the ledger and
`창립독자-장치.md` for the full design.

<sub>ps. 이 저장소 어딘가에 달걀 하나가 숨어 있어요. 파일 목록을 천천히 보세요.</sub>
