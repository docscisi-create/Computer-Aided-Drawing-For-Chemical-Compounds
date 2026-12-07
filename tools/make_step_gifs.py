#!/usr/bin/env python3
"""
Make an animated step-by-step GIF for every exercise of the book
"Computer-Aided Drawing For Chemical Compounds".

Every frame shows a ChemDraw 18-style window: title bar, the twelve main
menus, the General and Style toolbars, the Main Toolbar on the left (with
the active tool highlighted), the drawing page and a step bar.  When a
step uses a menu command, the menu is drawn open with the command
highlighted (and its submenu or dialog box when there is one).

The drawing follows the method taught in the book:
  1. click with the Solid Bond tool to place the first bond,
  2. click the chain ends to add bonds one at a time,
  3. click the middle of a bond to make it double / triple,
  4. press a hotkey (o, n, ...) on an atom to change the element,
  5. type the name (and formula) as captions with the Text tool,
  6. File > Save As ... ChemDraw XML (*.cdxml).

Usage:
    pip install rdkit pillow
    python tools/make_step_gifs.py
"""
from __future__ import annotations

import importlib.util
import math
from collections import deque
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
from rdkit import Chem
from rdkit.Chem import Descriptors

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("build", HERE / "build_exercise_files.py")
build = importlib.util.module_from_spec(spec)
spec.loader.exec_module(build)

# ---------------------------------------------------------------- geometry
W, H = 940, 600
TITLE_H, MENU_H, GEN_H, STYLE_H = 24, 22, 30, 28
DOC_Y0 = TITLE_H + MENU_H + GEN_H + STYLE_H          # top of drawing page
MAIN_W = 62                                          # Main Toolbar width
STEP_H = 62                                          # step bar at the bottom
DOC_X0, DOC_X1, DOC_Y1 = MAIN_W + 8, W - 8, H - STEP_H - 6
BOND = 46
STEP_MS, MENU_MS, LAST_MS = 1500, 1900, 3200

BLUE = (51, 120, 215)
HILITE = (204, 228, 247)
BAR = (240, 240, 240)
EDGE = (185, 185, 185)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"


def font(size, bold=False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    try:
        return ImageFont.truetype(FONT_DIR + name, size)
    except OSError:
        return ImageFont.load_default()


F_LABEL, F_SUB = font(17), font(12)
F_CAP, F_CAP_B = font(15), font(15, True)
F_STEP, F_STEP_B = font(15), font(15, True)
F_UI, F_UI_B, F_SMALL = font(12), font(12, True), font(10)

HOTKEY = {"O": "o", "N": "n", "S": "s", "P": "p", "F": "f", "Cl": "l", "Br": "b", "H": "h"}
ELEMENT = {"O": "oxygen", "N": "nitrogen", "S": "sulfur", "Cl": "chlorine", "Br": "bromine", "H": "hydrogen"}

# ------------------------------------------------------- ChemDraw 18 menus
MENUS = ["File", "Edit", "View", "Object", "Structure", "Text", "Curves",
         "Color", "Search", "Add-ins", "Window", "Help"]
MENU_ITEMS = {
    "File": ["New Document", "Open...", "Close Window", "-", "Save", "Save As...", "Revert", "-",
             "Apply Document Settings from ▸", "Document Settings...", "Preferences...", "-",
             "Page Setup...", "Print...", "-", "Exit ChemDraw"],
    "Edit": ["Undo", "Redo", "-", "Cut", "Copy", "Copy As ▸", "Paste", "Paste Special ▸",
             "Clear", "-", "Select All"],
    "View": ["Show Main Toolbar", "Show Style Toolbar", "Show General Toolbar", "-",
             "Show Analysis Window", "Show Periodic Table Window", "-", "Magnify", "Reduce",
             "Actual Size", "Fit to Window", "-", "Show Rulers"],
    "Object": ["Fixed Lengths", "Fixed Angles", "-", "Bring to Front", "Send to Back", "-",
               "Group", "Ungroup", "Join", "-", "Align ▸", "Distribute ▸", "-",
               "Flip Horizontal", "Flip Vertical", "Rotate...", "Scale..."],
    "Structure": ["Check Structure", "Clean Up Structure", "-", "Expand Label", "Contract Label", "-",
                  "Convert Name to Structure", "Convert Structure to Name", "-",
                  "Predict 1H-NMR Shifts", "Predict 13C-NMR Shifts"],
    "Text": ["Font ▸", "Size ▸", "Style ▸", "-", "Left", "Center", "Right"],
}
SUBMENUS = {
    "Apply Document Settings from ▸": ["ACS Document 1996", "ACS Document 1996 (Mac)",
                                             "New Document", "RSC Document 2006", "Wiley Document"],
    "Align ▸": ["Left Edges", "Horizontal Centers", "Right Edges", "-",
                     "Top Edges", "Vertical Centers", "Bottom Edges"],
    "Distribute ▸": ["Horizontally", "Vertically"],
}

# Main Toolbar: two columns, (key, tooltip)
MAIN_TOOLS = [("lasso", "Lasso"), ("marquee", "Marquee"), ("bond", "Solid Bond"), ("eraser", "Eraser"),
              ("text", "Text"), ("pen", "Pen"), ("arrow", "Arrow"), ("orbital", "Orbital"),
              ("multi", "Multiple Bond"), ("chain", "Acyclic Chain"), ("wedge", "Wedged Bond"),
              ("hash", "Hashed Wedged Bond"), ("benzene", "Benzene"), ("cyclohex", "Cyclohexane Ring"),
              ("cyclopent", "Cyclopentane Ring"), ("cycloprop", "Cyclopropane Ring"),
              ("symbols", "Chemical Symbols"), ("bracket", "Brackets"), ("table", "Table"),
              ("templates", "Templates")]


# ---------------------------------------------------------------- text helpers
def chunks(text):
    out, i = [], 0
    while i < len(text):
        ch = text[i]
        if ch.isdigit():
            j = i
            while j < len(text) and text[j].isdigit():
                j += 1
            out.append((text[i:j], "sub")); i = j
        elif ch in "+-" and i == len(text) - 1:
            out.append((ch, "sup")); i += 1
        else:
            out.append((ch, "n")); i += 1
    return out


def formula_width(d, text, f=F_LABEL, fs=F_SUB):
    return sum(d.textlength(t, font=(fs if k != "n" else f)) for t, k in chunks(text))


def draw_formula(d, x, y, text, f=F_LABEL, fs=F_SUB, fill="black"):
    asc = f.getmetrics()[0]
    cx = x
    for t, k in chunks(text):
        if k == "n":
            d.text((cx, y - asc * 0.72), t, font=f, fill=fill)
            cx += d.textlength(t, font=f)
        else:
            dy = asc * 0.05 if k == "sub" else -asc * 0.75
            d.text((cx, y + dy), t, font=fs, fill=fill)
            cx += d.textlength(t, font=fs)
    return cx - x


def dashed_rect(d, x0, y0, x1, y1, dash=5, fill=(80, 80, 80)):
    for (a, b) in [((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))]:
        L = math.hypot(b[0] - a[0], b[1] - a[1])
        n = max(1, int(L // dash))
        for i in range(0, n, 2):
            t0, t1 = i / n, min(1, (i + 1) / n)
            d.line([(a[0] + (b[0] - a[0]) * t0, a[1] + (b[1] - a[1]) * t0),
                    (a[0] + (b[0] - a[0]) * t1, a[1] + (b[1] - a[1]) * t1)], fill=fill, width=1)


def wrap_text(d, x, y, text, maxw):
    line, cx = "", x
    for w in text.split():
        test = (line + " " + w).strip()
        if d.textlength(test, font=F_STEP) > maxw - (cx - 14):
            d.text((cx, y), line, font=F_STEP, fill="black")
            y += 20; line = w; cx = 14
        else:
            line = test
    d.text((cx, y), line, font=F_STEP, fill="black")


# ---------------------------------------------------------------- UI chrome
def menu_x_positions(d):
    xs, x = {}, 8
    for m in MENUS:
        w = d.textlength(m, font=F_UI) + 16
        xs[m] = (x, x + w)
        x += w
    return xs


def tool_icon(d, key, x, y, s=26):
    """Simple pictogram for a Main Toolbar button in the cell (x, y, s, s)."""
    c = (40, 40, 40)
    cx, cy = x + s / 2, y + s / 2
    if key == "lasso":
        d.ellipse([x + 5, y + 6, x + 21, y + 17], outline=c, width=1)
        d.line([(x + 9, y + 16), (x + 7, y + 22)], fill=c)
    elif key == "marquee":
        dashed_rect(d, x + 5, y + 6, x + 21, y + 20, dash=3, fill=c)
    elif key == "bond":
        d.line([(x + 6, y + 20), (x + 20, y + 6)], fill=c, width=2)
    elif key == "eraser":
        d.polygon([(x + 6, y + 16), (x + 14, y + 8), (x + 21, y + 14), (x + 13, y + 22)], outline=c, fill=(250, 200, 210))
    elif key == "text":
        d.text((x + 8, y + 4), "A", font=F_UI_B, fill=c)
    elif key == "pen":
        d.arc([x + 5, y + 6, x + 21, y + 22], 200, 340, fill=c, width=1)
    elif key == "arrow":
        d.line([(x + 5, cy), (x + 20, cy)], fill=c, width=1)
        d.polygon([(x + 21, cy), (x + 16, cy - 3), (x + 16, cy + 3)], fill=c)
    elif key == "orbital":
        d.ellipse([cx - 4, y + 4, cx + 4, cy], outline=c); d.ellipse([cx - 4, cy, cx + 4, y + 22], outline=c, fill=(170, 170, 170))
    elif key == "multi":
        d.line([(x + 6, y + 18), (x + 18, y + 6)], fill=c); d.line([(x + 9, y + 21), (x + 21, y + 9)], fill=c)
    elif key == "chain":
        d.line([(x + 4, y + 17), (x + 10, y + 9), (x + 16, y + 17), (x + 22, y + 9)], fill=c, width=1)
    elif key == "wedge":
        d.polygon([(x + 6, y + 20), (x + 20, y + 5), (x + 22, y + 9)], fill=c)
    elif key == "hash":
        for i in range(5):
            t = i / 4
            px, py = x + 6 + 14 * t, y + 20 - 14 * t
            d.line([(px - 2 * t, py - 2 * t), (px + 2 * t, py + 2 * t)], fill=c)
    elif key in ("benzene", "cyclohex"):
        pts = [(cx + 9 * math.cos(math.pi / 6 + k * math.pi / 3), cy + 9 * math.sin(math.pi / 6 + k * math.pi / 3)) for k in range(6)]
        d.polygon(pts, outline=c)
        if key == "benzene":
            d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], outline=c)
    elif key == "cyclopent":
        pts = [(cx + 9 * math.cos(-math.pi / 2 + k * 2 * math.pi / 5), cy + 9 * math.sin(-math.pi / 2 + k * 2 * math.pi / 5)) for k in range(5)]
        d.polygon(pts, outline=c)
    elif key == "cycloprop":
        d.polygon([(cx, y + 6), (x + 6, y + 20), (x + 20, y + 20)], outline=c)
    elif key == "symbols":
        d.ellipse([x + 6, y + 6, x + 20, y + 20], outline=c)
        d.text((x + 9, y + 4), "+", font=F_UI_B, fill=c)
    elif key == "bracket":
        d.text((x + 6, y + 4), "[ ]", font=F_UI, fill=c)
    elif key == "table":
        d.rectangle([x + 5, y + 7, x + 21, y + 19], outline=c); d.line([(x + 5, y + 13), (x + 21, y + 13)], fill=c); d.line([(x + 13, y + 7), (x + 13, y + 19)], fill=c)
    elif key == "templates":
        d.rectangle([x + 6, y + 6, x + 20, y + 20], outline=c); d.line([(x + 9, y + 15), (x + 13, y + 9), (x + 17, y + 15)], fill=c)
    # palette triangle
    if key in ("bond", "multi", "arrow", "orbital", "symbols", "bracket", "templates", "pen", "hash", "wedge"):
        d.polygon([(x + s - 2, y + s - 2), (x + s - 7, y + s - 2), (x + s - 2, y + s - 7)], fill=(90, 90, 90))


def draw_chrome(d, file_title, ui):
    # title bar
    d.rectangle([0, 0, W, TITLE_H], fill=(255, 255, 255))
    d.text((10, 5), f"ChemDraw Professional - [{file_title}]", font=F_UI, fill=(30, 30, 30))
    for k, sym in enumerate(["—", "□", "✕"]):
        d.text((W - 80 + k * 26, 4), sym, font=F_UI, fill=(60, 60, 60))
    # menu bar
    y0 = TITLE_H
    d.rectangle([0, y0, W, y0 + MENU_H], fill=(255, 255, 255))
    xs = menu_x_positions(d)
    for m, (a, b) in xs.items():
        if ui.get("menu") == m:
            d.rectangle([a, y0 + 1, b, y0 + MENU_H - 1], fill=HILITE, outline=BLUE)
        d.text((a + 8, y0 + 4), m, font=F_UI, fill="black")
    # General toolbar
    y1 = y0 + MENU_H
    d.rectangle([0, y1, W, y1 + GEN_H], fill=BAR)
    d.line([(0, y1), (W, y1)], fill=EDGE)
    labels = ["New", "Open", "Save", "Print", "|", "Undo", "Redo", "|", "Cut", "Copy", "Paste", "|", "Magnify", "Reduce"]
    x = 8
    for lab in labels:
        if lab == "|":
            d.line([(x + 2, y1 + 6), (x + 2, y1 + GEN_H - 6)], fill=EDGE); x += 8; continue
        w = d.textlength(lab, font=F_SMALL) + 12
        hl = ui.get("gen") == lab
        d.rectangle([x, y1 + 4, x + w, y1 + GEN_H - 4], fill=HILITE if hl else (250, 250, 250), outline=BLUE if hl else EDGE)
        d.text((x + 6, y1 + 9), lab, font=F_SMALL, fill=(40, 40, 40))
        x += w + 4
    d.rectangle([x + 10, y1 + 4, x + 70, y1 + GEN_H - 4], fill="white", outline=EDGE)
    d.text((x + 16, y1 + 9), "100%  ▾", font=F_SMALL, fill="black")
    # Style toolbar
    y2 = y1 + GEN_H
    d.rectangle([0, y2, W, y2 + STYLE_H], fill=BAR)
    d.line([(0, y2), (W, y2)], fill=EDGE)
    d.rectangle([8, y2 + 4, 120, y2 + STYLE_H - 4], fill="white", outline=EDGE)
    d.text((13, y2 + 8), "Arial            ▾", font=F_SMALL, fill="black")
    d.rectangle([126, y2 + 4, 166, y2 + STYLE_H - 4], fill="white", outline=EDGE)
    d.text((131, y2 + 8), "10   ▾", font=F_SMALL, fill="black")
    x = 176
    for lab in ["B", "I", "U", "x₂", "x²", "C₂H₆"]:
        w = 26 if len(lab) < 3 else 44
        key = {"C₂H₆": "formula", "B": "bold"}.get(lab, lab)
        hl = key in ui.get("style", ())
        d.rectangle([x, y2 + 4, x + w, y2 + STYLE_H - 4], fill=HILITE if hl else (250, 250, 250), outline=BLUE if hl else EDGE)
        f = F_UI_B if lab == "B" else F_UI
        d.text((x + (w - d.textlength(lab, font=f)) / 2, y2 + 6), lab, font=f, fill="black")
        x += w + 4
    d.text((x + 10, y2 + 8), "Formula style → subscripts", font=F_SMALL, fill=(120, 120, 120)) if "formula" in ui.get("style", ()) else None
    # Main Toolbar (two columns, left)
    d.rectangle([0, DOC_Y0, MAIN_W, H - STEP_H], fill=BAR)
    d.line([(MAIN_W, DOC_Y0), (MAIN_W, H - STEP_H)], fill=EDGE)
    for k, (key, tip) in enumerate(MAIN_TOOLS):
        col, row = k % 2, k // 2
        x, y = 4 + col * 28, DOC_Y0 + 6 + row * 28
        active = ui.get("tool") == key
        d.rectangle([x, y, x + 26, y + 26], fill=HILITE if active else (248, 248, 248), outline=BLUE if active else EDGE)
        tool_icon(d, key, x, y)
    # page edge
    d.rectangle([DOC_X0 - 2, DOC_Y0 + 4, W - 4, H - STEP_H - 2], outline=(220, 220, 220))
    return xs


def draw_menu(d, xs, ui):
    m = ui.get("menu")
    if not m:
        return
    items = MENU_ITEMS.get(m, [])
    a, _ = xs[m]
    x0, y0 = a, TITLE_H + MENU_H
    w = max(d.textlength(t, font=F_UI) for t in items) + 46
    hgt = sum(8 if t == "-" else 21 for t in items) + 6
    d.rectangle([x0 + 3, y0 + 3, x0 + w + 3, y0 + hgt + 3], fill=(170, 170, 170))
    d.rectangle([x0, y0, x0 + w, y0 + hgt], fill="white", outline=(150, 150, 150))
    y = y0 + 3
    sub_anchor = None
    for t in items:
        if t == "-":
            d.line([(x0 + 6, y + 4), (x0 + w - 6, y + 4)], fill=(215, 215, 215)); y += 8; continue
        hl = t == ui.get("item")
        if hl:
            d.rectangle([x0 + 2, y, x0 + w - 2, y + 20], fill=BLUE)
            sub_anchor = (x0 + w - 2, y)
        label = t.replace(" ▸", "")
        d.text((x0 + 24, y + 3), label, font=F_UI, fill="white" if hl else "black")
        if "▸" in t:
            d.text((x0 + w - 16, y + 3), "▸", font=F_UI, fill="white" if hl else "black")
        y += 21
    sub = SUBMENUS.get(ui.get("item"))
    if sub and sub_anchor:
        sx, sy = sub_anchor
        sw = max(d.textlength(t, font=F_UI) for t in sub) + 40
        sh = sum(8 if t == "-" else 21 for t in sub) + 6
        d.rectangle([sx + 3, sy + 3, sx + sw + 3, sy + sh + 3], fill=(170, 170, 170))
        d.rectangle([sx, sy, sx + sw, sy + sh], fill="white", outline=(150, 150, 150))
        y = sy + 3
        for t in sub:
            if t == "-":
                d.line([(sx + 6, y + 4), (sx + sw - 6, y + 4)], fill=(215, 215, 215)); y += 8; continue
            hl = t == ui.get("subitem")
            if hl:
                d.rectangle([sx + 2, y, sx + sw - 2, y + 20], fill=BLUE)
            d.text((sx + 20, y + 3), t, font=F_UI, fill="white" if hl else "black")
            y += 21


def draw_dialog(d, ui):
    dlg = ui.get("dialog")
    if not dlg:
        return
    if dlg[0] == "save":
        _, fname, ftype = dlg
        w, h = 470, 200
        x0, y0 = (W - w) / 2 + 30, DOC_Y0 + 70
        d.rectangle([x0 + 4, y0 + 4, x0 + w + 4, y0 + h + 4], fill=(160, 160, 160))
        d.rectangle([x0, y0, x0 + w, y0 + h], fill=(250, 250, 250), outline=(120, 120, 120))
        d.rectangle([x0, y0, x0 + w, y0 + 26], fill=(255, 255, 255), outline=(120, 120, 120))
        d.text((x0 + 10, y0 + 6), "Save As", font=F_UI_B, fill="black")
        d.text((x0 + 16, y0 + 42), "Save in:   Documents ▸ ChemDraw Exercises", font=F_UI, fill=(60, 60, 60))
        d.text((x0 + 16, y0 + 82), "File name:", font=F_UI, fill="black")
        d.rectangle([x0 + 110, y0 + 78, x0 + w - 16, y0 + 100], fill="white", outline=BLUE)
        d.text((x0 + 116, y0 + 82), fname, font=F_UI, fill="black")
        d.text((x0 + 16, y0 + 116), "Save as type:", font=F_UI, fill="black")
        d.rectangle([x0 + 110, y0 + 112, x0 + w - 16, y0 + 134], fill="white", outline=EDGE)
        d.text((x0 + 116, y0 + 116), ftype + "   ▾", font=F_UI, fill="black")
        for k, (lab, hl) in enumerate([("Save", True), ("Cancel", False)]):
            bx = x0 + w - 180 + k * 86
            d.rectangle([bx, y0 + h - 40, bx + 76, y0 + h - 14], fill=HILITE if hl else (240, 240, 240), outline=BLUE if hl else EDGE)
            d.text((bx + (76 - d.textlength(lab, font=F_UI)) / 2, y0 + h - 34), lab, font=F_UI, fill="black")
    elif dlg[0] == "check":
        w, h = 330, 120
        x0, y0 = (W - w) / 2 + 30, DOC_Y0 + 90
        d.rectangle([x0 + 4, y0 + 4, x0 + w + 4, y0 + h + 4], fill=(160, 160, 160))
        d.rectangle([x0, y0, x0 + w, y0 + h], fill=(250, 250, 250), outline=(120, 120, 120))
        d.rectangle([x0, y0, x0 + w, y0 + 26], fill="white", outline=(120, 120, 120))
        d.text((x0 + 10, y0 + 6), "ChemDraw", font=F_UI_B, fill="black")
        d.ellipse([x0 + 16, y0 + 42, x0 + 40, y0 + 66], fill=BLUE)
        d.text((x0 + 25, y0 + 45), "i", font=F_UI_B, fill="white")
        d.text((x0 + 54, y0 + 46), dlg[1], font=F_UI, fill="black")
        bx = x0 + w - 92
        d.rectangle([bx, y0 + h - 36, bx + 76, y0 + h - 12], fill=HILITE, outline=BLUE)
        d.text((bx + 30, y0 + h - 31), "OK", font=F_UI, fill="black")


def draw_analysis(d, ui):
    an = ui.get("analysis")
    if not an:
        return
    w, h = 250, 132 + 12
    x0, y0 = W - w - 20, H - STEP_H - h - 16
    d.rectangle([x0 + 3, y0 + 3, x0 + w + 3, y0 + h + 3], fill=(170, 170, 170))
    d.rectangle([x0, y0, x0 + w, y0 + h], fill="white", outline=(120, 120, 120))
    d.rectangle([x0, y0, x0 + w, y0 + 22], fill=BAR, outline=(120, 120, 120))
    d.text((x0 + 8, y0 + 4), "Analysis", font=F_UI_B, fill="black")
    y = y0 + 30
    for k, v in an:
        d.text((x0 + 10, y), k + ":", font=F_UI, fill=(60, 60, 60))
        if k == "Formula":
            draw_formula(d, x0 + 120, y + 10, v, F_UI, F_SMALL)
        else:
            d.text((x0 + 120, y), v, font=F_UI, fill="black")
        y += 24


# ---------------------------------------------------------------- scene
class Scene:
    def __init__(self):
        self.bonds, self.atoms, self.labels = {}, set(), {}
        self.captions, self.boxes = [], []
        self.cursor = self.hot = None

    def frame(self, mols_px, step_no, step_text, file_title, ui):
        im = Image.new("RGB", (W, H), "white")
        d = ImageDraw.Draw(im)
        xs = draw_chrome(d, file_title, ui)
        for (mi, bi), order in self.bonds.items():
            mol, pos = mols_px[mi]
            b = mol.GetBondWithIdx(bi)
            (x1, y1), (x2, y2) = pos[b.GetBeginAtomIdx()], pos[b.GetEndAtomIdx()]
            L = math.hypot(x2 - x1, y2 - y1)
            px, py = -(y2 - y1) / L, (x2 - x1) / L
            for o in {1: [0], 2: [-2.6, 2.6], 3: [-4.2, 0, 4.2]}[order]:
                d.line([(x1 + px * o, y1 + py * o), (x2 + px * o, y2 + py * o)], fill="black", width=2)
        for (mi, ai), txt in self.labels.items():
            mol, pos = mols_px[mi]
            x, y = pos[ai]
            sym = mol.GetAtomWithIdx(ai).GetSymbol()
            reverse = sym != "H" and txt.startswith("H")
            sw, tw = d.textlength(sym, font=F_LABEL), formula_width(d, txt)
            x0 = x + sw / 2 - tw if reverse else x - sw / 2
            d.rectangle([x0 - 2, y - 10, x0 + tw + 2, y + 9], fill="white")
            draw_formula(d, x0, y + 6, txt)
        for (x, y, txt, bold, is_formula) in self.captions:
            if is_formula:
                w = formula_width(d, txt, F_CAP, F_SUB)
                draw_formula(d, x - w / 2, y + 12, txt, F_CAP, F_SUB)
            else:
                f = F_CAP_B if bold else F_CAP
                d.text((x - d.textlength(txt, font=f) / 2, y), txt, font=f, fill="black")
        for box in self.boxes:
            dashed_rect(d, *box)
        if self.hot:
            x, y = self.hot
            d.rectangle([x - 7, y - 7, x + 7, y + 7], outline=(30, 110, 230), width=2)
        if self.cursor:
            x, y = self.cursor
            d.line([(x - 7, y), (x + 7, y)], fill=(200, 30, 30), width=2)
            d.line([(x, y - 7), (x, y + 7)], fill=(200, 30, 30), width=2)
        draw_analysis(d, ui)
        draw_menu(d, xs, ui)
        draw_dialog(d, ui)
        # step bar
        d.rectangle([0, H - STEP_H, W, H], fill=(245, 245, 235))
        d.line([(0, H - STEP_H), (W, H - STEP_H)], fill=(200, 200, 180))
        lab = f"Step {step_no}: "
        d.text((14, H - STEP_H + 11), lab, font=F_STEP_B, fill=(20, 70, 140))
        wrap_text(d, 14 + d.textlength(lab, font=F_STEP_B), H - STEP_H + 11, step_text, W - 28)
        return im


# ---------------------------------------------------------------- layout
def layout(mols):
    placed, widths = [], []
    for m in mols:
        conf = m.GetConformer()
        xs = [conf.GetAtomPosition(i).x / 1.5 * BOND for i in range(m.GetNumAtoms())]
        ys = [-conf.GetAtomPosition(i).y / 1.5 * BOND for i in range(m.GetNumAtoms())]
        placed.append((xs, ys)); widths.append(max(max(xs) - min(xs), 60))
    gap = 100
    total = sum(widths) + gap * (len(mols) - 1)
    x = DOC_X0 + (DOC_X1 - DOC_X0 - total) / 2
    cy = DOC_Y0 + (DOC_Y1 - DOC_Y0) * 0.38
    out = []
    for (xs, ys), w, m in zip(placed, widths, mols):
        ox = x + (w - (max(xs) - min(xs))) / 2 - min(xs)
        oy = cy - (min(ys) + max(ys)) / 2
        out.append((m, [(xs[i] + ox, ys[i] + oy) for i in range(len(xs))]))
        x += w + gap
    return out


def bond_order_bfs(mol, pos):
    start = min(range(mol.GetNumAtoms()), key=lambda i: (mol.GetAtomWithIdx(i).GetSymbol() == "H", pos[i][0]))
    seen, order, q = {start}, [], deque([start])
    while q:
        a = q.popleft()
        for n in sorted(mol.GetAtomWithIdx(a).GetNeighbors(), key=lambda n: pos[n.GetIdx()][0]):
            if n.GetIdx() not in seen:
                seen.add(n.GetIdx()); q.append(n.GetIdx())
                order.append((mol.GetBondBetweenAtoms(a, n.GetIdx()).GetIdx(), a, n.GetIdx()))
    return order


def mol_box(pos, pad=14):
    xs, ys = [p[0] for p in pos], [p[1] for p in pos]
    return min(xs) - pad, min(ys) - pad, max(xs) + pad, max(ys) + pad


def analysis_rows(mol, ftext):
    return [("Formula", ftext),
            ("Exact Mass", f"{Descriptors.ExactMolWt(mol):.2f}"),
            ("Molecular Weight", f"{Descriptors.MolWt(mol):.2f}"),
            ("m/z", f"{Descriptors.ExactMolWt(mol):.2f} (100.0%)")]


# ---------------------------------------------------------------- step script
def script(ex):
    mols = [build.mol_from_smiles(it[0]) for it in ex["items"]]
    mp = layout(mols)
    sc = Scene()
    frames = []
    state = {"title": "Document 1", "analysis": None}
    lowest = max(p[1] for _, pos in mp for p in pos)
    cap_y = max(DOC_Y0 + (DOC_Y1 - DOC_Y0) * 0.38 + 52, lowest + 26)

    def snap(text, hold=STEP_MS, **ui):
        ui.setdefault("analysis", state["analysis"])
        frames.append((sc.frame(mp, len(frames) + 1, text, state["title"], ui), hold))

    def menu(text, m, item, sub=None, **ui):
        snap(text, MENU_MS, menu=m, item=item, subitem=sub, **ui)

    snap("Choose File > New Document. A blank page opens with the Main Toolbar on the left.",
         menu="File", item="New Document", hold=MENU_MS)

    if ex.get("file") == "Ch02_ACS_Butanol":
        menu("Choose File > Apply Document Settings from > ACS Document 1996.",
             "File", "Apply Document Settings from ▸", "ACS Document 1996")

    for mi, ((mol, pos), item) in enumerate(zip(mp, ex["items"])):
        name = item[1]
        word = f" for {name}" if name and len(mp) > 1 else ""
        steps = bond_order_bfs(mol, pos)
        for k, (bi, a, n) in enumerate(steps):
            sc.bonds[(mi, bi)] = 1
            sc.cursor = pos[n]
            if k == 0:
                snap(f"Click the Solid Bond tool on the Main Toolbar, then click an empty part of the page{word}. "
                     "One bond appears.", tool="bond")
            else:
                snap("Click the end atom again: a new bond grows from it at the correct angle.", tool="bond")
        sc.cursor = None
        for (bi, a, n) in steps:
            b = mol.GetBondWithIdx(bi)
            target = {Chem.BondType.DOUBLE: 2, Chem.BondType.TRIPLE: 3}.get(b.GetBondType(), 1)
            mid = ((pos[a][0] + pos[n][0]) / 2, (pos[a][1] + pos[n][1]) / 2)
            for o in range(2, target + 1):
                sc.bonds[(mi, bi)] = o
                sc.cursor = mid
                snap("Click the middle of the bond with the Solid Bond tool: it becomes a "
                     + ("double bond." if o == 2 else "triple bond (second click)."), tool="bond")
            sc.cursor = None
        hetero = [a for a in mol.GetAtoms() if a.GetSymbol() != "C"]
        hs = [a for a in hetero if a.GetSymbol() == "H"]
        for at in [a for a in hetero if a.GetSymbol() != "H"]:
            i = at.GetIdx()
            nbr_dx = [pos[nb.GetIdx()][0] - pos[i][0] for nb in at.GetNeighbors()]
            reverse = bool(nbr_dx) and at.GetTotalNumHs() > 0 and all(dx > 0.5 for dx in nbr_dx)
            txt = build.label_text(at, reverse)
            if at.GetFormalCharge():
                txt = txt[:-1]
            sc.hot = pos[i]
            snap("Keep the Solid Bond tool. Point at the atom (a small blue box appears) but do not click.", tool="bond")
            sc.labels[(mi, i)] = txt
            key = HOTKEY.get(at.GetSymbol(), at.GetSymbol().lower())
            snap(f"Press the {key} key: the carbon becomes {ELEMENT.get(at.GetSymbol(), at.GetSymbol())} "
                 f"and ChemDraw writes {txt} by itself.", tool="bond")
            sc.hot = None
        if hs:
            for at in hs:
                sc.labels[(mi, at.GetIdx())] = "H"
            snap("Point at each end atom and press h: the four ends become explicit hydrogens.", tool="bond")
        for at in hetero:
            if at.GetFormalCharge():
                sc.labels[(mi, at.GetIdx())] = build.label_text(at, False)
                sc.cursor = pos[at.GetIdx()]
                snap(f"Open the Chemical Symbols palette, choose the positive charge and click the "
                     f"{at.GetSymbol()} atom. The charge belongs to the atom, not to a caption.", tool="symbols")
                sc.cursor = None
        x0, y0, x1, y1 = mol_box(pos)
        cx = (x0 + x1) / 2
        if name:
            sc.cursor = (cx, cap_y - 6)
            sc.captions.append((cx, cap_y, name, False, False))
            snap(f"Click the Text tool, click the empty space below the structure and type {name}.", tool="text")
            sc.cursor = None
            if ex.get("bold_names"):
                sc.captions[-1] = (cx, cap_y, name, True, False)
                snap("Select the caption and set Arial 10 pt, Bold on the Style toolbar.", tool="text", style=("bold",))
        if item[2]:
            f = item[3] if len(item) > 3 else build.formula(mol)
            sc.captions.append((cx, cap_y + (22 if name else 0), f, False, True))
            snap(f"Type {f} under the name, select it and click the Formula button on the Style toolbar.",
                 tool="text", style=("formula",))

    # extra menu steps that the book asks for
    fname = ex["file"]
    first_mol, first_ftext = mp[0][0], (ex["items"][0][3] if len(ex["items"][0]) > 3 else build.formula(mp[0][0]))
    if fname in ("Ch01_Menus", "Ch02_ACS_Butanol"):
        x0, y0, x1, y1 = mol_box(mp[0][1])
        sc.boxes = [(x0, y0, x1, y1)]
        menu("Select the structure, then choose View > Show Analysis Window.", "View", "Show Analysis Window",
             tool="marquee")
        state["analysis"] = analysis_rows(first_mol, first_ftext)
        snap(f"The Analysis window shows the formula {first_ftext} and the molecular weight "
             f"{Descriptors.MolWt(first_mol):.2f}.", tool="marquee")
    if fname == "Ch01_Menus":
        menu("Choose Structure > Clean Up Structure: bond lengths and angles become regular.",
             "Structure", "Clean Up Structure", tool="marquee")
        menu("Choose Structure > Convert Structure to Name: ChemDraw gives butan-1-ol (1-butanol).",
             "Structure", "Convert Structure to Name", tool="marquee")
        menu("Choose Object > Flip Horizontal: the picture flips, the compound stays the same.",
             "Object", "Flip Horizontal", tool="marquee")
        sc.boxes = []

    if ex.get("group"):
        allbox = []
        for mi, (mol, pos) in enumerate(mp):
            x0, y0, x1, y1 = mol_box(pos)
            allbox.append((x0 - 14, y0, x1 + 14, cap_y + 50))
        sc.boxes = allbox[:1]
        menu("Marquee one structure with its captions, then choose Object > Group. Repeat for each.",
             "Object", "Group", tool="marquee")
        sc.boxes = allbox
        menu("Select the three groups and choose Object > Align > Vertical Centers.",
             "Object", "Align ▸", "Vertical Centers", tool="marquee")
        menu("Then choose Object > Distribute > Horizontally: the spaces become equal.",
             "Object", "Distribute ▸", "Horizontally", tool="marquee")
    if len(mp) > 1 or ex.get("group") or fname in ("Ch03_Ethanol",):
        menu("Choose Edit > Select All, then Structure > Check Structure.", "Structure", "Check Structure",
             tool="marquee")
        snap("ChemDraw reports that the structure is correct: no warnings. Click OK.",
             tool="marquee", dialog=("check", "No problems were found."))
    sc.boxes = []

    # save
    menu("Choose File > Save As...", "File", "Save As...")
    snap(f"Type {fname} as the file name, choose ChemDraw XML (*.cdxml) and click Save.",
         dialog=("save", fname, "ChemDraw XML (*.cdxml)"))
    state["title"] = f"{fname}.cdxml"
    if fname == "Ch02_ACS_Butanol":
        menu("Choose File > Save As... again to make a picture copy.", "File", "Save As...")
        snap("Choose Portable Network Graphics (*.png) and click Save: a picture copy with the same name.",
             dialog=("save", fname, "Portable Network Graphics (*.png)"))
    snap(f"Done. The editable master {fname}.cdxml is saved; the title bar shows its name.", hold=LAST_MS)
    return frames


def main():
    root = HERE.parent
    for chapter, exercises in build.CHAPTERS.items():
        for ex in exercises:
            frames = script(ex)
            imgs = [f.convert("P", palette=Image.ADAPTIVE, colors=96) for f, _ in frames]
            out = root / chapter / f"{ex['file']}_steps.gif"
            imgs[0].save(out, save_all=True, append_images=imgs[1:],
                         duration=[ms for _, ms in frames], loop=0, optimize=True)
            print(f"{out.relative_to(root)}  ({len(frames)} steps)")


if __name__ == "__main__":
    main()
