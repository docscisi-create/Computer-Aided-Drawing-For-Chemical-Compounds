#!/usr/bin/env python3
"""
Build the exercise files for the book
"Computer-Aided Drawing For Chemical Compounds" (ChemDraw 18).

For every exercise named in the book this script writes:
  * <name>.cdxml  - editable ChemDraw XML master (ACS Document 1996 settings)
  * <name>.mol / <name>.sdf - MDL exchange file (one / several structures)
  * <name>.smi    - SMILES with the compound names
  * <name>.png    - picture copy of the expected result

It then reads every .cdxml back with RDKit and checks the molecular
formulas against the values given in the book.

Usage:
    pip install rdkit
    python tools/build_exercise_files.py
"""
from __future__ import annotations

import math
import sys
from pathlib import Path
from xml.sax.saxutils import escape

from rdkit import Chem
from rdkit.Chem import AllChem, Descriptors, rdMolDescriptors
from rdkit.Chem.Draw import rdMolDraw2D

ROOT = Path(__file__).resolve().parent.parent

# ACS Document 1996 values (Chapter 2, Section 2.9)
BOND_LENGTH = 14.4   # pt
FONT_ID = 3          # Arial
LABEL_SIZE = 10
CAPTION_SIZE = 10
FACE_BOLD = 1
FACE_FORMULA = 96

# --------------------------------------------------------------------------
# Exercise catalogue: chapter folder -> list of exercises
#   item = (SMILES, name caption or None, show formula caption?[, formula text])
#   named=True  -> file name appears in the book
#   named=False -> additional file for a step-by-step activity
# --------------------------------------------------------------------------
CHAPTERS = {
    "Chapter01_ChemDraw-and-Digital-Chemical-Communication": [
        dict(file="Ch01_Isomers", section="1.3", named=True,
             title="Worked example comparing two isomers",
             items=[("CCO", "Ethanol", False), ("COC", "Methoxymethane", False)],
             expect=["C2H6O", "C2H6O"]),
        dict(file="Ch01_File", section="1.7 (File menu - Try it now)", named=True,
             title="One bond saved, closed and reopened",
             items=[("CC", None, False)], expect=["C2H6"]),
        dict(file="Ch01_Menus", section="1.7 (Guided exercise: exploring the menus)", named=True,
             title="1-Butanol used to explore the menus",
             items=[("CCCCO", "1-Butanol", False)], expect=["C4H10O"]),
        dict(file="Ch01_Practice_Propane", section="1.8 (Practice)", named=False,
             title="Practice answer: propane",
             items=[("CCC", "Propane", True)], expect=["C3H8"]),
    ],
    "Chapter02_Getting-Started-with-the-ChemDraw-Interface": [
        dict(file="Ch02_First_Drawing", section="2.3", named=True,
             title="Your first saved document (one C-C bond)",
             items=[("CC", None, False)], expect=["C2H6"]),
        dict(file="Ch02_Correction", section="2.5 (Fixing a wrong click)", named=False,
             title="Chain of three bonds after Edit > Undo",
             items=[("CCCC", None, False)], expect=["C4H10"]),
        dict(file="Ch02_ACS_Butanol", section="2.9 (Guided exercise)", named=True,
             title="Butan-1-ol drawn in ACS Document 1996 style",
             items=[("CCCCO", "Butan-1-ol", True)], expect=["C4H10O"]),
        dict(file="Ch02_A", section="2.10 (Practice)", named=True,
             title="Practice document A",
             items=[("CCC", "Propane", False)], expect=["C3H8"]),
        dict(file="Ch02_B", section="2.10 (Practice)", named=True,
             title="Practice document B",
             items=[("CCO", "Ethanol", False)], expect=["C2H6O"]),
    ],
    "Chapter03_Selection-Bond-Atom-and-Text-Tools": [
        dict(file="Ch03_Selection_Propanol", section="3.1 (Your first selection)", named=False,
             title="Propan-1-ol for practising Marquee and Lasso",
             items=[("CCCO", "Propan-1-ol", False)], expect=["C3H8O"]),
        dict(file="Ch03_Pentane", section="3.3 (Drawing a chain by clicking)", named=False,
             title="Pentane drawn by clicking chain ends",
             items=[("CCCCC", "Pentane", True)], expect=["C5H12"]),
        dict(file="Ch03_Bond_Orders", section="3.4", named=False,
             title="Single, double and triple bonds",
             items=[("CC", "Ethane", False), ("C=C", "Ethene", False), ("C#C", "Ethyne", False)],
             expect=["C2H6", "C2H4", "C2H2"]),
        dict(file="Ch03_Hotkeys", section="3.5 (Changing atoms with hotkeys)", named=False,
             title="2-Aminoethanol made with the o and n hotkeys",
             items=[("NCCO", "2-Aminoethanol", False)], expect=["C2H7NO"]),
        dict(file="Ch03_Ethanol", section="3.6", named=True,
             title="Worked example: drawing ethanol",
             items=[("CCO", "Ethanol", False)], expect=["C2H6O"]),
        dict(file="Ch03_Arranged", section="3.11 (Guided exercise)", named=True,
             title="Grouped, aligned and distributed structures with formula captions",
             items=[("CC", "Ethane", True), ("C=C", "Ethene", True), ("C#C", "Ethyne", True)],
             expect=["C2H6", "C2H4", "C2H2"], group=True, bold_names=True),
        dict(file="Ch03_Practice", section="3.12 (Practice)", named=True,
             title="Propene, propan-1-ol and the ammonium ion",
             items=[("C=CC", "Propene", True), ("CCCO", "Propan-1-ol", True),
                    ("[H][N+]([H])([H])[H]", "Ammonium ion", True, "NH4+")],
             expect=["C3H6", "C3H8O", "H4N+"]),
    ],
}


# --------------------------------------------------------------------------
# helpers
# --------------------------------------------------------------------------
def mol_from_smiles(smi: str) -> Chem.Mol:
    params = Chem.SmilesParserParams()
    params.removeHs = False          # keep the explicit H of ammonium
    mol = Chem.MolFromSmiles(smi, params)
    AllChem.Compute2DCoords(mol)
    _orient_horizontally(mol)
    return mol


def _orient_horizontally(mol: Chem.Mol) -> None:
    """Rotate so the longest atom-atom axis is horizontal (zigzag chains)."""
    conf = mol.GetConformer()
    pts = [conf.GetAtomPosition(i) for i in range(mol.GetNumAtoms())]
    if len(pts) < 2:
        return
    best, pair = -1.0, (0, 1)
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            d = (pts[i].x - pts[j].x) ** 2 + (pts[i].y - pts[j].y) ** 2
            if d > best + 1e-6:
                best, pair = d, (i, j)
    a, b = pts[pair[0]], pts[pair[1]]
    ang = -math.atan2(b.y - a.y, b.x - a.x)
    c, s = math.cos(ang), math.sin(ang)
    for i, p in enumerate(pts):
        conf.SetAtomPosition(i, (p.x * c - p.y * s, p.x * s + p.y * c, 0.0))
    # if a heteroatom ended up on the left, mirror so it reads left-to-right
    xs = [conf.GetAtomPosition(i).x for i in range(mol.GetNumAtoms())]
    het = [i for i, at in enumerate(mol.GetAtoms()) if at.GetSymbol() not in ("C", "H")]
    if het and mol.GetNumAtoms() > 2:
        mid = (max(xs) + min(xs)) / 2
        if all(xs[i] < mid for i in het) and mol.GetAtomWithIdx(het[0]).GetSymbol() == "O":
            for i in range(mol.GetNumAtoms()):
                p = conf.GetAtomPosition(i)
                conf.SetAtomPosition(i, (-p.x, p.y, 0.0))


def formula(mol: Chem.Mol) -> str:
    return rdMolDescriptors.CalcMolFormula(mol)


def label_text(atom: Chem.Atom, reversed_: bool) -> str:
    sym = atom.GetSymbol()
    nh = atom.GetTotalNumHs()
    h = "" if nh == 0 else ("H" if nh == 1 else f"H{nh}")
    charge = atom.GetFormalCharge()
    ch = "" if charge == 0 else ("+" if charge == 1 else "-" if charge == -1 else f"{abs(charge)}{'+' if charge > 0 else '-'}")
    return (h + sym + ch) if reversed_ else (sym + h + ch)


def pretty(f: str) -> str:
    """C2H6O -> C<sub>2</sub>H<sub>6</sub>O (RDKit legend markup)."""
    import re
    f = re.sub(r"(\d+)", r"<sub>\1</sub>", f)
    return re.sub(r"([+-])$", r"<sup>\1</sup>", f)


def text_width(txt: str, size: float) -> float:
    w = 0.0
    for ch in txt:
        w += size * (0.42 if ch.isdigit() else 0.72 if ch.isalpha() else 0.58)
    return w


class IdGen:
    def __init__(self, start: int = 10):
        self.n = start

    def __call__(self) -> int:
        self.n += 1
        return self.n


def cdxml_for(ex: dict, mols: list[Chem.Mol]) -> str:
    gid = IdGen()
    scale = BOND_LENGTH / 1.5          # RDKit 2D bond length is 1.5
    x_cursor, y_base = 80.0, 140.0
    gap = 60.0
    blocks, bbox = [], [1e9, 1e9, -1e9, -1e9]

    def grow(x0, y0, x1, y1):
        bbox[0], bbox[1] = min(bbox[0], x0), min(bbox[1], y0)
        bbox[2], bbox[3] = max(bbox[2], x1), max(bbox[3], y1)

    for item, mol in zip(ex["items"], mols):
        smi, name, show_formula = item[:3]
        ftext = item[3] if len(item) > 3 else formula(mol)
        conf = mol.GetConformer()
        xs = [conf.GetAtomPosition(i).x * scale for i in range(mol.GetNumAtoms())]
        ys = [-conf.GetAtomPosition(i).y * scale for i in range(mol.GetNumAtoms())]
        w = max(xs) - min(xs)
        h = max(ys) - min(ys)
        ox = x_cursor - min(xs)
        oy = y_base - (min(ys) + h / 2)
        pos = [(xs[i] + ox, ys[i] + oy) for i in range(len(xs))]
        frag_id = gid()
        node_ids = {}
        parts = [f'<fragment id="{frag_id}">']
        for at in mol.GetAtoms():
            i = at.GetIdx()
            nid = gid()
            node_ids[i] = nid
            x, y = pos[i]
            attrs = f'id="{nid}" p="{x:.2f} {y:.2f}" Z="{nid}" AS="N"'
            if at.GetSymbol() == "C" and at.GetFormalCharge() == 0:
                parts.append(f"<n {attrs}/>")
                continue
            nh = at.GetTotalNumHs()
            attrs += f' Element="{at.GetAtomicNum()}" NumHydrogens="{nh}" NeedsClean="yes"'
            if at.GetFormalCharge():
                attrs += f' Charge="{at.GetFormalCharge()}"'
            # put the hydrogens on the side away from the bonds
            nbr_dx = [pos[n.GetIdx()][0] - x for n in at.GetNeighbors()]
            reverse = bool(nbr_dx) and nh > 0 and all(dx > 0.5 for dx in nbr_dx)
            txt = label_text(at, reverse)
            sym_w = text_width(at.GetSymbol(), LABEL_SIZE)
            if reverse:
                tx = x + sym_w / 2 - text_width(txt, LABEL_SIZE)
                just = ' LabelJustification="Right" LabelAlignment="Right"'
            else:
                tx = x - sym_w / 2
                just = ' LabelJustification="Left" LabelAlignment="Left"'
            ty = y + 3.6
            parts.append(
                f'<n {attrs}><t id="{gid()}" p="{tx:.2f} {ty:.2f}"{just}>'
                f'<s font="{FONT_ID}" size="{LABEL_SIZE}" color="0" face="{FACE_FORMULA}">{escape(txt)}</s></t></n>')
        for bd in mol.GetBonds():
            bid = gid()
            order = {Chem.BondType.SINGLE: "", Chem.BondType.DOUBLE: ' Order="2"',
                     Chem.BondType.TRIPLE: ' Order="3"'}[bd.GetBondType()]
            parts.append(f'<b id="{bid}" Z="{bid}" B="{node_ids[bd.GetBeginAtomIdx()]}" '
                         f'E="{node_ids[bd.GetEndAtomIdx()]}"{order}/>')
        parts.append("</fragment>")

        left = min(p[0] for p in pos) - 6
        right = max(p[0] for p in pos) + 6
        top = min(p[1] for p in pos) - 8
        bottom = max(p[1] for p in pos) + 8
        cx = (left + right) / 2
        cap_y = y_base + 34
        if name:
            face = FACE_BOLD if ex.get("bold_names") else 0
            tid = gid()
            parts.append(
                f'<t id="{tid}" p="{cx:.2f} {cap_y:.2f}" Z="{tid}" Justification="Center" '
                f'CaptionJustification="Center"><s font="{FONT_ID}" size="{CAPTION_SIZE}" color="0" '
                f'face="{face}">{escape(name)}</s></t>')
            bottom = max(bottom, cap_y + 3)
        if show_formula:
            tid = gid()
            fy = cap_y + (14 if name else 0)
            parts.append(
                f'<t id="{tid}" p="{cx:.2f} {fy:.2f}" Z="{tid}" Justification="Center" '
                f'CaptionJustification="Center"><s font="{FONT_ID}" size="{CAPTION_SIZE}" color="0" '
                f'face="{FACE_FORMULA}">{escape(ftext)}</s></t>')
            bottom = max(bottom, fy + 3)
        grow(left, top, right, bottom)
        body = "\n".join(parts)
        if ex.get("group"):
            body = f'<group id="{gid()}">\n{body}\n</group>'
        blocks.append(body)
        x_cursor += max(w, 50) + gap

    bb = f"{bbox[0]:.2f} {bbox[1]:.2f} {bbox[2]:.2f} {bbox[3]:.2f}"
    return f"""<?xml version="1.0" encoding="UTF-8" ?>
<!DOCTYPE CDXML SYSTEM "http://www.cambridgesoft.com/xml/cdxml.dtd" >
<CDXML
 CreationProgram="build_exercise_files.py (Computer-Aided Drawing For Chemical Compounds - E. J. Baker, Y. M. Mohialden, R. M. Abdul-Amir)"
 Name="{ex['file']}.cdxml"
 BoundingBox="{bb}"
 LabelFont="{FONT_ID}" LabelSize="{LABEL_SIZE}" LabelFace="{FACE_FORMULA}"
 CaptionFont="{FONT_ID}" CaptionSize="{CAPTION_SIZE}"
 HashSpacing="2.5" MarginWidth="1.6" LineWidth="0.6" BoldWidth="2"
 BondLength="{BOND_LENGTH}" BondSpacing="18" ChainAngle="120"
 LabelJustification="Auto" CaptionJustification="Left"
 PrintMargins="36 36 36 36" color="0" bgcolor="1">
<colortable>
<color r="1" g="1" b="1"/>
<color r="0" g="0" b="0"/>
</colortable>
<fonttable>
<font id="{FONT_ID}" charset="iso-8859-1" name="Arial"/>
</fonttable>
<page id="1" BoundingBox="0 0 540 719.75" HeaderPosition="36" FooterPosition="36"
 PrintTrimMarks="yes" HeightPages="1" WidthPages="1">
{chr(10).join(blocks)}
</page>
</CDXML>
"""


def write_png(path: Path, mols: list[Chem.Mol], legends: list[str]) -> None:
    n = len(mols)
    pw, ph = 260, 220
    d = rdMolDraw2D.MolDraw2DCairo(pw * n, ph, pw, ph)
    o = d.drawOptions()
    o.fixedBondLength = 38
    o.bondLineWidth = 2
    o.legendFontSize = 18
    o.legendFraction = 0.2
    o.useBWAtomPalette()
    d.DrawMolecules(mols, legends=legends)
    d.FinishDrawing()
    path.write_bytes(d.GetDrawingText())


def build() -> int:
    errors = 0
    for chapter, exercises in CHAPTERS.items():
        out = ROOT / chapter
        out.mkdir(parents=True, exist_ok=True)
        for ex in exercises:
            mols = [mol_from_smiles(it[0]) for it in ex["items"]]
            names = [it[1] or "" for it in ex["items"]]
            stem = out / ex["file"]

            stem.with_suffix(".cdxml").write_text(cdxml_for(ex, mols), encoding="utf-8")

            if len(mols) == 1:
                m = Chem.Mol(mols[0])
                m.SetProp("_Name", names[0] or ex["file"])
                stem.with_suffix(".mol").write_text(Chem.MolToMolBlock(m), encoding="utf-8")
            else:
                w = Chem.SDWriter(str(stem.with_suffix(".sdf")))
                for m, nm in zip(mols, names):
                    m = Chem.Mol(m)
                    m.SetProp("_Name", nm)
                    m.SetProp("Formula", formula(m))
                    w.write(m)
                w.close()

            smi_lines = [f"{Chem.MolToSmiles(Chem.RemoveHs(m))}\t{nm or ex['file']}"
                         for m, nm in zip(mols, names)]
            stem.with_suffix(".smi").write_text("\n".join(smi_lines) + "\n", encoding="utf-8")

            legends = []
            for it, m in zip(ex["items"], mols):
                nm = it[1]
                f = it[3] if len(it) > 3 else formula(m)
                legends.append(f"{nm}  ({pretty(f)})" if nm else pretty(f))
            write_png(stem.with_suffix(".png"), mols, legends)

            # ---- verification: read the .cdxml back and compare formulas
            back = Chem.MolsFromCDXMLFile(str(stem.with_suffix(".cdxml")), sanitize=True, removeHs=False)
            got = sorted(formula(m) for m in back)
            want = sorted(ex["expect"])
            status = "OK " if got == want else "ERR"
            if got != want:
                errors += 1
            print(f"[{status}] {chapter}/{ex['file']}.cdxml  -> {', '.join(got)}")
    return errors


if __name__ == "__main__":
    sys.exit(1 if build() else 0)
