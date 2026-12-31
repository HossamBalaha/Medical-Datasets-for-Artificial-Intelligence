### 🫀 Romanian Dense Breast Mammography Collection (RDBMC)

**Study**: Bajcsi, A., et al. (2026). Romanian Dense Breast Mammography Collection (RDBMC). Kaggle (citation to be updated upon journal publication).
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                                |
|-------------------------|----------------------------------------------------------------------------------------|
| **📛 Title**            | Romanian Dense Breast Mammography Collection (RDBMC)                                    |
| **🔗 Source**           | https://www.kaggle.com/datasets/bajcsiadel96/romanian-dense-breast-mammography-collection |
| **🎀 Target Organ**     | Breast                                                                                 |
| **📅 Last Accessed**   | December 18, 2026                                                                       |
| **🎯 Supported Tasks** | 🏷️ Multiclass Classification (Healthy / Benign / Malignant)                               |
| **📐 Image Size**       | Full-resolution DICOM (2D mammography and 3D tomosynthesis reconstructions)             |
| **📁 Data Format**      | DICOM (.dcm) with PNG and NPZ twins for the 2D images, and CSV metadata                  |
| **👥 Demographics**     | ✅ Included (244 patients; age range 29–82 years)                                        |
| **🔄 Train/Test Split** | ❌ Not provided (per-breast structured annotations ship instead)                         |

#### 📊 Dataset Composition

| Category                | Details                                                                  |
|-------------------------|--------------------------------------------------------------------------|
| **🖼️ Total Images**    | 2,235 images from 250 examinations (448 breasts)                          |
| **🏥 Imaging Modality** | Digital Mammography and Digital Breast Tomosynthesis (MLO and CC views)    |
| **📦 Total Size**       | ~51.15 GB (3,239 files)                                                    |
| **🏥 Source**           | Diagnostic mammograms of dense breasts (BI-RADS compositions C and D)     |

#### 🏷️ Classification Task Details

- **Task Type**: Breast-level clinical-status classification in dense tissue
- **Number of Classes**: 3️⃣
    - ✅ **Healthy**: 29.0% of breasts
    - 🟡 **Benign**: 44.4% of breasts
    - 🔴 **Malignant**: 26.6% of breasts
- **Lesion prevalence among abnormal breasts**: Mass (62.6%), calcifications (29.9%), asymmetry (6.2%), architectural distortion (1.2%).

#### 💡 Usage Notes

- ✅ A dense-breast-only collection (BI-RADS categories C and D) — the population with increased breast cancer risk and reduced mammographic visibility that screening models struggle with most.
- ✅ Carries extensive expert-validated clinical metadata: BI-RADS scores, mass shape/margin/localization, calcification type and distribution, biopsy status, histopathological diagnoses, and — for malignant cases — Nottingham grading, hormone receptor status (ER, PR, HER2, E-cadherin, CK15), Ki-67, TILs, and tumor cellularity, plus mammography and ultrasound reports in both Romanian and English.
- ✅ All identifiers are anonymized according to institutional ethics approval; the intent is diagnostic (not a screening population).
- 🔐 License: Attribution 4.0 International (CC BY 4.0).

#### ⚠️ Usage Considerations

| Aspect                     | Recommendation                                                                                                                                                              |
|----------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Dense-Tissue Domain**    | Every image is a dense breast, so models trained here should not be evaluated on fatty breasts without external validation; the dataset targets the hardest visibility regime. |
| **Not for Screening**      | The collection is diagnostic-intent only — not a screening population — so sensitivity/specificity numbers are not screening-epidemiology comparable.                          |
| **Clinical Deployment**    | The publisher states that models trained on this dataset must not be used clinically without expert validation.                                                                |
| **Report Text Columns**    | The mammography and ultrasound reports exist in Romanian and English variants; decide the language and the text-cleaning policy before any multimodal use.                     |

#### 💡 Suggested Preprocessing Pipeline

1. **Load DICOM**: Parse the `img/` tree with a DICOM reader, preserving the tomosynthesis geometry; the `pngs/` folder carries the 2D PNG and NPZ twins.
2. **Align the Metadata**: Join each image to `metadata.csv` through its naming pattern (`{patientID}_{session}_{class}_{side}_{view}_{type}`), keeping the breast-level labels.
3. **Split by Patient**: Split at the patient level (244 patients), never at the image level, so no breast of a test patient leaks into training.
4. **Augment with Care**: Use flips and contrast jitter; avoid rotations that would break the MLO/CC anatomical correspondence.

#### 📚 Citation

The publisher states the citation will be updated upon journal publication and that BibTeX will be provided when a DOI is assigned; until then, cite the dataset as: Romanian Dense Breast Mammography Collection (RDBMC), 2026, distributed on Kaggle at the source link above.

---
