# Chapter 8 – Structure Checking, Chemical Warnings and Quality Control

**الفصل الثامن – فحص التراكيب والتحذيرات الكيميائية وضبط الجودة**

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
| `Ch08_Error_Repair_Start.cdxml` | 8.2 (steps 1–3) | Starting point: propane and a copy whose middle carbon has five bonds | Propane – C3H8 (44.10); Copy with an error – deliberate error (fails Check Structure) | ➕ additional |
| `Ch08_Error_Repair.cdxml` | 8.2 / 8.5 | Worked example: repairing an extra bond | Propane (original) – C3H8 (44.10); Propane (repaired copy) – C3H8 (44.10) | ✅ named in the book |
| `Ch08_Carbonyl_Position_Start.cdxml` | 8.5 | Starting point: a structure captioned propanal with C=O on the wrong carbon | Propanal ? – C3H6O (58.08) | ➕ additional |
| `Ch08_Carbonyl_Position.cdxml` | 8.5 | Worked example: a carbonyl in the wrong place | Before: propanone – C3H6O (58.08); After: propanal – C3H6O (58.08) | ✅ named in the book |
| `Ch08_Charge_Repair_Start.cdxml` | 8.6 | Starting point: a minus sign typed as a caption next to oxygen | Ethanoate ion ? – C2H4O2 (60.05) | ➕ additional |
| `Ch08_Charge_Repair.cdxml` | 8.6 | Worked example: a charge typed as a caption | Before: caption '−' – C2H4O2 (60.05); After: ethanoate ion – C2H3O2- (59.04) | ✅ named in the book |
| `Ch08_Cleanup_Start.cdxml` | 8.6 / 8.8 | Starting point: an untidy ring and an oxygen with three bonds | Untidy cyclohexane – C6H12 (84.16); O with three bonds – deliberate error (fails Check Structure) | ➕ additional |
| `Ch08_Cleanup.cdxml` | 8.6 / 8.8 | Step by step: Clean Up Structure and chemical warnings | Cyclohexane after Clean Up – C6H12 (84.16); Methoxymethane (extra bond removed) – C2H6O (46.07) | ✅ named in the book |

✅ = the file name is given in the book (chapter text or Appendix D). ➕ = extra file added for practice, a starting point (`_Start`) or an answer figure.

### Starting files with deliberate errors

Files ending in `_Start` contain the mistake described in the book. Open one, switch on **View → Show Chemical Warnings**, run **Structure → Check Structure**, repair it and compare your result with the file of the same name without `_Start`.

## Step-by-step animations

Each GIF repeats the steps of the exercise in the book, one click at a time, in a ChemDraw 18-style window: the menus open with the command highlighted, and the active tool is marked on the Main Toolbar (`*_steps.gif`).

### Ch08_Error_Repair_Start – Starting point: propane and a copy whose middle carbon has five bonds (Section 8.2 (steps 1–3))

![Ch08_Error_Repair_Start steps](Ch08_Error_Repair_Start_steps.gif)

### Ch08_Error_Repair – Worked example: repairing an extra bond (Section 8.2 / 8.5)

![Ch08_Error_Repair steps](Ch08_Error_Repair_steps.gif)

### Ch08_Carbonyl_Position_Start – Starting point: a structure captioned propanal with C=O on the wrong carbon (Section 8.5)

![Ch08_Carbonyl_Position_Start steps](Ch08_Carbonyl_Position_Start_steps.gif)

### Ch08_Carbonyl_Position – Worked example: a carbonyl in the wrong place (Section 8.5)

![Ch08_Carbonyl_Position steps](Ch08_Carbonyl_Position_steps.gif)

### Ch08_Charge_Repair_Start – Starting point: a minus sign typed as a caption next to oxygen (Section 8.6)

![Ch08_Charge_Repair_Start steps](Ch08_Charge_Repair_Start_steps.gif)

### Ch08_Charge_Repair – Worked example: a charge typed as a caption (Section 8.6)

![Ch08_Charge_Repair steps](Ch08_Charge_Repair_steps.gif)

### Ch08_Cleanup_Start – Starting point: an untidy ring and an oxygen with three bonds (Section 8.6 / 8.8)

![Ch08_Cleanup_Start steps](Ch08_Cleanup_Start_steps.gif)

### Ch08_Cleanup – Step by step: Clean Up Structure and chemical warnings (Section 8.6 / 8.8)

![Ch08_Cleanup steps](Ch08_Cleanup_steps.gif)

## How to use

1. Do the exercise yourself first, following the steps in the book, and save your own file.
2. Open the matching `.cdxml` file here and compare it with your drawing.
3. Select the structure and choose **View → Show Analysis Window** to compare the formula and molecular weight.
4. Run **Structure → Check Structure** – there should be no warnings (except in `_Start` files).

> طريقة الاستخدام: نفّذ التمرين بنفسك أولًا حسب خطوات الكتاب واحفظ ملفك، ثم افتح ملف `.cdxml` المقابل هنا وقارن رسمك به، وتحقق من الصيغة والكتلة من نافذة Analysis.

---
*Computer-Aided Drawing For Chemical Compounds* – Esraa Jaffar Baker, Yasmin Makki Mohialden and Roaa Majid Abdul-Amir, Mustansiriyah University, Baghdad, Iraq.
