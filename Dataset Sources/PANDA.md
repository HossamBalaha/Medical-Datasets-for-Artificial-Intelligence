### 🩺 PANDA

**Study**: Bulten, et al. (2022). Artificial Intelligence for Diagnosis and Gleason Grading of Prostate Cancer: The
PANDA Challenge. Nature Medicine.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                              |
|-------------------------|------------------------------------------------------|
| **📛 Title**            | PANDA                                                |
| **🔗 Source**           | https://gleason2019.grand-challenge.org/Home/        |
| **🩺 Target Organ**     | Pelvis (Prostate)                                    |
| **📅 Last Accessed**    | December 31, 2026                                    |
| **🎯 Supported Tasks**  | 🏷️ Ordinal Classification (Gleason grading)          |
| **📐 Image Size**       | Variable (min 4608 × 4608 to max 5632 × 5632 pixels) |
| **📁 Data Format**      | JPEG images                                          |
| **👥 Demographics**     | ❓ Not specified in the source record                |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                |

| Category                | Details                                                                                                                                              |
|-------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------|
| **🖼️ Total Images**     | ~11,000 digitized prostate biopsies from ~1,000 patients (the challenge record distributes 331 annotated slides for training and 66 for development) |
| **🏥 Imaging Modality** | Histopathology                                                                                                                                       |
| **🔐 License**          | ❓ Not specified in the source record                                                                                                                |

#### 🏷️ Classification Task Details

- **Task Type**: Classification of prostate.
- **Number of Classes**: Ordinal (5 Gleason grade groups)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2019.
- ✅ Carries diagnostic labels for prostate classification.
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
@article{bulten2022panda,
title={Artificial intelligence for diagnosis and Gleason grading of prostate cancer: the {PANDA} challenge},
author={Bulten, Wouter and Kartasalo, Kimmo and Chen, Po-Hsuan Caleb and Egevad, Lars and Delahunt, Brett and Deng, FM and others},
journal={Nature Medicine},
volume={28},
number={1},
pages={154--163},
year={2022}
}
```

---
