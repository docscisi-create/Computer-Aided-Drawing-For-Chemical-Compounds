# Computer-Aided Drawing For Chemical Compounds

**الرسم بمساعدة الحاسوب للمركبات الكيميائية**

Companion repository for the book *Computer-Aided Drawing For Chemical Compounds*, a step-by-step guide to drawing chemical structures with **ChemDraw 18** for first- and second-year university students.

**Authors:** Assist. Prof. Dr. Esraa Jaffar Baker, Assist. Prof. Yasmin Makki Mohialden, Assist. Prof. Dr. Roaa Majid Abdul-Amir – Mustansiriyah University, Baghdad, Iraq.

This repository holds the exercise files of all sixteen chapters and of the answer figures in Appendix A (102 exercises): the editable ChemDraw documents that students build in the worked examples, guided exercises and practice tasks, so they can check their own work.

## Repository structure

```
Computer-Aided-Drawing-For-Chemical-Compounds/
├── Chapter01_ChemDraw-and-Digital-Chemical-Communication/
├── Chapter02_Getting-Started-with-the-ChemDraw-Interface/
├── Chapter03_Selection-Bond-Atom-and-Text-Tools/
├── Chapter04_Ring-Tools/
├── Chapter05_Stereochemistry-and-Three-Dimensional-Representation/
├── Chapter06_Chemical-Reactions-Arrows-Reagents-and-Multi-Step-Schemes/
├── Chapter07_Templates-Nicknames-Hotkeys-and-Efficient-Drawing-Workflows/
├── Chapter08_Structure-Checking-Chemical-Warnings-and-Quality-Control/
├── Chapter09_Name-Structure-Conversion-and-Structure-Analysis/
├── Chapter10_Chemical-Properties-Annotations-3D-Visualization-TLC-and-NMR-Tools/
├── Chapter11_Biochemical-and-Polymer-Drawing-Sequences-Monomers-and-HELM/
├── Chapter12_Importing-Exporting-Sharing-and-Integration-with-Office-Applications/
├── Chapter13_Structure-Searching-Query-Structures-and-Chemical-Databases/
├── Chapter14_Applications-in-Organic-Inorganic-Analytical-and-Biochemical-Chemistry/
├── Chapter15_Introduction-to-Cheminformatics-and-Digital-Molecular-Representations/
├── Chapter16_Academic-Drawing-Standards-Troubleshooting-and-Mini-Projects/
├── Appendix-A_Answers-to-Practice-Questions/
├── tools/
│   ├── cdlib.py                  # drawing engine: layout, CDXML writer, PNG renderer
│   ├── catalogue.py              # every exercise of the book, with the formulas to check
│   ├── build_exercise_files.py   # writes and checks all files and READMEs
│   └── make_step_gifs.py         # makes the step-by-step GIF animations
├── requirements.txt
└── README.md
```

| Chapter | Title | Exercise files |
|---|---|---|
| [1](Chapter01_ChemDraw-and-Digital-Chemical-Communication/) | ChemDraw and Digital Chemical Communication | `Ch01_Isomers`, `Ch01_C3H8O`, `Ch01_C4H10`, `Ch01_File`, `Ch01_Menus`, `Ch01_Practice_Propane` |
| [2](Chapter02_Getting-Started-with-the-ChemDraw-Interface/) | Getting Started with the ChemDraw Interface, Documents and Basic Settings | `Ch02_First_Drawing`, `Ch02_Report`, `Ch02_Correction`, `Ch02_Row`, `Ch02_ACS_Butanol`, `Ch02_A`, `Ch02_B` |
| [3](Chapter03_Selection-Bond-Atom-and-Text-Tools/) | Selection, Bond, Atom, and Text Tools | `Ch03_Selection_Propanol`, `Ch03_Pentane`, `Ch03_Bond_Orders`, `Ch03_Hotkeys`, `Ch03_Ethanol`, `Ch03_Groups`, `Ch03_Label_or_Caption`, `Ch03_Arranged`, `Ch03_Practice` |
| [4](Chapter04_Ring-Tools/) | Ring Tools | `Ch04_Rings`, `Ch04_Positions`, `Ch04_Heterocycles`, `Ch04_Fused`, `Ch04_Practice`, `Ch04_Templates` |
| [5](Chapter05_Stereochemistry-and-Three-Dimensional-Representation/) | Stereochemistry and Three Dimensional Representation | `Ch05_Lactic_Acid`, `Ch05_Wedges`, `Ch05_EZ`, `Ch05_Centres`, `Ch05_RS`, `Ch05_CisTrans`, `Ch05_Practice`, `Ch05_Program_Check` |
| [6](Chapter06_Chemical-Reactions-Arrows-Reagents-and-Multi-Step-Schemes/) | Chemical Reactions, Arrows, Reagents and Multi-Step Schemes | `Ch06_Esterification`, `Ch06_Oxidation`, `Ch06_Resonance`, `Ch06_Balanced`, `Ch06_AcidBase`, `Ch06_Addition`, `Ch06_Combustion_Practice` |
| [7](Chapter07_Templates-Nicknames-Hotkeys-and-Efficient-Drawing-Workflows/) | Templates, Nicknames, Hotkeys and Efficient Drawing Workflows | `Ch07_Benzene_Family`, `Ch07_Nicknames`, `Ch07_Series`, `Ch07_Templates`, `Ch07_Nicknames_Expand` |
| [8](Chapter08_Structure-Checking-Chemical-Warnings-and-Quality-Control/) | Structure Checking, Chemical Warnings and Quality Control | `Ch08_Error_Repair_Start`, `Ch08_Error_Repair`, `Ch08_Carbonyl_Position_Start`, `Ch08_Carbonyl_Position`, `Ch08_Charge_Repair_Start`, `Ch08_Charge_Repair`, `Ch08_Cleanup_Start`, `Ch08_Cleanup` |
| [9](Chapter09_Name-Structure-Conversion-and-Structure-Analysis/) | Name–Structure Conversion and Structure Analysis | `Ch09_Name_Conversion`, `Ch09_C4H10O`, `Ch09_Molar_Mass`, `Ch09_Naming`, `Ch09_Practice` |
| [10](Chapter10_Chemical-Properties-Annotations-3D-Visualization-TLC-and-NMR-Tools/) | Chemical Properties, Annotations, 3D Visualization, TLC and NMR Tools | `Ch10_Annotations`, `Ch10_TLC_Two_Spots`, `Ch10_Environments`, `Ch10_Properties`, `Ch10_TLC`, `Ch10_NMR` |
| [11](Chapter11_Biochemical-and-Polymer-Drawing-Sequences-Monomers-and-HELM/) | Biochemical and Polymer Drawing: Sequences, Monomers and HELM | `Ch11_Glycine`, `Ch11_Alanine`, `Ch11_PVC`, `Ch11_Polymers` |
| [12](Chapter12_Importing-Exporting-Sharing-and-Integration-with-Office-Applications/) | Importing, Exporting, Sharing and Integration with Office Applications | `Ch12_Phenol`, `Ch12_Phenol_Slide`, `Ch12_Ethanol`, `Ch12_Ethanoic_Acid`, `Ch12_Imported` |
| [13](Chapter13_Structure-Searching-Query-Structures-and-Chemical-Databases/) | Structure Searching, Query Structures and Chemical Databases | `Ch13_Benzene_Query`, `Ch13_Carbonyl_Query`, `Ch13_Phenol_Query`, `Ch13_Classification` |
| [14](Chapter14_Applications-in-Organic-Inorganic-Analytical-and-Biochemical-Chemistry/) | Applications in Organic, Inorganic, Analytical and Biochemical Chemistry | `Ch14_Pt_Isomers`, `Ch14_Aspirin`, `Ch14_Applications`, `Ch14_Isomers`, `Ch14_Amino_Acids` |
| [15](Chapter15_Introduction-to-Cheminformatics-and-Digital-Molecular-Representations/) | Introduction to Cheminformatics and Digital Molecular Representations | `Ch15_Round_Trip`, `Ch15_Reading`, `Ch15_Strings`, `Ch15_Records`, `Ch15_Practice` |
| [16](Chapter16_Academic-Drawing-Standards-Troubleshooting-and-Mini-Projects/) | Academic Drawing Standards, Troubleshooting and Mini Projects | `Ch16_Portfolio`, `Ch16_Reaction_Explained` |
| [A](Appendix-A_Answers-to-Practice-Questions/) | Answers to Practice Questions (figures of Appendix A) | `FigA01_Dichloroethanes`, `FigA02_Chapter3_Answers`, `FigA03_Ring_Answers`, `FigA04_Bromoalkanes`, `FigA05_Toluene_Derivatives`, `FigA06_Butene_Fix`, `FigA07_Butanone_Environments`, `FigA08_Alanylglycine`, `FigA09_Serine`, `FigA10_CCO_COC` |

Each folder has its own `README.md` that links every file to its section in the book and shows its step-by-step animation.

## File types

| Extension | What it is |
|---|---|
| `.cdxml` | ChemDraw XML – the **editable master**. Open with ChemDraw 18 (File → Open). |
| `.mol` / `.sdf` | MDL Molfile (one structure) / SD file (several structures) for other chemistry programs |
| `.smi` | SMILES string and compound name |
| `.png` | Picture of the expected result |
| `_steps.gif` | Animated step-by-step drawing of the exercise, shown in each chapter README |
| `.txt` / `.csv` | Plain-text records (Chapters 12, 13 and 15) |

All `.cdxml` files use the **ACS Document 1996** drawing settings taught in Chapter 2 (bond length 14.4 pt, chain angle 120°, line width 0.6 pt, bold width 2 pt, Arial 10 pt labels). The only exception is `Ch12_Phenol_Slide`, which is deliberately drawn larger for a slide (bond 28.8 pt, labels 20 pt).

Files ending in `_Start` (Chapter 8) contain a deliberate drawing error for students to find and repair.

## How students should use the files

1. Follow the steps in the book and save **your own** drawing first.
2. Open the matching `.cdxml` file from this repository.
3. Compare the structure, captions, formula and molecular weight (View → Show Analysis Window).
4. Run Structure → Check Structure on your own file.

Predicted values (Chemical Properties window, NMR spectra) are not invented here: `Ch10_Properties` leaves blanks for the values from your own ChemDraw, and the spectrum in `Ch10_NMR` is marked as approximate teaching values. TLC plates are labelled *Illustrative TLC data*.

## Rebuilding the files (optional)

The files were generated and checked with the Python scripts in `tools/`:

```bash
pip install -r requirements.txt
python tools/build_exercise_files.py
python tools/make_step_gifs.py
```

The build script writes every file again, reads each `.cdxml` back with RDKit and checks that the structures (including wedges and E/Z double bonds) and the molecular formulas match the values in the book. Last run: 102 of 102 exercises passed.

---

## بالعربية

هذا المستودع مرافق لكتاب **Computer-Aided Drawing For Chemical Compounds**، ويضم ملفات التمارين لفصول الكتاب الستة عشر ولأشكال إجابات الملحق (أ)، مرتبة في مجلد مستقل لكل فصل.

- ملف `.cdxml` هو الملف الأصلي القابل للتعديل، ويُفتح ببرنامج ChemDraw 18 من **File → Open**.
- ملفات `.mol` و`.sdf` و`.smi` لتبادل التراكيب مع البرامج الكيميائية الأخرى.
- ملف `.png` صورة للنتيجة المتوقعة للتمرين.
- ملف `_steps.gif` رسم متحرك يعرض خطوات التمرين خطوة بخطوة، ويظهر داخل ملف README لكل فصل.
- الملفات التي ينتهي اسمها بـ `_Start` (الفصل الثامن) فيها خطأ مقصود ليكتشفه الطالب ويصلحه.

**طريقة الاستخدام:** نفّذ التمرين بنفسك حسب خطوات الكتاب واحفظ ملفك أولًا، ثم افتح الملف المقابل من هذا المستودع وقارن الرسم والصيغة الجزيئية والكتلة.

## Authors

- **Assist. Prof. Dr. Esraa Jaffar Baker** – Department of Computer Science, College of Science, Mustansiriyah University, Baghdad, Iraq
- **Assist. Prof. Yasmin Makki Mohialden** – Department of Computer Science, College of Science, Mustansiriyah University, Baghdad, Iraq
- **Assist. Prof. Dr. Roaa Majid Abdul-Amir** – Department of Chemistry, College of Science, Mustansiriyah University, Baghdad, Iraq
