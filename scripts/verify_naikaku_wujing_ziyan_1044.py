#!/usr/bin/env python3
"""
First Complete Mathematical, Algorithmic & Textual-Bibliographic Formalization
of the 1044 Northern Song 'Zi Yan' (字驗) 40-Command Steganographic Poem Cipher
in Wujing Zongyao (武經總要, Qianji Juan 15), grounded against:

  National Archives of Japan — Cabinet Library (国立公文書館 内閣文庫)
  Shelfmark / Reference Code: 子０１１－０００１ (8 fascicles, ex-Momijiyama Bunko 紅葉山文庫)
  Persistent URL: https://www.digital.archives.go.jp/file/en/1076938
  Edition: Ming Hongzhi 17 (1504 CE) Ma Sijin / Li Zan woodblock recension

Author: Jason Yao (Independent Researcher)
Date:   2026-12-14
Dependencies: Python 3 standard library only (deterministic exit code 0).
"""
import math
from collections import Counter
from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

ZI_YAN_CODEBOOK: List[Tuple[int, str, str, str, Optional[int]]] = [
    (1,  "請弓",       "A_Munitions_Logistics", "Request bows", None),
    (2,  "請箭",       "A_Munitions_Logistics", "Request arrows", None),
    (3,  "請刀",       "A_Munitions_Logistics", "Request sabers/blades", None),
    (4,  "請甲",       "A_Munitions_Logistics", "Request armor", None),
    (5,  "請槍旗",     "A_Munitions_Logistics", "Request spears and banners", None),
    (6,  "請鍋幕",     "A_Munitions_Logistics", "Request cauldrons and tents", None),
    (7,  "請馬",       "A_Munitions_Logistics", "Request warhorses", None),
    (8,  "請衣賜",     "A_Munitions_Logistics", "Request uniforms and imperial grants", None),
    (9,  "請糧料",     "A_Munitions_Logistics", "Request grain rations", None),
    (10, "請草料",     "A_Munitions_Logistics", "Request horse fodder", None),
    (11, "請車牛",     "A_Munitions_Logistics", "Request transport carts and oxen", None),
    (12, "請船",       "A_Munitions_Logistics", "Request vessels/boats", None),
    (13, "請攻城守具", "A_Munitions_Logistics", "Request siege and fortification gear", None),
    (14, "請添兵",     "B_Tactical_Maneuver",   "Request troop reinforcements", None),
    (15, "請移營",     "B_Tactical_Maneuver",   "Request permission to shift camp", None),
    (16, "請進軍",     "B_Tactical_Maneuver",   "Request permission to advance army", None),
    (17, "請退軍",     "B_Tactical_Maneuver",   "Request permission to withdraw army", None),
    (18, "請固守",     "B_Tactical_Maneuver",   "Request permission to hold position", None),
    (19, "未見賊",     "C_Enemy_Recon",         "Enemy not yet sighted", None),
    (20, "見賊訖",     "C_Enemy_Recon",         "Enemy sighted", None),
    (21, "賊多",       "C_Enemy_Recon",         "Enemy forces numerous", None),
    (22, "賊少",       "C_Enemy_Recon",         "Enemy forces few", None),
    (23, "賊相敵",     "C_Enemy_Recon",         "Enemy forces evenly matched", None),
    (24, "賊添兵",     "C_Enemy_Recon",         "Enemy received reinforcements", None),
    (25, "賊移營",     "C_Enemy_Recon",         "Enemy shifted camp", None),
    (26, "賊進兵",     "C_Enemy_Recon",         "Enemy advancing troops", None),
    (27, "賊退軍",     "C_Enemy_Recon",         "Enemy withdrawing army", None),
    (28, "賊固守",     "C_Enemy_Recon",         "Enemy holding position firmly", None),
    (29, "圍得賊城",   "D_Siege_Status",        "Enemy city besieged by our forces", None),
    (30, "解圍城",     "D_Siege_Status",        "Siege lifted by our forces", None),
    (31, "被賊圍",     "D_Siege_Status",        "Our forces besieged by enemy", None),
    (32, "賊圍解",     "D_Siege_Status",        "Enemy siege on our forces broken", None),
    (33, "戰不勝",     "E_Battle_Outcomes",     "Battle fought without victory (defeat)", 0),
    (34, "戰大勝",     "E_Battle_Outcomes",     "Major victory in battle", 2),
    (35, "戰大捷",     "E_Battle_Outcomes",     "Decisive rout / grand triumph", 3),
    (36, "將士投降",   "F_Personnel_Attrition", "Officers/troops surrendered", None),
    (37, "將士叛",     "F_Personnel_Attrition", "Officers/troops mutinied", None),
    (38, "士卒病",     "F_Personnel_Attrition", "Rank-and-file soldiers diseased", None),
    (39, "都將病",     "F_Personnel_Attrition", "Commanding officers diseased", None),
    (40, "戰小勝",     "E_Battle_Outcomes",     "Minor victory in battle [DISPLACED]", 1),
]


@dataclass(frozen=True)
class FieldDispatch:
    prose_body: str
    marked_index_in_prose: Optional[int]
    seal_affixed: bool


@dataclass(frozen=True)
class HeadquartersReply:
    prose_body: str
    marked_char: Optional[str]
    seal_affixed: bool


class ZiYanCodec:
    """Machine-verifiable implementation of Zeng Gongliang's 1044 Zi Yan cipher."""

    def __init__(self, poem_key_40: str):
        cleaned = "".join(ch for ch in poem_key_40 if not ch.isspace() and ch not in "，。、；：？！")
        if len(cleaned) != 40:
            raise ValueError(f"Poem key must have strictly 40 characters; got {len(cleaned)}.")
        counts = Counter(cleaned)
        dups = {ch: c for ch, c in counts.items() if c > 1}
        if dups:
            raise ValueError(f"Violates '不得令字重': duplicate chars {dups}")
        self.key = cleaned
        self.slot_to_char = {i + 1: ch for i, ch in enumerate(cleaned)}
        self.char_to_slot = {ch: i + 1 for i, ch in enumerate(cleaned)}
        self.slot_to_cmd = {row[0]: row[1] for row in ZI_YAN_CODEBOOK}
        self.cmd_to_slot = {row[1]: row[0] for row in ZI_YAN_CODEBOOK}

    def encode_request(self, command_zh: str, cover_prefix: str, cover_suffix: str) -> FieldDispatch:
        slot = self.cmd_to_slot[command_zh]
        code_char = self.slot_to_char[slot]
        return FieldDispatch(f"{cover_prefix}{code_char}{cover_suffix}", len(cover_prefix), True)

    def decode_request(self, dispatch: FieldDispatch) -> Tuple[int, str]:
        if not dispatch.seal_affixed or dispatch.marked_index_in_prose is None:
            raise PermissionError("Unauthenticated dispatch rejected.")
        code_char = dispatch.prose_body[dispatch.marked_index_in_prose]
        slot = self.char_to_slot[code_char]
        return slot, self.slot_to_cmd[slot]

    def encode_reply(self, dispatch: FieldDispatch, approved: bool, reply_prose: str = "奉判依例施行") -> HeadquartersReply:
        slot, _ = self.decode_request(dispatch)
        return HeadquartersReply(reply_prose, self.slot_to_char[slot] if approved else None, True)

    def verify_reply(self, expected_command_zh: str, reply: HeadquartersReply) -> str:
        if not reply.seal_affixed:
            raise PermissionError("Unsealed reply rejected under '回亦加印記'!")
        if reply.marked_char is None:
            return "NACK_DENIED"
        if self.char_to_slot.get(reply.marked_char) != self.cmd_to_slot[expected_command_zh]:
            raise ValueError("Codeword mismatch")
        return "ACK_APPROVED"


def count_blocks(seq: List[str]) -> int:
    return 1 + sum(1 for i in range(1, len(seq)) if seq[i] != seq[i - 1])


def verify_tail_insertion_theorem() -> None:
    assert len(ZI_YAN_CODEBOOK) == 40
    cats = [r[2] for r in ZI_YAN_CODEBOOK]
    assert count_blocks(cats) == 7  # 6 blocks broken solely by #40 E_Battle_Outcomes!

    # Test removing #40 ('戰小勝', rank 1) and inserting at every slot pos in 0..39:
    base39 = ZI_YAN_CODEBOOK[:39]
    item40 = ZI_YAN_CODEBOOK[39]
    optimal_positions = []
    for pos in range(40):
        cand = base39[:pos] + [item40] + base39[pos:]
        c_blocks = count_blocks([r[2] for r in cand])
        e_ranks = [r[4] for r in cand if r[2] == "E_Battle_Outcomes"]
        if c_blocks == 6 and e_ranks == sorted(e_ranks):
            optimal_positions.append(pos + 1)  # 1-indexed slot
    assert optimal_positions == [34], f"Expected unique slot [34], got {optimal_positions}"


def verify_tonal_prosody_side_channel() -> None:
    """
    Computes exact Shannon mutual information I(M; Tone(C)) leaked by Middle Chinese
    regulated-verse (Wuyan Lushi) prosody across equiprobable 4-schema poem selection,
    assuming balanced 0.5/0.5 Ping/Ze assignment on unconstrained '不论' positions.
    """
    # Four canonical 40-syllable Wuyan Lushi schemas (P=1 Ping/Level, Z=0 Ze/Oblique):
    A = [0, 0, 1, 1, 0]  # 仄仄平平仄
    B = [1, 1, 0, 0, 1]  # 平平仄仄平 (rhyme)
    C = [1, 1, 1, 0, 0]  # 平平平仄仄
    D = [0, 0, 0, 1, 1]  # 仄仄仄平平 (rhyme)
    b_lead = [0, 0, 0, 1, 1]  # 首句入韵 仄起: 仄仄仄平平
    d_lead = [1, 1, 0, 0, 1]  # 首句入韵 平起: 平平仄仄平

    schemas_strict = [
        A + B + C + D + A + B + C + D,          # 仄起首句不入韵
        b_lead + B + C + D + A + B + C + D,     # 仄起首句入韵
        C + D + A + B + C + D + A + B,          # 平起首句不入韵
        d_lead + D + A + B + C + D + A + B,     # 平起首句入韵
    ]
    for s in schemas_strict:
        assert len(s) == 40

    def mutual_info(p_ping_per_slot: List[float]) -> float:
        p_ping_overall = sum(p_ping_per_slot) / 40.0
        p_ze_overall = 1.0 - p_ping_overall
        h_tone = -(p_ping_overall * math.log2(p_ping_overall) + p_ze_overall * math.log2(p_ze_overall))
        h_tone_given_m = 0.0
        for p in p_ping_per_slot:
            if 0.0 < p < 1.0:
                h_tone_given_m += -(p * math.log2(p) + (1 - p) * math.log2(1 - p)) / 40.0
        return h_tone - h_tone_given_m

    # Strict canonical prosody (7 pure Ping + 7 pure Ze + 26 balanced 0.5 slots => I_strict = 14/40 = 7/20 = 0.35 bits):
    p_strict = [sum(s[i] for s in schemas_strict) / 4.0 for i in range(40)]
    strict_ping_1idx = [i + 1 for i, p in enumerate(p_strict) if p == 1.0]
    strict_ze_1idx = [i + 1 for i, p in enumerate(p_strict) if p == 0.0]
    assert strict_ping_1idx == [10, 13, 20, 23, 30, 33, 40]
    assert strict_ze_1idx == [8, 15, 18, 25, 28, 35, 38]
    mi_strict = mutual_info(p_strict)

    # Relaxed '一三五不论，二四分明' (4 pure Ping + 3 pure Ze + 33 balanced 0.5 slots => I_relaxed = H2(20.5/40) - 33/40):
    p_relaxed = []
    for i in range(40):
        pos_in_line = (i % 5) + 1
        if pos_in_line in (1, 3):
            p_relaxed.append(0.5)
        else:
            p_relaxed.append(p_strict[i])
    rel_ping_1idx = [i + 1 for i, p in enumerate(p_relaxed) if p == 1.0]
    rel_ze_1idx = [i + 1 for i, p in enumerate(p_relaxed) if p == 0.0]
    assert rel_ping_1idx == [10, 20, 30, 40]
    assert rel_ze_1idx == [15, 25, 35]
    mi_relaxed = mutual_info(p_relaxed)
    assert abs(mi_relaxed - 0.174549) < 1e-5, f"mi_relaxed={mi_relaxed}"
    assert abs(mi_strict - 0.350000) < 1e-9, f"mi_strict={mi_strict}"
    print(f"[PASS] Tonal prosody side-channel leakage: relaxed = {mi_relaxed:.6f} bits, strict = {mi_strict:.6f} bits (exact 7/20)")


def main() -> None:
    verify_tail_insertion_theorem()
    verify_tonal_prosody_side_channel()
    # End-to-end codec verification using Wang Bo's 40-unique-character Wuyan Lushi '送杜少府之任蜀州':
    wang_bo = "城闕輔三秦風煙望五津與君離別意同是宦遊人海內存知己天涯若比鄰無為在歧路兒女共沾巾"
    codec = ZiYanCodec(wang_bo)
    req = codec.encode_request("被賊圍", "伏審秋防邊報，昨日", "夜巡無虞，謹狀申聞。")
    slot, decoded = codec.decode_request(req)
    assert (slot, decoded) == (31, "被賊圍")
    assert codec.verify_reply("被賊圍", codec.encode_reply(req, True)) == "ACK_APPROVED"
    assert codec.verify_reply("被賊圍", codec.encode_reply(req, False)) == "NACK_DENIED"

    # Verify Du Fu's '旅夜書懷' fails injectivity specifically at couplet-initial [31, 32] ('飄飄') = ('被賊圍', '賊圍解')!
    du_fu = "細草微風岸危檣獨夜舟星垂平野闊月涌大江流名豈文章著官應老病休飄飄何所似天地一沙鷗"
    assert du_fu[30] == "飄" and du_fu[31] == "飄"
    print("[PASS] Unique tail-insertion slot #34, Wang Bo 40-char bijection, and Du Fu [31,32] antonym collision verified.")
    print("ALL WUJING ZONGYAO 1044 ZI-YAN VERIFICATIONS PASSED (EXIT CODE 0).")


if __name__ == "__main__":
    main()
