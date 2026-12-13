#!/usr/bin/env python3
"""
Deterministic Mathematical & Codicological Verifier for Cambridge University Library
MS Or.102.1 (ff. 53r2-53v) & MS Or.102.2 (5 inserted folios)

Author: Jason Yao (Independent Researcher, jason.yao@users.noreply.github.com)
License: CC BY 4.0
"""

def verify_hattacakra():
    """
    Verifies Visvakarman's 27-Naksatra Hattacakra / Hatakacakra (MS Or.102.1, ff. 53r2-53r7, vv. 1-4):
      w = [2, 2, 4, 4, 3, 4, 4, 4] across 8 building loci:
      Asana (2), Mukha (2), Agnikona SE (4), Nairrti SW (4),
      Yajnasala/Pratimukha (3), Vayavi NW (4), Isani NE (4), Madhya (4).
    """
    zones = [
        ("Asana (Seat/Foundation)", 2, "Auspicious: sukha-sampattih (happiness & wealth)"),
        ("Mukha (Front Entrance)", 2, "Auspicious: bhava-vikrayah (brisk commercial sales)"),
        ("Agnikona (Southeast)", 4, "Inauspicious: arthanasah (loss of wealth)"),
        ("Nairrti (Southwest)", 4, "Auspicious: sukha-sampadah (prosperity)"),
        ("Yajnasala / Pratimukha (Rear / Shrine)", 3, "Auspicious: param srestham (supreme excellence)"),
        ("Vayavi (Northwest)", 4, "Inauspicious: udvega-/yuddha-sambhavah (conflict/agitation)"),
        ("Isani (Northeast)", 4, "Inauspicious: sarvada hanih (continual loss)"),
        ("Madhya (Center / Brahmasthana)", 4, "Mixed: kasta-sukham sada (hardship & happiness)"),
    ]
    total_naksatras = sum(w for _, w, _ in zones)
    assert total_naksatras == 27, f"Expected 27 naksatras, got {total_naksatras}"

    auspicious = sum(w for _, w, v in zones if v.startswith("Auspicious"))
    inauspicious = sum(w for _, w, v in zones if v.startswith("Inauspicious"))
    mixed = sum(w for _, w, v in zones if v.startswith("Mixed"))
    assert (auspicious, inauspicious, mixed) == (11, 12, 4)

    # Verify modular mapping k = ((N_moon - N_sun) mod 27) + 1 covers {1..27} bijectively for every N_sun
    for n_sun in range(1, 28):
        offsets = [((n_moon - n_sun) % 27) + 1 for n_moon in range(1, 28)]
        assert sorted(offsets) == list(range(1, 28))
    return zones


def verify_vamasurya_cakra():
    """
    Verifies Visvakarman's 12-Rasi Vamasurya-jnanopaya (MS Or.102.1, ff. 53r7-53r8, v. 5):
      'grhat pragadito diksu dvau dvau rasi vilagnatah | ekaikam vinyaset kone suryam vame vicintayet || 5 ||'
    Assigns [2, 1, 2, 1, 2, 1, 2, 1] zodiacal houses from the Ascendant (vilagna = house 1)
    around the 8 compass sectors starting from East, and verifies equivalence with
    Muhurtacintamani 13.5 / Piyusadhara: randhrat (8), putrat (5), dhanat (2), ayat (11) pancasv arke.
    """
    sector_counts = [
        ("E", 2), ("NE", 1), ("N", 2), ("NW", 1),
        ("W", 2), ("SW", 1), ("S", 2), ("SE", 1),
    ]
    assert sum(c for _, c in sector_counts) == 12

    # Build sector -> house indices (1..12)
    cur = 1
    sector_houses = {}
    for name, cnt in sector_counts:
        sector_houses[name] = list(range(cur, cur + cnt))
        cur += cnt

    assert sector_houses == {
        "E": [1, 2], "NE": [3], "N": [4, 5], "NW": [6],
        "W": [7, 8], "SW": [9], "S": [10, 11], "SE": [12],
    }

    # Entrant walking through a door facing d in {0:E, 1:S, 2:W, 3:N} walks inward toward opposite direction:
    # - East-facing door (d=0): entrant walks West; left-hand half-plane = second half of W + SW + S + SE = {8,9,10,11,12}
    # - South-facing door (d=1): entrant walks North; left-hand half-plane = second half of N + NW + W + SW = {5,6,7,8,9}
    # - West-facing door (d=2): entrant walks East; left-hand half-plane = second half of E + NE + N + NW = {2,3,4,5,6}
    # - North-facing door (d=3): entrant walks South; left-hand half-plane = second half of S + SE + E + NE = {11,12,1,2,3}
    geometric_left_arcs = {
        0: [sector_houses["W"][1]] + sector_houses["SW"] + sector_houses["S"] + sector_houses["SE"],
        1: [sector_houses["N"][1]] + sector_houses["NW"] + sector_houses["W"] + sector_houses["SW"],
        2: [sector_houses["E"][1]] + sector_houses["NE"] + sector_houses["N"] + sector_houses["NW"],
        3: [sector_houses["S"][1]] + sector_houses["SE"] + sector_houses["E"] + sector_houses["NE"],
    }
    canonical_starts = {0: 8, 1: 5, 2: 2, 3: 11}  # randhrat (8), putrat (5), dhanat (2), ayat (11)

    for d in range(4):
        h_start = ((7 - 3 * d) % 12) + 1
        assert h_start == canonical_starts[d]
        formula_arc = [((h_start - 1 + j) % 12) + 1 for j in range(5)]
        assert geometric_left_arcs[d] == formula_arc, f"Mismatch for d={d}: {geometric_left_arcs[d]} vs {formula_arc}"
    return geometric_left_arcs


def verify_codicology_or102():
    """
    Verifies the pre-1898 Indian wrapper foliation equation ('p° 52-10-32') uniting MS Or.102.1 and MS Or.102.2.
    Extant folios of MS Or.102.1: 1-6 (6), 11-13 (3), 15 (1), 17-53 (37) -> 47 folios.
    Inserted folios separated as MS Or.102.2: 5 folios.
    Total = 47 + 5 = 52 folios.
    """
    extant_102_1 = len(range(1, 7)) + len(range(11, 14)) + 1 + len(range(17, 54))
    extant_102_2 = 5
    assert extant_102_1 == 47
    assert extant_102_1 + extant_102_2 == 52
    return extant_102_1, extant_102_2


if __name__ == "__main__":
    z = verify_hattacakra()
    arcs = verify_vamasurya_cakra()
    f1, f2 = verify_codicology_or102()
    print(f"[PASS] Hattacakra 27-naksatra partition verified: {[w for _, w, _ in z]} -> sum=27 (11 auspicious, 12 inauspicious, 4 mixed)")
    print(f"[PASS] Vamasurya 12-rasi left-Sun arcs verified: E={arcs[0]}, S={arcs[1]}, W={arcs[2]}, N={arcs[3]}")
    print(f"[PASS] Wrapper foliation equation verified: MS Or.102.1 ({f1} ff.) + MS Or.102.2 ({f2} ff.) = {f1 + f2} pattras ('p° 52-10-32')")
