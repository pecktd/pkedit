# pkedit

A planned video editor for Windows, the bigger sibling of [pkcut](https://github.com/pecktd/pkcut)
(quick cuts and trims) in the pk tool family with [pkcap](https://github.com/pecktd/pkcap) and
[pkplayer](https://github.com/pecktd/pkplayer).

Work in progress: so far the repo holds only the app icon.

![pkedit icon](assets/pkedit.png)

## Icon

`tools_make_icon.py` draws the icon with QPainter (three timeline tracks split by a red playhead)
and writes `assets/pkedit.ico` and `assets/pkedit.png`.

```bat
pip install PySide6 pillow
python tools_make_icon.py
```
