# Chapter 13 – Structure Searching, Query Structures and Chemical Databases

**الفصل الثالث عشر – البحث عن التراكيب وتراكيب الاستعلام وقواعد البيانات الكيميائية**

Exercise files for this part of *Computer-Aided Drawing For Chemical Compounds* (ChemDraw 18).
Each exercise comes in several files with the same name:

| Extension | Use |
|---|---|
| `.cdxml` | Editable ChemDraw master – open it with **File → Open** in ChemDraw 18 |
| `.mol` / `.sdf` | MDL exchange file (one structure / several structures) |
| `.smi` | SMILES text with the compound name |
| `.png` | Picture of the expected result (not editable as chemistry) |
| `_steps.gif` | Animated step-by-step drawing of the exercise |

## Exercises

| File | Section | Exercise | Compounds – formula (MW, g/mol) | Status |
|---|---|---|---|---|
| `Ch13_Benzene_Query.cdxml` | 13.2 | Worked example: preparing a benzene substructure query | Benzene ring query – C6H6 (78.11) | ✅ named in the book |
| `Ch13_Carbonyl_Query.cdxml` | 13.5 | Worked example: a carbonyl substructure query | Carbonyl query (C=O) – CH2O (30.03) | ✅ named in the book |
| `Ch13_Phenol_Query.cdxml` | 13.6 | Worked example: a query that is too narrow | Phenol query – C6H6O (94.11); Benzene ring query – C6H6 (78.11) | ✅ named in the book |
| `Ch13_Classification.cdxml` | 13.6 / 13.8 | Step by step: an offline substructure classification | Toluene – C7H8 (92.14); Phenol – C6H6O (94.11); Aniline – C6H7N (93.13); Cyclohexane – C6H12 (84.16) | ✅ named in the book |

✅ = the file name is given in the book (chapter text or Appendix D). ➕ = extra file added for practice, a starting point (`_Start`) or an answer figure.

### Other files

- `Ch13_Search_Record.txt` – used in `Ch13_Classification` (13.6 / 13.8)

## Step-by-step animations

Each GIF repeats the steps of the exercise in the book, one click at a time, in a ChemDraw 18-style window: the menus open with the command highlighted, and the active tool is marked on the Main Toolbar (`*_steps.gif`).

### Ch13_Benzene_Query – Worked example: preparing a benzene substructure query (Section 13.2)

![Ch13_Benzene_Query steps](Ch13_Benzene_Query_steps.gif)

### Ch13_Carbonyl_Query – Worked example: a carbonyl substructure query (Section 13.5)

![Ch13_Carbonyl_Query steps](Ch13_Carbonyl_Query_steps.gif)

### Ch13_Phenol_Query – Worked example: a query that is too narrow (Section 13.6)

![Ch13_Phenol_Query steps](Ch13_Phenol_Query_steps.gif)

### Ch13_Classification – Step by step: an offline substructure classification (Section 13.6 / 13.8)

![Ch13_Classification steps](Ch13_Classification_steps.gif)

## How to use

1. Do the exercise yourself first, following the steps in the book, and save your own file.
2. Open the matching `.cdxml` file here and compare it with your drawing.
3. Select the structure and choose **View → Show Analysis Window** to compare the formula and molecular weight.
4. Run **Structure → Check Structure** – there should be no warnings (except in `_Start` files).

> طريقة الاستخدام: نفّذ التمرين بنفسك أولًا حسب خطوات الكتاب واحفظ ملفك، ثم افتح ملف `.cdxml` المقابل هنا وقارن رسمك به، وتحقق من الصيغة والكتلة من نافذة Analysis.

---
*Computer-Aided Drawing For Chemical Compounds* – Esraa Jaffar Baker, Yasmin Makki Mohialden and Roaa Majid Abdul-Amir, Mustansiriyah University, Baghdad, Iraq.
