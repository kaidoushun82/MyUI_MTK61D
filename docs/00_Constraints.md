# 00 - Design Constraints

| Item | Value |
|---|---|
| Display Resolutions | 128x160 and 240x320 |
| Color | 16-bit RGB565 |
| Graphics | Raster only, converted to RGB565 format with alpha (for RTOS/MAUI) or PNG (for Android/ALPS) |
| Fonts | Vector font builds: IBM Plex Sans. Bitmap font builds: see [02 - Fonts](./02_Fonts.md) |
| Status icons | 240x320: 24 px high, light glyph with subtle vertical gradient and 1 px black outline |