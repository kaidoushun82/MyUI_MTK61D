import re

MTK_BENGALI_STD_CHARACTERS = [
    ["s_danda", 0x0964], \
    ["s_ddanda", 0x0965], \
    ["s_chandra_bindu", 0x981], \
    ["s_anusvara", 0x982], \
    ["s_visarga", 0x983], \
    ["iv_a", 0x985], \
    ["iv_aa", 0x986], \
    ["iv_i", 0x987], \
    ["iv_ii", 0x988], \
    ["iv_u", 0x989], \
    ["iv_uu", 0x98a], \
    ["iv_vr", 0x98b], \
    ["iv_vl", 0x98c], \
    ["iv_e", 0x98f], \
    ["iv_ai", 0x990], \
    ["iv_o", 0x993], \
    ["iv_au", 0x994], \
    ["c_ka", 0x995], \
    ["c_kha", 0x996], \
    ["c_ga", 0x997], \
    ["c_gha", 0x998], \
    ["c_nga", 0x999], \
    ["c_ca", 0x99a], \
    ["c_cha", 0x99b], \
    ["c_ja", 0x99c], \
    ["c_jha", 0x99d], \
    ["c_nya", 0x99e], \
    ["c_tta", 0x99f], \
    ["c_ttha", 0x9a0], \
    ["c_dda", 0x9a1], \
    ["c_ddha", 0x9a2], \
    ["c_nna", 0x9a3], \
    ["c_ta", 0x9a4], \
    ["c_tha", 0x9a5], \
    ["c_da", 0x9a6], \
    ["c_dha", 0x9a7], \
    ["c_na", 0x9a8], \
    ["c_pa", 0x9aa], \
    ["c_pha", 0x9ab], \
    ["c_ba", 0x9ac], \
    ["c_bha", 0x9ad], \
    ["c_ma", 0x9ae], \
    ["c_ya", 0x9af], \
    ["c_ra", 0x9b0], \
    ["c_la", 0x9b2], \
    ["c_sha", 0x9b6], \
    ["c_ssa", 0x9b7], \
    ["c_sa", 0x9b8], \
    ["c_ha", 0x9b9], \
    ["s_nukta", 0x9bc], \
    ["s_avagrah", 0x9bd], \
    ["dv_aa", 0x9be], \
    ["dv_i", 0x9bf], \
    ["dv_ii", 0x9c0], \
    ["dv_u", 0x9c1], \
    ["dv_uu", 0x9c2], \
    ["dv_vr", 0x9c3], \
    ["dv_vrr", 0x9c4], \
    ["dv_e", 0x9c7], \
    ["dv_ai", 0x9c8], \
    ["dv_o", 0x9cb], \
    ["dv_au", 0x9cc], \
    ["s_halant", 0x9cd], \
    ["ad_ta", 0x9ce], \
    ["ad_au", 0x9d7], \
    ["c_rra", 0x9dc], \
    ["c_rha", 0x9dd], \
    ["c_yya", 0x9df], \
    ["c_vrr", 0x9e0], \
    ["c_vll", 0x9e1], \
    ["s_vrr", 0x9e2], \
    ["s_vll", 0x9e3], \
    ["s_danda", 0x9e4], \
    ["s_ddanda", 0x9e5], \
    ["d_zero", 0x9e6], \
    ["d_one", 0x9e7], \
    ["d_two", 0x9e8], \
    ["d_three", 0x9e9], \
    ["d_four", 0x9ea], \
    ["d_five", 0x9eb], \
    ["d_six", 0x9ec], \
    ["d_seven", 0x9ed], \
    ["d_eight", 0x9ee], \
    ["d_nine", 0x9ef], \
    ["c_mra", 0x9f0], \
    ["c_lra", 0x9f1], \
    ["os_rupee", 0x9f2], \
    ["c_rupee_sign", 0x9f3], \
    ["c_curone", 0x9f4], \
    ["c_curtwo", 0x9f5], \
    ["c_curthree", 0x9f6], \
    ["c_curfour", 0x9f7], \
    ["os_curlessden", 0x9f8], \
    ["os_curdensixteen", 0x9f9], \
    ["os_isshar", 0x9fa],
]

MTK_BENGALI_LIGATURED_CHARACTERS = [
    ["l_ka_ka", 0xea00], \
    ["l_nga_ka", 0xea01], \
    ["l_la_ka", 0xea02], \
    ["l_ssa_ka", 0xea03], \
    ["l_sa_ka", 0xea04], \
    ["l_nga_kha", 0xea05], \
    ["l_sa_kha", 0xea06], \
    ["l_nga_ga", 0xea07], \
    ["l_la_ga", 0xea08], \
    ["l_ga_ga", 0xea09], \
    ["l_ca_ca", 0xea0a], \
    ["l_nya_ca", 0xea0b], \
    ["l_sha_ca", 0xea0c], \
    ["l_ca_cha", 0xea0d], \
    ["l_nya_cha", 0xea0e], \
    ["l_sha_cha", 0xea0f], \
    ["l_nya_ja", 0xea10], \
    ["l_ba_ja", 0xea11], \
    ["l_ja_jha", 0xea12], \
    ["l_nya_jha", 0xea13], \
    ["l_ja_nya", 0xea14], \
    ["l_ca_nya", 0xea15], \
    ["l_ka_tta", 0xea16], \
    ["l_tta_tta", 0xea17], \
    ["l_nna_tta", 0xea18], \
    ["l_na_tta", 0xea19], \
    ["l_pa_tta", 0xea1a], \
    ["l_la_tta", 0xea1b], \
    ["l_ssa_tta", 0xea1c], \
    ["l_sa_tta", 0xea1d], \
    ["l_nna_ttha", 0xea1e], \
    ["l_na_ttha", 0xea1f], \
    ["l_ssa_ttha", 0xea20], \
    ["l_dda_dda", 0xea21], \
    ["l_nna_dda", 0xea22], \
    ["l_na_dda", 0xea23], \
    ["l_la_dda", 0xea24], \
    ["l_nna_ddha", 0xea25], \
    ["l_na_ddha", 0xea26], \
    ["l_nna_nna", 0xea27], \
    ["l_ssa_nna", 0xea28], \
    ["l_ha_nna", 0xea29], \
    ["l_ka_ta", 0xea2a], \
    ["l_ta_ta", 0xea2b], \
    ["l_na_ta", 0xea2c], \
    ["l_pa_ta", 0xea2d], \
    ["l_sa_ta", 0xea2e], \
    ["l_ta_tha", 0xea2f], \
    ["l_na_tha", 0xea30], \
    ["l_sa_tha", 0xea31], \
    ["l_da_da", 0xea32], \
    ["l_na_da", 0xea33], \
    ["l_ba_da", 0xea34], \
    ["l_ga_dha", 0xea35], \
    ["l_da_dha", 0xea36], \
    ["l_na_dha", 0xea37], \
    ["l_ba_dha", 0xea38], \
    ["l_ga_na", 0xea39], \
    ["l_gha_na", 0xea3a], \
    ["l_ta_na", 0xea3b], \
    ["l_dha_na", 0xea3c], \
    ["l_na_na", 0xea3d], \
    ["l_pa_na", 0xea3e], \
    ["l_ma_na", 0xea3f], \
    ["l_sha_na", 0xea40], \
    ["l_sa_na", 0xea41], \
    ["l_ha_na", 0xea42], \
    ["l_pa_pa", 0xea43], \
    ["l_la_pa", 0xea44], \
    ["l_ssa_pa", 0xea45], \
    ["l_sa_pa", 0xea46], \
    ["l_ma_pha", 0xea47], \
    ["l_la_pha", 0xea48], \
    ["l_ssa_pha", 0xea49], \
    ["l_sa_pha", 0xea4a], \
    ["l_ya", 0xea4b], \
    ["l_nga_ba", 0xea4c], \
    ["l_ja_ra", 0xea4d], \
    ["l_nna_ra", 0xea4e], \
    ["l_ja_ba", 0xea4f], \
    ["l_cha_ra", 0xea50], \
    ["l_tha_ba", 0xea51], \
    ["l_da_ba", 0xea52], \
    ["l_dha_ba", 0xea53], \
    ["l_na_ba", 0xea54], \
    ["l_ba_ba", 0xea55], \
    ["l_ma_ba", 0xea56], \
    ["l_la_ba", 0xea57], \
    ["l_sha_ba", 0xea58], \
    ["l_sa_ba", 0xea59], \
    ["l_ha_ba", 0xea5a], \
    ["l_ca_ba", 0xea5b], \
    ["l_dda_ba", 0xea5c], \
    ["l_ma_bha", 0xea5d], \
    ["l_da_bha", 0xea5e], \
    ["l_ka_ma", 0xea5f], \
    ["l_ga_ma", 0xea60], \
    ["l_nga_ma", 0xea61], \
    ["l_nna_ma", 0xea62], \
    ["l_ta_ma", 0xea63], \
    ["l_na_ma", 0xea64], \
    ["l_ma_ma", 0xea65], \
    ["l_la_ma", 0xea66], \
    ["l_sha_ma", 0xea67], \
    ["l_ssa_ma", 0xea68], \
    ["l_sa_ma", 0xea69], \
    ["l_ha_ma", 0xea6a], \
    ["l_ka_ra", 0xea6b], \
    ["l_kha_ra", 0xea6c], \
    ["l_ga_ra", 0xea6d], \
    ["l_gha_ra", 0xea6e], \
    ["l_tta_nna", 0xea6f], \
    ["l_da_ra", 0xea70], \
    ["l_dha_ra", 0xea71], \
    ["l_nchand", 0xea72], \
    ["l_ta_ra", 0xea73], \
    ["l_tha_ra", 0xea74], \
    ["l_ba_ra", 0xea75], \
    ["l_bha_ra", 0xea76], \
    ["l_pha_ra", 0xea77], \
    ["l_tta_ra", 0xea78], \
    ["l_dda_ra", 0xea79], \
    ["l_ha_ra", 0xea7a], \
    ["l_sha_ra", 0xea7b], \
    ["l_ssa_ra", 0xea7c], \
    ["l_ma_ra", 0xea7d], \
    ["l_ka_la", 0xea7e], \
    ["l_ga_la", 0xea7f], \
    ["l_pa_la", 0xea80], \
    ["l_pha_la", 0xea81], \
    ["l_ba_la", 0xea82], \
    ["l_ma_la", 0xea83], \
    ["l_la_la", 0xea84], \
    ["l_sha_la", 0xea85], \
    ["l_sa_la", 0xea86], \
    ["l_ha_la", 0xea87], \
    ["l_ka_ssa", 0xea88], \
    ["l_ka_sa", 0xea89], \
    ["l_na_sa", 0xea8a], \
    ["l_pa_sa", 0xea8b], \
    ["l_ka_ssa_ma", 0xea8c], \
    ["l_ca_cha_ba", 0xea8d], \
    ["l_ca_cha_ra", 0xea8e], \
    ["l_ja_ja", 0xea8f], \
    ["l_nna_dda_ra", 0xea90], \
    ["l_ta_ta_ba", 0xea91], \
    ["l_da_bha_ra", 0xea92], \
    ["l_na_ta_ba", 0xea93], \
    ["l_na_ta_ra", 0xea94], \
    ["l_na_da_ra", 0xea95], \
    ["l_na_da_ba", 0xea96], \
    ["l_ma_pa_ra", 0xea97], \
    ["l_ma_bha_ra", 0xea98], \
    ["l_sa_pa_ra", 0xea99], \
    ["l_sa_ta_ra", 0xea9a], \
    ["l_na_dha_ra", 0xea9b], \
    ["l_sa_tta_ra", 0xea9c], \
    ["l_sa_ta_ba", 0xea9d], \
    ["l_la_dda_ra", 0xea9e], \
    ["l_ssa_ka_ra", 0xea9f], \
    ["l_dda_bha_ra", 0xeaa0], \
    ["l_na_dda_ra", 0xeaa1], \
    ["l_sa_ka_ra", 0xeaa2], \
    ["l_ka_tta_ra", 0xeaa3], \
    ["l_ssa_pa_ra", 0xeaa4], \
    ["l_da_da_ra", 0xeaa5], \
    ["l_nna_tta_ra", 0xeaa6], \
    ["l_jha_ra", 0xeaa7], \
    ["l_jha_ba", 0xeaa8], \
    ["l_nya_ba", 0xeaa9], \
    ["l_cha_ba", 0xeaaa], \
    ["l_h_ra", 0xeaab], \
    ["l_ka_pa", 0xeaac], \
    ["l_ma_ta", 0xeaad], \
    ["l_ma_tha", 0xeaae], \
    ["l_ka_sha", 0xeaaf], \
    ["l_ma_pa", 0xeab0], \
    ["l_da_ma", 0xeab1], \
    ["l_ta_ba", 0xeab2], \
    ["l_ya_ba", 0xeab3], \
    ["l_bha_ba", 0xeab4], \
    ["l_nya_ra", 0xeab5], \
    ["l_h_sha", 0xeab6], \
    ["l_h_na", 0xeab7], \
    ["l_h_ga", 0xeab8], \
    ["l_h_pa", 0xeab9], \
    ["l_h_nna", 0xeaba], \
    ["l_h_la", 0xeabb], \
    ["l_h_sa", 0xeabc], \
    ["l_h_ssa", 0xeabd], \
    ["l_h_af_la", 0xeabe], \
    ["l_h_af_na", 0xeabf], \
    ["l_h_af_ma", 0xeac0], \
    ["l_ra", 0xeac1], \
    ["l_ta_nna", 0xeac2], \
    ["l_h_af_ba", 0xeac3], \
    ["l_m_u", 0xeac4], \
    ["l_m_uu", 0xeac5], \
    ["l_dda_ga", 0xeac6], \
    ["l_rau", 0xeac7], \
    ["l_rauu", 0xeac8], \
    ["l_x1", 0xeac9], \
    ["l_x2", 0xeaca], \
    ["l_x3", 0xeacb], \
    ["l_x4", 0xeacc], \
    ["l_x5", 0xeacd], \
    ["l_x6", 0xeace], \
    ["l_ka_va", 0xeacf], \
    ["l_nga_va", 0xead0], \
    ["l_ca_va", 0xead1], \
    ["l_tta_va", 0xead2], \
    ["l_dda_va", 0xead3], \
    ["l_ta_va", 0xead4], \
    ["l_da_va", 0xead5], \
    ["l_ass_ga_dha", 0xead6], \
    ["l_da_pa", 0xead7], \
    ["l_dda_gha", 0xead8], \
    ["l_ga_ra_mu", 0xead9], \
    ["l_da_ra_mu", 0xeada], \
    ["l_pa_ra_mu", 0xeadb], \
    ["l_ba_ra_mu", 0xeadc], \
    ["l_mra_mu", 0xeadd], \
    ["l_ssa_tta_ra", 0xeade], \
    ["l_sa_ta_ta", 0xeadf], \
    ["l_dha_ra_mu", 0xeae0], \
    ["l_sha_ra_mu", 0xeae1], \
    ["l_pb_chandra_bindu", 0xeae2], \
    ["l_ass_tha_ra", 0xeae3], \
    ["l_ca_ra", 0xeae4], \
    ["l_ddha_ra", 0xeae5], \
    ["l_tta_la", 0xeae6], \
    ["l_kha_la", 0xeae7], \
    ["l_cha_la", 0xeae8], \
    ["l_kha_na", 0xeae9], \
    ["l_cha_na", 0xeaea], \
    ["l_tta_na", 0xeaeb], \
    ["l_da_na", 0xeaec], \
    ["l_ba_na", 0xeaed], \
    ["l_ya_na", 0xeaee], \
    ["l_kha_ba", 0xeaef], \
    ["l_pa_ba", 0xeaf0], \
    ["l_tta_ba", 0xeaf1], \
    ["l_ga_ba", 0xeaf2], \
    ["l_la_na", 0xeaf3], \
    ["l_ka_ssa_na", 0xeaf4], \
    ["l_ja_ja_ba", 0xeaf5], \
    ["l_ad_au_chandra_bindu", 0xeaf6], \
    ["l_maa_chandra_bindu", 0xeaf7], \
    ["l_mii_chandra_bindu", 0xeaf8], \
    ["l_pb_mu", 0xeaf9], \
    ["l_pb_muu", 0xeafa], \
    ["l_pb_mvr", 0xeafb], \
    ["l_pb_mvrr", 0xeafc], \
    ["l_pb_halant", 0xeafd], \
    ["l_pb_vl", 0xeafe], \
    ["l_pb_vll", 0xeaff], \
    ["l_hu", 0xa400], \
    ["l_gu", 0xa401], \
    ["l_shu", 0xa402], \
    ["l_kha_ma", 0xa403], \
    ["l_gha_ma", 0xa404], \
    ["l_ja_ma", 0xa405], \
    ["l_jha_ma", 0xa406], \
    ["l_ttha_ma", 0xa407], \
    ["l_dda_ma", 0xa408], \
    ["l_tha_ma", 0xa409], \
    ["l_pa_ma", 0xa40a], \
    ["l_pha_ma", 0xa40b], \
    ["l_ba_ma", 0xa40c], \
    ["l_bha_ma", 0xa40d], \
    ["l_ya_ma", 0xa40e], \
    ["l_lra_ma", 0xa40f], \
    ["l_yya_ma", 0xa410], \
    ["l_pa_ra", 0xa411], \
    ["l_la_ra", 0xa412], \
    ["l_sa_ra", 0xa413], \
    ["l_pb_sup_ra", 0xa414]
]

def get_character_used_bangla(sfd):
    out = []

    f = open(sfd, 'r')

    while True:
        l = f.readline()
        if not l:
            break
        l_s = str(l).replace("\n", "")
        if "StartChar: " in l_s:
            l_s_i = re.match(r"StartChar: (.*)", l_s)
            l2 = f.readline()
            if not l2:
                break
            l2_s = str(l2).replace("\n", "")
            if "Encoding: " in l2_s:
                l2_s_i = re.match(r"Encoding: (.*) (.*) (.*)", l2_s)
                new_name = ""
                cp = 0
                if int(l2_s_i[1]) < 0x964 or int(l2_s_i[1]) > 0x9fa:
                    continue
                for item in MTK_BENGALI_STD_CHARACTERS:
                    if int(l2_s_i[1]) == item[1]:
                        new_name = item[0]
                        cp = item[1]
                        break

                new_name_i = new_name.split('_', 1)

                if len(new_name_i)>1:
                    out.append([l_s_i[1], new_name_i[1], cp])
                else:
                    out.append([l_s_i[1], "--nouse--", cp])

    return out
            
def find_ligatures_bangla(sfd):
    out = []

    f = open(sfd, 'r')

    while True:
        l = f.readline()
        if not l:
            break
        l_s = str(l).replace("\n", "")
        if "StartChar: " in l_s:
            l_s_i = re.match(r"StartChar: (.*)", l_s)
            l2 = f.readline()
            if not l2:
                break
            l2_s = str(l2).replace("\n", "")
            if "Encoding: " in l2_s:
                l2_s_i = re.match(r"Encoding: (.*) (.*) (.*)", l2_s)
                if int(l2_s_i[1]) < 0xffff:
                    continue

                out.append([l_s_i[1], int(l2_s_i[1])])

    return out   

LIGATURE_SKIPPABLE_CODEPOINTS = {0x9cd}  # halant / virama

FEATURE_TAGS = {
    "akhn", "akhnd", "cjct", "pres", "vatu", "blwf", "blws", "pstf",   # conjunct-like
    "half", "haln", "hln", "rphf", "salt", "abvs", "init", "afrc",      # other forms
}

LIGATURE_ALLOWED_TAGS = {"akhn", "akhnd", "cjct", "pres", "vatu", "blwf", "blws", "pstf"}

HALF_ALLOWED_TAGS = {"half"}

GLYPH_NAME_PREFIXES = {"bn"}

_GLYPH_CP_RE = re.compile(r'^(?:uni|u)?([0-9A-Fa-f]{4,6})$')  # also bare '09cd' (typo in font)
_TAG_RE = re.compile(r'\.(%s)(?=[._]|$)' % '|'.join(sorted(FEATURE_TAGS, key=len, reverse=True)))

def build_token_map(simple_chars):
    token_to_cps = {}
    for font_name, alt_name, cp in simple_chars:
        if alt_name != "--nouse--":
            token_to_cps.setdefault(alt_name, set()).add(cp)
        token_to_cps.setdefault(font_name, set()).add(cp)
        if '_' in font_name:
            token_to_cps.setdefault(font_name.split('_', 1)[1], set()).add(cp)
    return token_to_cps

def resolve_tokens(tokens, token_to_cps):
    out = []
    for t in tokens:
        m = _GLYPH_CP_RE.match(t)
        if m:
            out.append({int(m.group(1), 16)})
        elif t in token_to_cps:
            out.append(token_to_cps[t])
        else:
            return None
    return out

def split_glyph_name(name):
    tags = []
    def grab(m):
        tags.append(m.group(1))
        return ''
    base = _TAG_RE.sub(grab, name)
    base = re.sub(r'[._]+', '_', base).strip('_')
    return base.split('_'), tags

def parse_glyph_name(name, token_to_cps):
    tokens, tags = split_glyph_name(name)

    attempts = [tokens]
    if len(tokens) > 1 and tokens[0] in GLYPH_NAME_PREFIXES:
        attempts.insert(0, tokens[1:])

    for attempt in attempts:
        resolved = resolve_tokens(attempt, token_to_cps)
        if resolved is not None:
            resolved = [r for r in resolved if r != LIGATURE_SKIPPABLE_CODEPOINTS]
            return resolved, tags
    return None

def split_ligature_name(lig_name):
    prefix, rest = lig_name.split('_', 1)
    parts = rest.split('_')
    is_half = prefix == 'h'
    if parts[0] == 'h' and len(parts) > 1:
        is_half = True
        parts = parts[1:]
    return parts, is_half

def assign_ligatures_bangla(simple_chars, lig_list):
    token_to_cps = build_token_map(simple_chars)

    parsed = []
    for old_name, _enc in lig_list:
        r = parse_glyph_name(old_name, token_to_cps)
        if r is not None:
            parsed.append((old_name, r[0], r[1]))

    out = []
    for lig_name, lig_code in MTK_BENGALI_LIGATURED_CHARACTERS:
        parts, is_half = split_ligature_name(lig_name)

        candidates = resolve_tokens(parts, token_to_cps)
        # Some part (e.g. 'pb', 'x1', 'chandra', 'af') has no standard glyph:
        # cannot be resolved by this method.
        if candidates is None:
            continue

        for old_name, cps, tags in parsed:
            if len(cps) != len(candidates):
                continue
            if is_half:
                if tags != ["half"]:
                    continue
            elif not set(tags) <= LIGATURE_ALLOWED_TAGS:
                continue
            if all(c & cand for c, cand in zip(cps, candidates)):
                out.append([old_name, lig_code])

    return out

def find_ambiguous(replacements):
    by_code, by_glyph = {}, {}
    for name, code in replacements:
        by_code.setdefault(code, []).append(name)
        by_glyph.setdefault(name, []).append(code)
    return ({c: n for c, n in by_code.items() if len(n) > 1},
            {n: c for n, c in by_glyph.items() if len(c) > 1})

def modify_sfd(old, new, repls):
    f1 = open(old, 'r')
    f2 = open(new, 'w')

    while True:
        l = f1.readline()
        if not l:
            break
        l_s = str(l).replace("\n", "")
        f2.write(f"{l_s}\n")
        if "StartChar: " in l_s:
            l_s_i = re.match(r"StartChar: (.*)", l_s)
            l2 = f1.readline()
            if not l2:
                break
            l2_s = str(l2).replace("\n", "")
            if "Encoding: " in l2_s:
                l2_s_i = re.match(r"Encoding: (.*) (.*) (.*)", l2_s)
                new_cp = l2_s_i[1]
                new_cp2 = l2_s_i[2]
                for t in repls:
                    if t[0] == l_s_i[1]:
                        new_cp = t[1]
                        new_cp2 = t[1]
                        break
                f2.write(f"Encoding: {new_cp} {new_cp2} {l2_s_i[3]}\n")
            else:
                f2.write(f"{l2_s}\n")

    f1.close()
    f2.close()

if __name__ == "__main__":
    import sys
    simple_chars = get_character_used_bangla(sys.argv[1])

    print(simple_chars)

    lig_list = find_ligatures_bangla(sys.argv[1])

    print(lig_list)

    replacement_list = assign_ligatures_bangla(simple_chars, lig_list)

    print("lig:")
    for i in replacement_list:
        print(i)

    print(f"missing: {len(lig_list)-len(replacement_list)}")

    for i in lig_list:
        for j in replacement_list:
            if j[0] == i[0]:
                continue
        print(i)

    print(f"mtk in replacements")

    for i in MTK_BENGALI_LIGATURED_CHARACTERS:
        found = True
        for j in replacement_list:
            if j[1] == i[1]:
                found = False
                break
        if found:
            print(i)

    modify_sfd(sys.argv[1], f"{sys.argv[1]}_new.sfd", replacement_list)

    multi_glyph, multi_code = find_ambiguous(replacement_list)
    print("ligatures with several candidate glyphs:", multi_glyph)
    print("glyphs that are a candidate for several ligatures:", multi_code)