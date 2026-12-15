# MyUI

A modern, clean user interface modification project for feature phone solutions.

<div align="center">
	A modern, clean user interface modification project for feature phone solutions.
	<br>
	<img src="docs/images/statusbar_old_to_new.png"/>
</div>

MyUI targets two platforms:

- **RTOS (MediaTek MAUI):** changes to `plutommi` to match the same design (currently in work)
- **Android (MediaTek ALPS):** framework and app changes for a feature phone interface, plus new UI elements (ETA future)

It is also meant as a worked example of how an older phone UI can be modernized.

## PLEASE READ!

It is not a full source tree. The used patches and assets must be inserted into your own project.

Full sample tree is not provided due to NDA reasons.

## Layout of repository

| Path | Contents |
|---|---|
| `docs/` | Documentation, with its images in `docs/images/` |
| `fonts/` | Modified fonts used in this project |
| `fonts_rendered/` | Rendered bitmap fonts used in this project |
| `patches/` | MAUI patches for MyUI |
| `icon/` | Menu and general icon sources (`.ai`) |
| `status/` | Status icon sources (`.ai`), with ring modes in `status/ring_mode/` |
| `status_rendered/` | Rendered status icons (`.png`) |
| `status_rendered/DualSIM/` | Dual SIM variants |
| `status_rendered/signal/`, `status_rendered/battery/` | Animation frames, each with an `interval.txt` (one value per frame) |
| `status_sim_tiny/` | Small SIM and line number badges used for compositing |
| `scripts/` | Tools for graphics and fonts |

## Documents

| Document | Covers |
|---|---|
| [00 - Design Constraints](docs/00_Constraints.md) | What constraints exists within these changes |
| [01 - Status Bar](docs/01_Status_Bar.md) | Icon reference, work log, integration patches, bug fixes and improvements |
| [02 - Fonts](docs/02_Fonts.md) | Font reference, tips for other languages with special codepage (e.g. Indic languages) |

## Status

**Done**
- Status icons for single and dual SIM, integrated and tested in the MMI
- Status bar fixes: missing SIM icons, low battery blinking, edge spacing
- Latin and Indic bitmap fonts selection for 128x160 and 240x320
- New color scheme and list selection colors

**Planned**
- Idle screen: large time with a small right-aligned date
- Transparent title bar for wallpaper selection
- New mainmenu icon base and flat menu item icons
- Flat scrollbar
- Volume button popup
- Changes in other areas of UI (camera/video record, radio, recorder, player etc.)

## Credits, Licensing

- Most icons are modified from [Carbon Design System](https://github.com/carbon-design-system/carbon) icons (Apache License 2.0). Signal, battery, roaming, network type and data type icons are self-designed.
- Message, charge, lock and music note (sound modes) icons are based on [Material Icons](https://fonts.google.com/icons?icon.set=Material+Icons), filled style (Apache License 2.0).
- `scripts/ai_2_svg.jsx`, `scripts/mukti_font_rename_unused_glyphs.py`, `scripts/sfd_remove_glyphs.py`, `scripts/bdf_pad_glyphs.py` and `scripts/bdf_normalize_xoff.py` were generated with an artifical intelligence tool (Anthropic Claude).
- Bitmap fonts (Latin) are derived from [DejaVu Sans](https://dejavu-fonts.github.io/License.html) (Bitstream Vera based license, and remains subject to those licenses.
- Source and Bitmap fonts (Indic->Bengali) are derived from [Mukti](https://github.com/mitradranirban/fonts-mukti), subject to GNU GPL3+FE license.
- The Carbon and Material derived icons have been modified from their originals. The Apache License 2.0 text is available at <https://www.apache.org/licenses/LICENSE-2.0>.
