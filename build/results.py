# -*- coding: utf-8 -*-
"""받은 그림에서 실제로 본 것(NOTES)과 다시 만들 그림(REDO)."""
NOTES={
'haru_cord_cam':'두 끈이 짧아지고 후드 입구가 크고 둥글어졌습니다.',
'haru_cord_light':'꼬인 결마다 밝은 쪽과 어두운 쪽이 나뉘고, 끈 오른쪽에 그림자가 생겼습니다.',
'haru_pocket_light':'입구 안쪽이 어두워지고 테두리가 도톰해졌습니다. 주머니 모양도 기준보다 조금 부풀었습니다.',
'haru_hem_emph':'밑단만 또렷하고 바지와 운동화는 흐려졌습니다. 띠가 화면 양 끝까지 이어지지는 않았습니다.',
'sia_bow_light':'고리 안쪽과 매듭 아래가 어두워져 리본이 더 도톰해 보입니다.',
'sia_cuff_emph':'소맷단이 커지고 단추 두 개가 오른쪽 세로선 가까이에 놓였습니다.',
'sia_cuff_light':'차이가 작습니다. 단추의 빛나는 점이 왼쪽 위의 큰 점에서 오른쪽의 아주 작은 점으로 바뀌었습니다.',
'sia_earring_cam':'옆모습이 되어 귀 아래에 매달린 귀걸이가 잘 보입니다. 뒤쪽까지 돌아가지는 않았습니다.',
'sia_earring_emph':'귀와 머리카락이 흐려지고 귀걸이가 또렷합니다. 그런데 눈도 또렷하게 남아 눈길이 둘로 나뉩니다.',
'sia_earring_light':'물방울 안쪽이 어두워지고 가장자리만 밝게 빛나, 은색 느낌이 강해졌습니다.',
'sia_backbow_cam':'리본과 치마폭이 커졌습니다. 아래에서 올려다본 느낌은 약한 편입니다.',
'sia_backbow_light':'푸른 회색 그림자가 생겨 고리와 꼬리의 부피가 잘 보입니다.',
'moa_bow_light':'왼쪽은 밝고 오른쪽 고리와 카디건이 그늘에 들었습니다. 무늬는 끊기지 않고 이어집니다.',
'moa_button_cam':'단추가 얇은 타원이 되어 천 위로 솟은 높이가 보입니다. 얼굴까지 화면에 들어왔습니다.',
'moa_button_light':'니트 골마다 그림자가 지고, 단추 그림자가 왼쪽으로 떨어졌습니다.',
'doc_knot_cam':'매듭이 크게 보이고 턱 아래가 드러났습니다. 얼굴 전체도 화면에 들어왔습니다.',
'doc_knot_light':'매듭 윗부분에 회색 윤기가 돌고, 바로 아래는 더 어두워졌습니다.',
'doc_vest_light':'가장자리에 가는 밝은 선이 생겨, 검은 넥타이와 검은 조끼가 따로 보입니다.',
'tea_sleeve_cam':'걷은 단이 둥근 고리처럼 겹쳐 보입니다. 가까운 팔은 꽤 크게 과장되었습니다.',
'tea_sleeve_light':'겹마다 아래쪽에 그림자가 생겨 몇 겹인지 셀 수 있습니다.',
'tea_sketch_cam':'가까운 고리는 아주 크고 먼 고리는 작고 촘촘합니다. 원근이 실제보다 세게 나왔습니다.',
'tea_sketch_light':'책과 팔의 가장자리, 철사 고리에 작은 빛이 생겼습니다. 표지는 조금 어두워졌습니다.',
'tea_collar_cam':'가까운 깃이 커지고, 깃이 목을 감싼 모양이 보입니다.',
'tea_collar_light':'깃 아래에 그림자가 생겨 천의 두께가 보입니다. 얼굴과 목에도 명암이 생겼습니다.',
}
REDO='''haru_cord_emph haru_pocket_cam haru_pocket_emph haru_hem_cam haru_hem_light haru_sneaker_cam haru_sneaker_emph haru_sneaker_light
sia_bow_cam sia_bow_emph sia_cuff_cam sia_backbow_emph
moa_headband_cam moa_headband_emph moa_headband_light moa_bow_cam moa_bow_emph moa_button_emph moa_loafer_cam moa_loafer_emph moa_loafer_light
doc_teal_cam doc_teal_emph doc_teal_light doc_round_base doc_round_cam doc_round_emph doc_round_light doc_knot_emph doc_vest_cam doc_vest_emph
tea_pencil_cam tea_pencil_emph tea_pencil_light tea_sleeve_emph tea_sketch_emph tea_collar_emph'''.split()
