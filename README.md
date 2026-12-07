# Computer-Aided Drawing For Chemical Compounds

**الرسم بمساعدة الحاسوب للمركبات الكيميائية**

Companion repository for the book *Computer-Aided Drawing For Chemical Compounds*, a step-by-step guide to drawing chemical structures with **ChemDraw 18** for first- and second-year university students.

**Authors:** Assist. Prof. Dr. Esraa Jaffar Baker, Assist. Prof. Yasmin Makki Mohialden, Assist. Prof. Dr. Roaa Majid Abdul-Amir – Mustansiriyah University, Baghdad, Iraq.

This repository holds the exercise files of each chapter: the editable ChemDraw documents that students build in the worked examples, guided exercises and practice tasks, so they can check their own work.

## Repository structure

```
Computer-Aided-Drawing-For-Chemical-Compounds/
├── Chapter01_ChemDraw-and-Digital-Chemical-Communication/
├── Chapter02_Getting-Started-with-the-ChemDraw-Interface/
├── Chapter03_Selection-Bond-Atom-and-Text-Tools/
├── tools/
│   ├── build_exercise_files.py   # regenerates and checks all exercise files
│   └── make_step_gifs.py         # makes the step-by-step GIF animations
├── requirements.txt
└── README.md
```

| Chapter | Title | Exercise files |
|---|---|---|
| [1](Chapter01_ChemDraw-and-Digital-Chemical-Communication/) | ChemDraw and Digital Chemical Communication | `Ch01_Isomers`, `Ch01_File`, `Ch01_Menus`, `Ch01_Practice_Propane` |
| [2](Chapter02_Getting-Started-with-the-ChemDraw-Interface/) | Getting Started with the ChemDraw Interface, Documents and Basic Settings | `Ch02_First_Drawing`, `Ch02_Correction`, `Ch02_ACS_Butanol`, `Ch02_A`, `Ch02_B` |
| [3](Chapter03_Selection-Bond-Atom-and-Text-Tools/) | Selection, Bond, Atom, and Text Tools | `Ch03_Selection_Propanol`, `Ch03_Pentane`, `Ch03_Bond_Orders`, `Ch03_Hotkeys`, `Ch03_Ethanol`, `Ch03_Arranged`, `Ch03_Practice` |

Each chapter folder has its own `README.md` that links every file to its section in the book.

## File types

| Extension | What it is |
|---|---|
| `.cdxml` | ChemDraw XML – the **editable master**. Open with ChemDraw 18 (File → Open). |
| `.mol` / `.sdf` | MDL Molfile (one structure) / SD file (several structures) for other chemistry programs |
| `.smi` | SMILES string and compound name |
| `.png` | Picture of the expected result |
| `_steps.gif` | Animated step-by-step drawing of the exercise, shown in each chapter README |

All `.cdxml` files use the **ACS Document 1996** drawing settings taught in Chapter 2 (bond length 14.4 pt, chain angle 120°, line width 0.6 pt, bold width 2 pt, Arial 10 pt labels).

## How students should use the files

1. Follow the steps in the book and save **your own** drawing first.
2. Open the matching `.cdxml` file from this repository.
3. Compare the structure, captions, formula and molecular weight (View → Show Analysis Window).
4. Run Structure → Check Structure on your own file.

## Rebuilding the files (optional)

The files were generated and checked with the Python script in `tools/`:

```bash
pip install -r requirements.txt
python tools/build_exercise_files.py
python tools/make_step_gifs.py
```

The script writes every file again, reads each `.cdxml` back and checks that the molecular formulas match the values in the book.

---

## بالعربية

هذا المستودع مرافق لكتاب **Computer-Aided Drawing For Chemical Compounds**، ويضم ملفات التمارين لكل فصل من فصول الكتاب، مرتبة في مجلد مستقل لكل فصل.

- ملف `.cdxml` هو الملف الأصلي القابل للتعديل، ويُفتح ببرنامج ChemDraw 18 من **File → Open**.
- ملفات `.mol` و`.sdf` و`.smi` لتبادل التراكيب مع البرامج الكيميائية الأخرى.
- ملف `.png` صورة للنتيجة المتوقعة للتمرين.
- ملف `_steps.gif` رسم متحرك يعرض خطوات التمرين خطوة بخطوة، ويظهر داخل ملف README لكل فصل.

**طريقة الاستخدام:** نفّذ التمرين بنفسك حسب خطوات الكتاب واحفظ ملفك أولًا، ثم افتح الملف المقابل من هذا المستودع وقارن الرسم والصيغة الجزيئية والكتلة.

## Authors

- **Assist. Prof. Dr. Esraa Jaffar Baker** – Department of Computer Science, College of Science, Mustansiriyah University, Baghdad, Iraq
- **Assist. Prof. Yasmin Makki Mohialden** – Department of Computer Science, College of Science, Mustansiriyah University, Baghdad, Iraq
- **Assist. Prof. Dr. Roaa Majid Abdul-Amir** – Department of Chemistry, College of Science, Mustansiriyah University, Baghdad, Iraq
