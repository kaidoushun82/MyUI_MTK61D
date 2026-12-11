# 01 - Status Bar

<div align="center">
	<img src="images/statusbar_old_to_new.png"/>
	<br>
	<img src="images/icon_sets_for_statusbar_3x.png"/>
	<br>
	<sub>Subset of status icons, shown at 3x scale: signal (single SIM), BT, alarm, audio play, headphone, locked, SMS, battery, signal (dual SIM), call (in-call, hold, missed), sound mode (ring, vib, silent), USB connect, voicemail</sub>
</div>

## Date of works:

* Illustrator vector: 2026/12/05, 2026/12/08 - 2026/12/09
* Rendering to PNG, added sub-icons: 2026/12/09

## Details

Status bar icons in MyUI, as rendered in [`status_rendered/`](../status_rendered/). All are 24 px high.
 
### Signal and battery
 
| Frames | Name | Meaning |
|---|---|---|
| ![0](../status_rendered/signal/SI_SIG/0.png) ![1](../status_rendered/signal/SI_SIG/1.png) ![2](../status_rendered/signal/SI_SIG/2.png) ![3](../status_rendered/signal/SI_SIG/3.png) ![4](../status_rendered/signal/SI_SIG/4.png) | `SI_SIG` | Signal strength, levels 0 to 4. Level 0 is blank. |
| ![SI_SIG_CLOSE](../status_rendered/SI_SIG_CLOSE.png) | `SI_SIG_CLOSE` | No SIM |
| ![0](../status_rendered/battery/SI_BAT/0.png) ![1](../status_rendered/battery/SI_BAT/1.png) ![2](../status_rendered/battery/SI_BAT/2.png) ![3](../status_rendered/battery/SI_BAT/3.png) | `SI_BAT` | Battery level, 0 to 3 |
 
### Network and data
 
| Icon | Name | Meaning |
|---|---|---|
| ![SI_2G](../status_rendered/SI_2G.png) | `SI_2G` | 2G network (no use) |
| ![SI_3G](../status_rendered/SI_3G.png) | `SI_3G` | 3G network (no use) |
| ![SI_35G](../status_rendered/SI_35G.png) | `SI_35G` | 3.5G (3G+) network (no use) |
| ![SI_RM](../status_rendered/SI_RM.png) | `SI_RM` | Roaming |
| ![SI_any](../status_rendered/SI_any.png) | `SI_any` | "Any" indicator |
| ![SI_CSD](../status_rendered/SI_CSD.png) | `SI_CSD` | Circuit switched data |
 
A plain letter means the service is available. A filled box means a data connection is active.
 
| Available | Connected | Service |
|---|---|---|
| ![SI_GPRS](../status_rendered/SI_GPRS.png) | ![SI_GPRSC](../status_rendered/SI_GPRSC.png) | GPRS |
| ![SI_EDGE](../status_rendered/SI_EDGE.png) | ![SI_EDGEC](../status_rendered/SI_EDGEC.png) | EDGE (no use) |
| ![SI_HSPA](../status_rendered/SI_HSPA.png) | ![SI_HSPAC](../status_rendered/SI_HSPAC.png) | HSPA (no use) |
 
### Calls and messages
 
| Icon | Name | Meaning |
|---|---|---|
| ![SI_CallActive](../status_rendered/SI_CallActive.png) | `SI_CallActive` | In call |
| ![SI_CallHold](../status_rendered/SI_CallHold.png) | `SI_CallHold` | Call on hold |
| ![SI_MCA](../status_rendered/SI_MCA.png) | `SI_MCA` | Missed call |
| ![SI_FOR](../status_rendered/SI_FOR.png) | `SI_FOR` | Call forwarding on |
| ![SI_MGE](../status_rendered/SI_MGE.png) | `SI_MGE` | Unread message |
| ![SI_MGE_FULL](../status_rendered/SI_MGE_FULL.png) | `SI_MGE_FULL` | Message memory full |
| ![SI_VOML](../status_rendered/SI_VOML.png) | `SI_VOML` | Voicemail |
| ![SI_WMAL](../status_rendered/SI_WMAL.png) | `SI_WMAL` | WAP (also MMS) |
 
### Sound profile
 
| Icon | Name | Meaning |
|---|---|---|
| ![SI_RING](../status_rendered/SI_RING.png) | `SI_RING` | Ring |
| ![SI_VIB](../status_rendered/SI_VIB.png) | `SI_VIB` | Vibrate |
| ![SI_VR](../status_rendered/SI_VR.png) | `SI_VR` | Vibrate and ring |
| ![SI_VTR](../status_rendered/SI_VTR.png) | `SI_VTR` | Vibrate then ring |
| ![SI_SILENT](../status_rendered/SI_SILENT.png) | `SI_SILENT` | Silent |
| ![SI_MUTE](../status_rendered/SI_MUTE.png) | `SI_MUTE` | Mute |
 
### Connectivity and system
 
| Icon | Name | Meaning |
|---|---|---|
| ![SI_BT](../status_rendered/SI_BT.png) | `SI_BT` | Bluetooth on |
| ![SI_BT_CON](../status_rendered/SI_BT_CON.png) | `SI_BT_CON` | Bluetooth connected |
| ![SI_USB](../status_rendered/SI_USB.png) | `SI_USB` | USB connected (data cable, not charging) |
| ![SI_EAR](../status_rendered/SI_EAR.png) | `SI_EAR` | Earphones plugged in |
| ![SI_AUDPLY](../status_rendered/SI_AUDPLY.png) | `SI_AUDPLY` | Audio playing (music player) |
| ![SI_ALARM](../status_rendered/SI_ALARM.png) | `SI_ALARM` | Alarm |
| ![SI_LOCK](../status_rendered/SI_LOCK.png) | `SI_LOCK` | Keypad locked |
| ![SI_MRE_DEFAULT](../status_rendered/SI_MRE_DEFAULT.png) | `SI_MRE_DEFAULT` | MRE application (default icon) |
 
### Dual SIM
 
A badge in the top left corner shows which SIM the icon belongs to. `Master` is SIM 1 and `Slave` is SIM 2.
 
#### Signal
 
A number in the bottom right corner shows the line (1 or 2).
 
| State | SIM 1 | SIM 2 |
|---|---|---|
| Signal, levels 0 to 4 | ![0](../status_rendered/DualSIM/Master/SI_SIG1/0.png) ![1](../status_rendered/DualSIM/Master/SI_SIG1/1.png) ![2](../status_rendered/DualSIM/Master/SI_SIG1/2.png) ![3](../status_rendered/DualSIM/Master/SI_SIG1/3.png) ![4](../status_rendered/DualSIM/Master/SI_SIG1/4.png) | ![0](../status_rendered/DualSIM/Slave/SI_SIG2/0.png) ![1](../status_rendered/DualSIM/Slave/SI_SIG2/1.png) ![2](../status_rendered/DualSIM/Slave/SI_SIG2/2.png) ![3](../status_rendered/DualSIM/Slave/SI_SIG2/3.png) ![4](../status_rendered/DualSIM/Slave/SI_SIG2/4.png) |
| Line 1 | ![0](../status_rendered/DualSIM/Master/SI_SIG1_L1/0.png) ![1](../status_rendered/DualSIM/Master/SI_SIG1_L1/1.png) ![2](../status_rendered/DualSIM/Master/SI_SIG1_L1/2.png) ![3](../status_rendered/DualSIM/Master/SI_SIG1_L1/3.png) ![4](../status_rendered/DualSIM/Master/SI_SIG1_L1/4.png) | ![0](../status_rendered/DualSIM/Slave/SI_SIG2_L1/0.png) ![1](../status_rendered/DualSIM/Slave/SI_SIG2_L1/1.png) ![2](../status_rendered/DualSIM/Slave/SI_SIG2_L1/2.png) ![3](../status_rendered/DualSIM/Slave/SI_SIG2_L1/3.png) ![4](../status_rendered/DualSIM/Slave/SI_SIG2_L1/4.png) |
| Line 2 | ![0](../status_rendered/DualSIM/Master/SI_SIG1_L2/0.png) ![1](../status_rendered/DualSIM/Master/SI_SIG1_L2/1.png) ![2](../status_rendered/DualSIM/Master/SI_SIG1_L2/2.png) ![3](../status_rendered/DualSIM/Master/SI_SIG1_L2/3.png) ![4](../status_rendered/DualSIM/Master/SI_SIG1_L2/4.png) | ![0](../status_rendered/DualSIM/Slave/SI_SIG2_L2/0.png) ![1](../status_rendered/DualSIM/Slave/SI_SIG2_L2/1.png) ![2](../status_rendered/DualSIM/Slave/SI_SIG2_L2/2.png) ![3](../status_rendered/DualSIM/Slave/SI_SIG2_L2/3.png) ![4](../status_rendered/DualSIM/Slave/SI_SIG2_L2/4.png) |
| No SIM | ![SI_SIG_1_CLOSE](../status_rendered/DualSIM/Master/SI_SIG1_CLOSE/SI_SIG_1_CLOSE.png) | ![SI_SIG_2_CLOSE](../status_rendered/DualSIM/Slave/SI_SIG2_CLOSE/SI_SIG_2_CLOSE.png) |
 
#### Other indicators
 
| Meaning | SIM 1 | SIM 2 |
|---|---|---|
| Call forwarding | ![SI_FOR_1](../status_rendered/DualSIM/Callforward/Master/SI_FOR_1.png) | ![SI_FOR_2](../status_rendered/DualSIM/Callforward/Slave/SI_FOR_2.png) |
| Call forwarding, line 1 | ![SI_FOR_L1_1](../status_rendered/DualSIM/Callforward/Master/SI_FOR_L1_1.png) | ![SI_FOR_L1_2](../status_rendered/DualSIM/Callforward/Slave/SI_FOR_L1_2.png) |
| Call forwarding, line 2 | ![SI_FOR_L2_1](../status_rendered/DualSIM/Callforward/Master/SI_FOR_L2_1.png) | ![SI_FOR_L2_2](../status_rendered/DualSIM/Callforward/Slave/SI_FOR_L2_2.png) |
| Missed call | ![SI_MCA_1](../status_rendered/DualSIM/Callforward/Master/SI_MCA_1.png) | ![SI_MCA_2](../status_rendered/DualSIM/Callforward/Slave/SI_MCA_2.png) |
| Unread message | ![SI_MGE_1](../status_rendered/DualSIM/Callforward/Master/SI_MGE_1.png) | ![SI_MGE_2](../status_rendered/DualSIM/Callforward/Slave/SI_MGE_2.png) |
| Roaming | ![SI_RM_1](../status_rendered/DualSIM/Callforward/Master/SI_RM_1.png) | ![SI_RM_2](../status_rendered/DualSIM/Callforward/Slave/SI_RM_2.png) |
| Message memory full | ![SI_MGE_FULL1](../status_rendered/DualSIM/Message_Full/SI_MGE_FULL1.png) | ![SI_MGE_FULL2](../status_rendered/DualSIM/Message_Full/SI_MGE_FULL2.png) |
| Circuit switched data | ![SI_CSD1](../status_rendered/DualSIM/CSD/SI_CSD1.png) | ![SI_CSD2](../status_rendered/DualSIM/CSD/SI_CSD2.png) |
| GPRS available | ![SI_GPRS_SIM1](../status_rendered/DualSIM/GPRS/Master/SI_GPRS_SIM1.png) | ![SI_GPRS_SIM2](../status_rendered/DualSIM/GPRS/Master/SI_GPRS_SIM2.png) |
| GPRS connected | ![SI_GPRSC_SIM1](../status_rendered/DualSIM/GPRS/Master/SI_GPRSC_SIM1.png) | ![SI_GPRSC_SIM2](../status_rendered/DualSIM/GPRS/Master/SI_GPRSC_SIM2.png) |
| EDGE available (no use) | ![SI_EDGE_SIM1](../status_rendered/DualSIM/GPRS/Master/SI_EDGE_SIM1.png) | ![SI_EDGE_SIM2](../status_rendered/DualSIM/GPRS/Master/SI_EDGE_SIM2.png) |
| EDGE connected (no use) | ![SI_EDGEC_SIM1](../status_rendered/DualSIM/GPRS/Master/SI_EDGEC_SIM1.png) | ![SI_EDGEC_SIM2](../status_rendered/DualSIM/GPRS/Master/SI_EDGEC_SIM2.png) |
| HSPA available (no use) | ![SI_HSPA_SIM1](../status_rendered/DualSIM/GPRS/Master/SI_HSPA_SIM1.png) | ![SI_HSPA_SIM2](../status_rendered/DualSIM/GPRS/Master/SI_HSPA_SIM2.png) |
| HSPA connected (no use) | ![SI_HSPAC_SIM1](../status_rendered/DualSIM/GPRS/Master/SI_HSPAC_SIM1.png) | ![SI_HSPAC_SIM2](../status_rendered/DualSIM/GPRS/Master/SI_HSPAC_SIM2.png) |

## Steps done

### In short...

* Illustrator vector: Majority of icons used in MyUI are sourced from IBM's Carbon Design and Google's Material Icons sets, modified for size and display (path offset for example). These status icons are modified with Adobe Illustrator.

* SVG conversion: Output icons have been save in .ai form, for usage with a Python script later on. To automate conversion, a [script](scripts/ai_2_svg.jsx) for Illustrator is provided cut down time on manually opening and saving as SVG. It is done through **File > Scripts > Other Script** and selecting `scripts/ai_2_svg.jsx`, the choosing in and out folders.

* SVG to PNG with desired effects: Rendered icons in SVG are then exported to PNG with desired effects: crop -> gradient-like effect in RGB channels -> resize to 22px height -> crop horizontally -> add stroke of 1px in 1bpp style.

* Adding line and SIM card sub-icons to status icons: For dual SIM projects, sub-icons for distinguishing need to be overlayed. In that case, [a second Python script](scripts/overlay_sim_to_icons.py) is used with params: \<in folder\> \<out folder\> \<sub icons\> \<category\> \<number\>. This involved human work for renames.

### Requirements

- Adobe Illustrator
- Python 3 with [Pillow](https://pypi.org/project/pillow/) and [CairoSVG](https://pypi.org/project/CairoSVG/) (CairoSVG also needs the native Cairo library, for Windows users GTK3 must be installed)

```sh
pip install pillow cairosvg
```

### 1. Export SVG from Illustrator

In Illustrator, choose **File > Scripts > Other Script** and select `scripts/ai_2_svg.jsx`. Pick the input folder, then the output folder.

Subfolders are not scanned, so run it again for `status/ring_mode/`.

### 2. Render PNG

```sh
python scripts/svg_to_png_icons.py <svg_folder>
```

Every `.svg` under the folder (subfolders included) is rendered to a `.png` next to it:

1. Rasterize at 256x256 and crop the empty border
2. Apply the vertical gradient
3. Scale to fit 22x22, then trim empty columns. Files with `bat` in the name (battery) are scaled to 22 px high and keep their width.
4. Add the 1 px black outline, giving a final height of 24 px

Output files keep the source name. Renaming to the `SI_*` names used in `status_rendered/` is a manual step.

### 3. Add SIM and line badges

```sh
python scripts/overlay_sim_to_icons.py <in_folder> <out_folder> <badge_folder> <sim|line> <1|2>
```

| Mode | Badge position |
|---|---|
| `sim` | Top left |
| `line` | Bottom right |

The output folder must already exist. Output files keep their input names. For icons that need both badges, run the script once for each, using the first output as the second input.

```sh
python scripts/overlay_sim_to_icons.py <in> <sim1> status_sim_tiny sim 1
python scripts/overlay_sim_to_icons.py <sim1> <sim1_line2> status_sim_tiny line 2
```

## To be done

* ~~Integrate to Status_Icon_Bar.res~~ -> Integrated in Status_Icon_Bar.res, please see [patch 1](../patches/0001-code-add-for-MMI-modify-statusbar.patch)
* ~~Test in MMI~~ -> Needs to adjust the status bar height to reflect new size, please see [patch 1](../patches/0001-code-add-for-MMI-modify-statusbar.patch)
* ~~Add flashing battery icon effects for charge level 0~~ -> Please see [patch 2](../patches/0002-patch-for-status-bar-icon-bugs-added-battery-blinking.patch)

## Bugs discovered
* If both SIM1 and SIM2 removed, only SIM2 showing no SIM icon. Additionally, the icons show based on number of SIMs inserted (only 0 will show either SIM is not inserted) -> Please see [patch 2](../patches/0002-patch-for-status-bar-icon-bugs-added-battery-blinking.patch), the new condition is checking if card inserted instead of count

<div align="center">
	<img src="images/status_bar_fixes_demo.gif"/>
	<br>
	<sub>Bug batch and blinking effect demonstration for new set</sub>
</div>

## Improvements
* Removed spacing at first and last icon (signal and battery) to be at 0 and <DISPLAY_W-ICON_SZ-1> respectively, please see [patch 3](../patches/0003-No-gap-in-left-and-right-for-MyUI-statusbar-change.patch)