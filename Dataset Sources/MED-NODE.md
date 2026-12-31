### 🩹 MED-NODE

**Study**: Giotis, et al. (2015). MED-NODE: A computer-assisted melanoma diagnosis system using non-dermoscopic images.
Expert systems with applications.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                  |
|-------------------------|----------------------------------------------------------|
| **📛 Title**            | MED-NODE                                                 |
| **🔗 Source**           | https://www.cs.rug.nl/~imaging/databases/melanoma_naevi/ |
| **🩹 Target Organ**     | Skin (Skin)                                              |
| **📅 Last Accessed**    | December 31, 2026                                        |
| **🎯 Supported Tasks**  | 🏷️ Binary Classification (Melanoma)                      |
| **📐 Image Size**       | ❓ Not specified in the source record                    |
| **📁 Data Format**      | JPEG images                                              |
| **👥 Demographics**     | ❓ Not specified in the source record                    |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                    |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 170                                   |
| **🏥 Imaging Modality** | Dermoscopy                            |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Classification Task Details

- **Task Type**: Classification of skin.
- **Number of Classes**: Binary (melanoma vs. nevus)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2015.
- ✅ Carries diagnostic labels for skin classification.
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
@article{giotis2015med,
title={MED-NODE: A computer-assisted melanoma diagnosis system using non-dermoscopic images},
author={Giotis, Ioannis and Molders, Nynke and Land, Sander and Biehl, Michael and Jonkman, Marcel F and Petkov, Nicolai},
journal={Expert systems with applications},
volume={42},
number={19},
pages={6578--6585},
year={2015},
publisher={Elsevier}
}
```

---
