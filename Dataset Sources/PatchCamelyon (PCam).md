### 🔬 PatchCamelyon (PCam)

**Study**: Veeling, et al. (2018). Rotation Equivariant CNNs for Digital Pathology. Medical Image Computing and
Computer-Assisted Intervention (MICCAI).
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                      |
|-------------------------|----------------------------------------------|
| **📛 Title**            | PatchCamelyon (PCam)                         |
| **🔗 Source**           | https://patchcamelyon.grand-challenge.org/   |
| **🧫 Target Organ**     | Cells (Lymph Nodes)                          |
| **📅 Last Accessed**    | December 31, 2026                            |
| **🎯 Supported Tasks**  | 🏷️ Binary Classification (Breast metastasis) |
| **📐 Image Size**       | ❓ Not specified in the source record        |
| **📁 Data Format**      | JPEG images                                  |
| **👥 Demographics**     | ❓ Not specified in the source record        |
| **🔄 Train/Test Split** | ❓ Not specified in the source record        |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 327,680                               |
| **🏥 Imaging Modality** | Histopathology                        |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Classification Task Details

- **Task Type**: Classification of lymph nodes.
- **Number of Classes**: Binary (metastasis vs. normal)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2018.
- ✅ Carries diagnostic labels for lymph nodes classification.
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
@inproceedings{veeling2018rotation,
title={Rotation equivariant CNNs for digital pathology},
author={Veeling, Bastiaan S and Linmans, Jasper and Winkens, Jim and Cohen, Taco and Welling, Max},
booktitle={Medical Image Computing and Computer Assisted Intervention--MICCAI 2018: 21st International Conference, Granada, Spain, September 16-20, 2018, Proceedings, Part II 11},
pages={210--218},
year={2018},
organization={Springer}
}
```

---
