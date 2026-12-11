# 02 - Fonts

## Bitmap fonts (Latin)

Bitmap font builds use DejaVu Sans, with Condensed Bold for the small sizes. The exception is the Large font at 240x320, which uses Noto Sans.

### 128x160

| Role | File | Source font |
|---|---|---|
| SubLCD | `Material_Tiny_10.bdf` | DejaVu Sans Condensed Bold |
| Small | `Material_VerySmall_12.bdf` | DejaVu Sans Condensed Bold |
| Normal | `Material_Small_14.bdf` | DejaVu Sans Condensed Bold |
| Large | `Material_Normal_18.bdf` | DejaVu Sans Regular |
| Dialer | `Material_Dialer_30.bdf` | DejaVu Sans Regular |

### 240x320

| Role | File | Source font |
|---|---|---|
| SubLCD | `Material_VerySmall_12.bdf` | DejaVu Sans Condensed Bold |
| Small | `Material_Small_14.bdf` | DejaVu Sans Condensed Bold |
| Normal | `Material_Normal_18.bdf` | DejaVu Sans Regular |
| Large | `Material_Large_22.bdf` | Noto Sans Regular |
| Dialer | `Material_Dialer_42.bdf` | DejaVu Sans Regular |

The number in each file name is the font size. Some fonts are shared across resolutions: `Material_Normal_18.bdf` is Large at 128x160 and Normal at 240x320.
