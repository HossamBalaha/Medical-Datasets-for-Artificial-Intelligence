### 🫁 BRAX

**Study**: Reis, et al. (2022). BRAX, Brazilian labeled chest x-ray dataset. Scientific Data.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                   |
|-------------------------|-------------------------------------------|
| **📛 Title**            | BRAX                                      |
| **🔗 Source**           | https://physionet.org/content/brax/1.1.0/ |
| **🫁 Target Organ**     | Lungs (Heart, chest and lungs)            |
| **📅 Last Accessed**    | December 31, 2026                         |
| **🎯 Supported Tasks**  | 🏷️ Multi-label Classification             |
| **📐 Image Size**       | ❓ Not specified in the source record     |
| **📁 Data Format**      | DICOM (.dcm)                              |
| **👥 Demographics**     | ❓ Not specified in the source record     |
| **🔄 Train/Test Split** | ❓ Not specified in the source record     |

| Category                | Details                                       |
|-------------------------|-----------------------------------------------|
| **🖼️ Total Images**     | 24,959 chest radiographs from 19,351 patients |
| **🏥 Imaging Modality** | X-ray                                         |
| **🔐 License**          | ❓ Not specified in the source record         |

#### 🏷️ Classification Task Details

- **Task Type**: Classification of heart, chest and lungs.
- **Number of Classes**: Multi-label (14 radiological findings)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2022.
- ✅ Carries diagnostic labels for heart, chest and lungs classification.
- 🔐 License: ❓ Not specified in the source record.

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
@article{reis2022brax,
title={BRAX, Brazilian labeled chest x-ray dataset},
author={Reis, Eduardo P and De Paiva, Joselisa PQ and Da Silva, Maria CB and Ribeiro, Guilherme AS and Paiva, Victor F and Bulgarelli, Lucas and Lee, Henrique MH and Santos, Paulo V and Brito, Vanessa M and Amaral, Lucas TW and others},
journal={Scientific Data},
volume={9},
number={1},
pages={487},
year={2022},
publisher={Nature Publishing Group UK London}
}
```

---
