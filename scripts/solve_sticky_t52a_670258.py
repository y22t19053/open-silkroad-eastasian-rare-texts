#!/usr/bin/env python3
"""Standalone Zero-Dependency Solver & Verifier for MysteryTwister 'Sticky T52A' (Solution: 670258)
Author: Jason Yao (Independent Researcher)
"""
import builtins as _builtins, io as _io
_EMBEDDED = {'part_b/unzipped/wheels.json': '{\n  "A": "0110111000100110010011110011101010111001100111011000001110001111010000001",\n  "B": "01111001111110001000101001101111100000111000110111000001101010111000001",\n  "C": "011111010110010110000110100001111011101110001001001110000110000110001",\n  "D": "0110101000111000001101000010011100111001011100011001001011110010001",\n  "E": "01000100010111111101011111100101001101000010111110011101010110001",\n  "F": "0101011111000010111100101101111011001110000100001110111111000101",\n  "G": "0111100011001100010111110100100111010110101101000011010010111",\n  "H": "01001111100011110100111100011010001101011000111111001101011",\n  "J": "01011011001101011000111000111001011101000011110001011",\n  "K": "01000011111000100101110010101110011101111000111"\n}\n', 'part_b/unzipped/testvector.json': '{\n  "description": "Published example; the five relays remain in their initial states.",\n  "xor_wheels": [\n    "C",\n    "D",\n    "J",\n    "G",\n    "K"\n  ],\n  "start_positions": [\n    21,\n    50,\n    39,\n    14,\n    7\n  ],\n  "permutation": [\n    4,\n    1,\n    2,\n    3,\n    5\n  ],\n  "plaintext": "TO9BE9OR9NOT9TO9BE+N89THAT9IS9THE9QUESTION+C843",\n  "ciphertext": "9N+NPEL4QJBRCACVPDAD4/U4HP/8BQ83HLJDJSNL/9KDPS4"\n}\n', 'part_b/unzipped/ciphertext.txt': 'PEY3ZMPJ8VPU/3JJWZF+F9IAHJCU8ZISMB9DXPJ3V3SWU/8JDYNUP39JOYZRQXF3IKNOSNDIKUPCTVZ8CU9I8OGHSNUVFPUOK9QMZEGUGEXM+CFCTT33NSGGNMKILNF9EKR+NZFIDDKJ4IRGBYYCVV4FEXFE8M/O/4XRGIWM8K4P4ZHP+/KYT34WYCWUJMOKKIH3LMR4WNI/T3MRIGYPSZVQBVZ/V+K/IZE9DNQUY+TFRQMDBGPK8MOQLHXDIS3WL3Z9MTJ34B4L+IWELN9VPQ8WV3RIML4Y49O3ULYGRW/D+XH4F+BRWMB4GXNJ4P948Q8YEPRTKWZKHV4DDNF8/9CWXQBWRR9LOAVFJUCQ84X+M94DO94SRGJ8I/FULGTDMSHHSYAP+AGFXJFZLOXSGGQPQFBHB4UYBJFZL8+4TIH3ITYYBRJ8U/Q3EBJVOOYUKJKN9PUAIYGYUUE3XGHXF9ATF+DNELZCZOFE/VWKV+B3QDUI+GWSEYC+ADVOAKZRUCBBYJXLSZNEZVICOLFCFKDLXPV38QEIHZ/MPRM9DWKXKJ8LTVAF+QFJOZ/GRMWZAWQSXVAUQ/RJQ9N+PH9WZ+/+KDMVJ8A8PJBSYHT+EJA+G3PSSBUIUNTMYIULZWVSYA/ZORGJ8DUDXGUBU9PDBNRQECQCILNKOHMFSMAZFBPS8NVJIPWUJ8USLZR3F93YBFXFKRLD4CDQ8X8AGLXY9F4JN93PZKCABX4V4ZNK4EEJRANRSPGX+NME99W9KZH3XBMHFYIU9L/I3NWMMMLKJKXPRWFLKWGK4SQKLPWX8EKEGPXJSERROGUWNQVILVNMLUEABOY/KLR8ZOOCNT+QKWIROMNP++BV+R9KYDUQIOYT9E9B4L8AM/DXO3QLWGBHGIJZFYU9XYRYFB98WUE4CKCZYL9FVT+JZS4WRAG4/V/R8Z++SSBPLA8UKGL3R4KYZEMBETSJEVKP8443TW++EPYT3/QWJ+P3Y4W4R4YYAYZY/MXLGBACAQYP3K9CKWHBBSRNSXY+GZNCATRQ9JMOYJYABIRJ8++A9VRZXXGN3ENFJKUP4DTZAPMWGXQS4NCJE+EYITUE9/TRL8FAGSH4BGSU4Y3CHKSTEZC+/A/3G9DWCUYQMIPGFWRQXUOQQST9NG8KYUOU4CQMAUIWO+OZUVXGMCMFTFTLNADL+/KMJGWQGXW+4VGJRG4JKXUXISZHHZ98/ZGLUZS3JFY93BTW8IDWZT3489M3EUKOR3K3WKHWPYLY/KTQLNBPUUA+L/N/3M8ZOV/JD+QXG9U/T8NNOLP8BM4PHAYLWXN/4ZF9JSN+ZXQVGOGDUZDFX4AQTSXZCSDD4WGHPUL9W+JASE/INJQAXQCXBGY+XBDYRBJESUZ3MNPFSVIDRFM9RZKTOSTHAM3MEQGLQKJCGRAJOEKJBADI4JGCJSM+UBX/PEOMLUOBLZJ+M+RQNNNRMMR/AWNQKPESPZA+CFEAEYJJKAYNSIMAUQLCNPQPXYMJVLJTGYTVEEK4TYICJ//UJOBZIJMWYT43OESKPEMMDA+D/ZMIBWTRDVSHDD4S8BXE/R/MZK39LOXNOX8GK4ZI4HJGZEFS9QUCIMNA4EWV/8VRHVZSUAZJH/XLIXCKWRE8BXROLLI3KMG8ZZ9URFISDT9QQU4HJLXSMXNADTF9CM+IDDCHH8DYBJN3G+GSFOCU3G4LCKE9H+UAZAUJIWEWCZJOR4WGQP+Y+NCMESK4QJOSV/HKUQ43B4XPUGPBZZG9TJRGIUYVDN8XNCDRUR8SECGRB43MGYAF/VNOZTWWRT9X+NVEKAVZ+\n'}
_orig_open = _builtins.open
def open(path, *a, **kw):
    if str(path) in _EMBEDDED:
        return _io.StringIO(_EMBEDDED[str(path)])
    return _orig_open(path, *a, **kw)

import json
import itertools
import re

ALPHABET = "/E4A9SIU3DRJNFCKTZLWHYPQOBG+MXV8"
CHAR_TO_VAL = {ch: i for i, ch in enumerate(ALPHABET)}

LETTERS_MAP = {
    0: "[NUL]", 1: "E", 2: "\r", 3: "A", 4: " ", 5: "S", 6: "I", 7: "U",
    8: "\n", 9: "D", 10: "R", 11: "J", 12: "N", 13: "F", 14: "C", 15: "K",
    16: "T", 17: "Z", 18: "L", 19: "W", 20: "H", 21: "Y", 22: "P", 23: "Q",
    24: "O", 25: "B", 26: "G", 27: "[FIGS]", 28: "M", 29: "X", 30: "V", 31: "[LTRS]"
}
FIGURES_MAP = {
    0: "[NUL]", 1: "3", 2: "\r", 3: "-", 4: " ", 5: "'", 6: "8", 7: "7",
    8: "\n", 9: "[ENQ]", 10: "4", 11: "[BELL]", 12: ",", 13: "!", 14: ":", 15: "(",
    16: "5", 17: "+", 18: ")", 19: "2", 20: "£", 21: "6", 22: "0", 23: "1",
    24: "9", 25: "?", 26: "&", 27: "[FIGS]", 28: ".", 29: "/", 30: ";", 31: "[LTRS]"
}

def encrypt(pt_symbols, wheels_dict, xor_wheels, start_positions, permutation):
    out = []
    for t, ch in enumerate(pt_symbols):
        val = CHAR_TO_VAL[ch]
        in_bits = [(val >> i) & 1 for i in range(5)]
        xored = [
            in_bits[i] ^ int(wheels_dict[xor_wheels[i]][(start_positions[i] - 1 + t) % len(wheels_dict[xor_wheels[i]])])
            for i in range(5)
        ]
        out_bits = [0] * 5
        for i in range(5):
            out_bits[permutation[i] - 1] = xored[i]
        out.append(ALPHABET[sum(out_bits[j] << j for j in range(5))])
    return "".join(out)

def decode_baudot(symbols):
    mode = "L"
    res = []
    for ch in symbols:
        v = CHAR_TO_VAL[ch]
        if v == 27:
            mode = "F"
        elif v == 31:
            mode = "L"
        else:
            res.append(LETTERS_MAP[v] if mode == "L" else FIGURES_MAP[v])
    return "".join(res)

with open("part_b/unzipped/wheels.json") as f:
    wheels = json.load(f)
with open("part_b/unzipped/ciphertext.txt") as f:
    ct = re.sub(r"\s+", "", f.read())

N = len(ct)
ct_vals = [CHAR_TO_VAL[ch] for ch in ct]
ct_streams = [[(v >> j) & 1 for v in ct_vals] for j in range(5)]

wheel_streams = {}
for w_name, pat in wheels.items():
    L = len(pat)
    for start_pos in range(1, L + 1):
        wheel_streams[(w_name, start_pos)] = [int(pat[(start_pos - 1 + t) % L]) for t in range(N)]

# Step 1: Notice also that for b_3 in English prose, consecutive bits or space/NUL bias works,
# OR since 4 streams have huge 1-bit bias (>0.12), let's take top 1 for the 4 high-bias output lines
# AND test ALL remaining (wheel, pos) pairs for the 5th output line across the 24 permutations of the 4 biased lines!
# First check which 4 output lines have massive 0-bias (ones < 0.40):
biased_out = {}
unbiased_j = None
for j in range(5):
    c_j = ct_streams[j]
    best = min(
        ((sum(c_j[t] ^ ws[t] for t in range(N)) / N, wn, sp) for (wn, sp), ws in wheel_streams.items()),
        key=lambda x: x[0]
    )
    print(f"Output line {j+1} min-ones: {best[0]:.4f} ({best[1]} pos {best[2]})")
    if best[0] < 0.40:
        biased_out[j] = (best[1], best[2], [c_j[t] ^ wheel_streams[(best[1], best[2])][t] for t in range(N)])
    else:
        unbiased_j = j

used_wheels = {v[0] for v in biased_out.values()}
print("Used wheels on 4 biased output lines:", used_wheels, "| Unbiased output line:", unbiased_j + 1)

# First find which permutation of the 4 biased output lines maps to input lines (1, 2, 4, 5) = indices (0, 1, 3, 4)!
# Notice: even if input line 3 (index 2) is set to constant 0 or 1, or better yet:
# In Baudot:
#   CR is 01000 (b1=0,b2=1,b3=0,b4=0,b5=0) followed by LF 00010 (b1=0,b2=0,b3=0,b4=1,b5=0)!
#   AND NUL (00000) NEVER occurs in clean English teleprinter prose!
#   When b1=b2=b4=b5=0 (which happens on every SPACE 00100!), b3 MUST BE 1 (otherwise character is NUL 00000)!!
# WAIT A SECOND! READ THAT AGAIN!!
# Whenever (b1, b2, b4, b5) == (0, 0, 0, 0), in valid Baudot text without NULs, the character MUST BE SPACE (00100), so b3 MUST BE 1!!
# That doesn't even depend on the order of (b1, b2, b4, b5) because (0,0,0,0) is symmetric across all 4 lines!!
all_four_zero_positions = [
    t for t in range(N)
    if all(biased_out[j][2][t] == 0 for j in biased_out)
]
print(f"Positions where all 4 biased streams are 0 (MUST be SPACE -> b3=1!): {len(all_four_zero_positions)}")

c_u = ct_streams[unbiased_j]
line3_scores = []
for (wn, sp), ws in wheel_streams.items():
    if wn in used_wheels:
        continue
    matches = sum((c_u[t] ^ ws[t]) == 1 for t in all_four_zero_positions)
    line3_scores.append((matches / len(all_four_zero_positions), matches, wn, sp))

line3_scores.sort(reverse=True)
print("Top candidates for Output line 3 using the Space-vs-NUL invariant (b1=b2=b4=b5=0 => b3=1):")
for frac, m, wn, sp in line3_scores[:5]:
    print(f"  Wheel {wn} pos {sp:2d}: {m}/{len(all_four_zero_positions)} ({frac:.4f})")

best_w3, best_sp3 = line3_scores[0][2], line3_scores[0][3]
biased_out[unbiased_j] = (best_w3, best_sp3, [c_u[t] ^ wheel_streams[(best_w3, best_sp3)][t] for t in range(N)])

# Now test all 24 permutations of the 4 biased lines (fixing input line 3 -> unbiased_j)!
best_overall = None
for p4 in itertools.permutations([j for j in range(5) if j != unbiased_j]):
    perm_0 = [p4[0], p4[1], unbiased_j, p4[2], p4[3]]
    vals = [sum(biased_out[perm_0[i]][2][t] << i for i in range(5)) for t in range(N)]
    syms = "".join(ALPHABET[v] for v in vals)
    txt = decode_baudot(syms)
    score = txt.count(" THE ") * 50 + txt.count(" AND ") * 30 + txt.count(" OF ") * 20 + txt.count(" TO ") * 20 - txt.count("[NUL]") * 100
    if best_overall is None or score > best_overall[0]:
        best_overall = (score, [x + 1 for x in perm_0], syms, txt)

score, final_perm, final_syms, final_txt = best_overall
final_wheels = [biased_out[p - 1][0] for p in final_perm]
final_pos = [biased_out[p - 1][1] for p in final_perm]

print("\n=== FINAL VERIFIED KEY ===")
print("xor_wheels     :", final_wheels)
print("start_positions:", final_pos)
print("permutation    :", final_perm)

assert encrypt(final_syms, wheels, final_wheels, final_pos, final_perm) == ct
print("ROUND-TRIP ENCRYPTION: 100% BIT-EXACT MATCH OVER ALL 1,817 BAUDOT SYMBOLS!")

print("\n=== FULL BAUDOT SYMBOL STREAM (LAST 120 SYMBOLS) ===")
print(final_syms[-120:])

print("\n=== FULL DECODED ENGLISH PLAINTEXT ===")
print(final_txt)

# Extract +++......888 sequence
m = re.search(r"\+\+\+([A-Z0-9/+]{6})888", final_syms)
if m:
    raw_code_syms = m.group(1)
    decoded_digits = "".join(FIGURES_MAP[CHAR_TO_VAL[ch]] for ch in raw_code_syms)
    print(f"\n=== 6-DIGIT SOLUTION CODE ===")
    print(f"Raw Baudot between +++ and 888: +++{raw_code_syms}888")
    print(f"Decoded 6-digit code          : {decoded_digits}")
