# 02 - Fonts

<div align="center">
	<img src="images/font_old_to_new.png"/>
	<br>
	<img src="images/djvsans_18_sample.png"/>
	<br>
	<sub>DejaVu Sans (18px), example of bitmap characters</sub>
</div>

## Note for bitmap fonts

All bitmap fonts have their X offset adjusted with a script post-export. The FONTBOUNDINGBOX property was also manually adjusted for proper rendering by font engine.

## Bitmap fonts (Latin)

Bitmap font builds use DejaVu Sans, with Condensed Bold for the small sizes.

### 128x160

| Role | File | Source font |
|---|---|---|
| SubLCD | `Latin_DejaVuSansCB_10.bdf` | DejaVu Sans Condensed Bold |
| Small | `Latin_DejaVuSansCB_12.bdf` | DejaVu Sans Condensed Bold |
| Normal | `Latin_DejaVuSansCB_14.bdf` | DejaVu Sans Condensed Bold |
| Large | `Latin_DejaVuSans_18.bdf` | DejaVu Sans Regular |

### 240x320

| Role | File | Source font |
|---|---|---|
| SubLCD | `Latin_DejaVuSansCB_12.bdf` | DejaVu Sans Condensed Bold |
| Small | `Latin_DejaVuSansCB_14.bdf` | DejaVu Sans Condensed Bold |
| Normal | `Latin_DejaVuSans_18.bdf` | DejaVu Sans Regular |
| Large | `Latin_DejaVuSans_22.bdf` | DejaVu Sans Regular |

The number in each file name is the font size. Some fonts are shared across resolutions: `Material_Normal_18.bdf` is Large at 128x160 and Normal at 240x320.

## Bitmap Fonts (Indic->Bangla)

Bitmap font builds use Bold variant of Mukti.

A modified version based on [muktibold.sfd](https://github.com/mitradranirban/fonts-mukti/blob/master/muktibold.sfd), for which ligature glyphs are assigned their own code value (or added) as per MediaTek's Bengali language render implementation, have some glyph changes for proper display and is stretched 10% is available [under fonts/Indic folder](../fonts/Indic/Bengali_Mukti_Bold_with_MTK_codepage_stretch_10_mod.sfd).

The output font is processed twice with two Python scripts: once for height padding, then again for X offsetting.

### 128x160

| Role | File | Source font |
|---|---|---|
| SubLCD, Small, Medium | `Indic_Bangla_MuktiBold_14.bdf` | Mukti Bold (Modified) |
| Large | `Indic_Bangla_MuktiBold_16.bdf` | Mukti Bold (Modified) |

### 240x320

| Role | File | Source font |
|---|---|---|
| SubLCD, Small | `Indic_Bangla_MuktiBold_14.bdf` | Mukti Bold (Modified) |
| Normal | `Indic_Bangla_MuktiBold_20.bdf` | Mukti Bold (Modified) |
| Large | `Indic_Bangla_MuktiBold_22.bdf` | Mukti Bold (Modified) |

### Slot layout

| Range | Contents |
| --- | --- |
| `0x964`–`0x965`, `0x981`–`0x9fa` | Standard Bengali characters. `0x9e4` and `0x9e5` are danda and double danda (see below) |
| `0xea00`–`0xeaff` | Ligatures (`L_*`, `H_RA`) |
| `0xa400`–`0xa414` | Ligatures (`L_*`) |
| `0xa415`–`0xa449` | `L_BANGLA_SPEC_1` to `L_BANGLA_SPEC_53` -> used for Bangla multitap spec builds |

The ligature table has 277 entries.

### Step 1: Automatic matching (see scripts/mukti_font_rename_unused_glyphs.py)

`assign_ligatures_bangla()` removes the `l_` prefix from each MTK ligature name (`l_ka_ka` becomes `ka_ka`), resolves each part to a code point, and looks for an unencoded glyph with the same sequence.

- Part names resolve through the standard-glyph alternate names (`ka` is `0x995`), the font's own glyph names, and plain `uXXXX` tokens.
- The halant (`u09cd`) is ignored when comparing sequences.
- Feature tags are stripped wherever they occur (`bn_ka_ssa.akhn_u09cd_u09a8.cjct` is ka+ssa+na).
  - Full ligatures accept `akhn`, `akhnd`, `cjct`, `pres`, `vatu`, `blwf`, `blws` and `pstf`.
  - Half forms (`h_*`, `l_h_*`) accept only `half`.
  - Other variants (`salt`, `haln`, `rphf`, `abvs`) are not treated as ligatures.
- Typos in the font's own names are tolerated: a stray `.` before a code point, and a bare `09b0`.
- `bn_` is the only prefix dropped from glyph names.

This gave 186 candidates, one glyph per ligature.

### Step 2: Manual work for the rest (glyphs not present in/modified from default Mukti font)

#### Created (a few listed, combined C+C or half C+C)

| Slot | Glyph |
| --- | --- |
| `0xea26` | `L_NA_DDHA` |
| `0xea4c` | `L_NGA_BA` |
| `0xea51` | `L_THA_BA` |
| `0xea52` | `L_DA_BA` |
| `0xea5c` | `L_DDA_BA` |
| `0xeaa0` | `L_DDA_BHA_RA` |
| `0xeaac` | `L_KA_PA` |
| `0xeaae` | `L_MA_THA` |
| `0xa403`–`0xa410` | the remaining `L_*_MA` ligatures |

#### Built from an existing glyph

| Slot | Glyph | Source |
| --- | --- | --- |
| `0xa400` | `L_HU` | `u09b9_u09c1.blws` |
| `0xa401` | `L_GU` | `u0997_u09c1.blws` |
| `0xa402` | `L_SHU` | `u09b6_u09c1.blws` |
| `0xeac7` | `L_RAU` | `u09b0_u09c1.blws` |
| `0xeac8` | `L_RAUU` | `u09b0_u09c2.blws` |
| `0xeadc` | `L_BA_RA_MU` | `u09ac_u09b0_u09cd.blwf.vatu_u09c1.blws` |
| `0xeabe` | `L_H_AF_LA` | `u09b2_alt` |
| `0xeabf` | `L_H_AF_NA` | `u09a8_alt` |
| `0xeac0` | `L_H_AF_MA` | `u09ae_alt` |
| `0xea72` | `L_NCHAND` | `u099b` plus `glyph540` (best guess at the intended shape) |

#### Unnamed glyphs given a slot

| Glyph | Slot | Name |
| --- | --- | --- |
| `glyph521` | `0xeac3` | `L_H_AF_BA` |
| `glyph536` | `0xeac4` | `L_M_U` |
| `glyph537` | `0xeac5` | `L_M_UU` |

#### Duplicates

| Slot | Name | Copy of |
| --- | --- | --- |
| `0x9e4` | `S_DANDA` | Devanagari danda (`0x964`) |
| `0x9e5` | `S_DDANDA` | Devanagari double danda (`0x965`) |
| `0xead6` | `L_ASS_GA_DHA` | `L_GA_DHA` (`0xea35`) |
| `0xeae3` | `L_ASS_THA_RA` | `L_THA_RA` (`0xea74`) |

#### Aliases

`L_M_U` and `L_M_UU` have the same shape as `L_PB_MU` and `L_PB_MUU` (`0xeaf9`, `0xeafa`).

#### Deliberately left empty

These are not used by the Bengali.c Indic language source:

| Slots | Names |
| --- | --- |
| `0xeac9`–`0xeace` | `L_X1` to `L_X6` |
| `0xeaf7`, `0xeaf8` | `L_MAA_CHANDRA_BINDU`, `L_MII_CHANDRA_BINDU` |
| `0xa416`, `0xa419`, `0xa424`, `0xa426`, `0xa43e`, `0xa43f`, `0xa440`, `0xa445` | `L_BANGLA_SPEC_2, 5, 16, 18, 42, 43, 44, 49` |

#### Modified glyphs

| Characters | Reason |
| --- | --- |
| chandra bindu (and characters with it in ligature area) | Stroke size |
| 0xea12, 0xeaf1 | X offsetting issues |
| 0x09aa, 0x09b2 | Vowel rendering issues |
| Vowels | Positioning |
