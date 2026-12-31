### 🎀 CMMD

**Study**: Cui, et al. (2021). The Chinese Mammography Database (CMMD): An online mammography database with biopsy
confirmed types for machine diagnosis of breast. The Cancer Imaging Archive.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                |
|-------------------------|--------------------------------------------------------|
| **📛 Title**            | CMMD                                                   |
| **🔗 Source**           | https://www.cancerimagingarchive.net/collection/cmmd/  |
| **🎀 Target Organ**     | Breast (Breast)                                        |
| **📅 Last Accessed**    | December 31, 2026                                      |
| **🎯 Supported Tasks**  | 🏷️ Binary Classification, 🏷️ Multiclass Classification |
| **📐 Image Size**       | 2294 × 1914 pixels                                     |
| **📁 Data Format**      | ❓ Not specified in the source record                  |
| **👥 Demographics**     | ❓ Not specified in the source record                  |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                  |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 5,334 mammograms from 1,775 patients  |
| **🏥 Imaging Modality** | X-ray                                 |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Classification Task Details

- **Task Type**: Classification of breast.
- **Number of Classes**: Binary (benign vs. malignant) and multiclass (4 pathology-confirmed types)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2021.
- ✅ Carries diagnostic labels for breast classification.
- Carries biopsy-confirmed pathology labels (benign and malignant subtypes) — a rare ground truth for mammography
  collections.
- 🔐 License: TCIA data usage policy (attribution required).

#### ⚠️ Usage Considerations

| Aspect                  | Recommendation                                                                                                                                                                      |
|-------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Class Balance**       | The class frequencies are uneven; report per-class precision, recall, and F1 alongside the overall accuracy, and consider class weighting or resampling.                            |
| **External Validation** | A single-center or single-scanner collection transfers poorly; validate any trained model on an external cohort before drawing clinical conclusions.                                |
| **Split Discipline**    | Follow the publisher's official train/validation/test split when one ships with the data; for challenge collections, keep the held-out set untouched for leaderboard comparability. |

#### 💡 Suggested Preprocessing Pipeline

1. **Preserve the Metadata**: Load the images with the publisher's reference reader and keep the original acquisition
   parameters and label definitions.
2. **Normalize per Modality**: Apply the modality's standard intensity scheme (windowing for CT, per-volume z-scoring
   for MRI, stain normalization for histology).
3. **Standardize the Inputs**: Resize to the model's working resolution while preserving aspect ratio, and keep the
   originals for final metric computation.
4. **Validate the Splits**: Check the class distribution inside every split before training; unexpected skew usually
   indicates a shuffled or corrupted partition.

#### 📚 Citation

```bibtex
@misc{cui2021cmmd,
title={The Chinese Mammography Database (CMMD): An online mammography database with biopsy confirmed types for machine diagnosis of breast},
author={Cui, Chunyan and Li, Li and Cai, Hongmin and Fan, Zhihao and Zhang, Ling and Dan, Tingting and Li, Jiao and Wang, Jinghua},
year={2021},
publisher={The Cancer Imaging Archive},
doi={10.7937/tcia.eqde-4b16}
}
```

---
