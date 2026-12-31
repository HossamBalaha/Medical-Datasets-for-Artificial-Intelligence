### 👁️ Retinal Image Quality Assessment Dataset

**Study**: Sevik, et al. (2014). Identification of Suitable Fundus Images for Automated Diabetic Retinopathy Screening.
arXiv.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                       |
|-------------------------|-------------------------------------------------------------------------------|
| **📛 Title**            | Retinal Image Quality Assessment Dataset                                      |
| **🔗 Source**           | https://academictorrents.com/details/99811ba62918f8e73791d21be29dcc372d660305 |
| **👁️ Target Organ**     | Eye (Retinal)                                                                 |
| **📅 Last Accessed**    | December 31, 2026                                                             |
| **🎯 Supported Tasks**  | 🏷️ Multiclass Classification (Image quality)                                  |
| **📐 Image Size**       | ❓ Not specified in the source record                                         |
| **📁 Data Format**      | JPEG images                                                                   |
| **👥 Demographics**     | ❓ Not specified in the source record                                         |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                         |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 216                                   |
| **🏥 Imaging Modality** | Fundus photography                    |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Classification Task Details

- **Task Type**: Classification of retinal.
- **Number of Classes**: Multiclass (3 quality grades)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2014.
- ✅ Carries diagnostic labels for retinal classification.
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
@article{2014Identification,
title={Identification of suitable fundus images using automated quality assessment methods},
author={ Sevik, Ugur  and  K?Se, Cemal  and  Berber, Tolga  and  Erd?L, Hidayet },
journal={Journal of Biomedical Optics},
volume={19},
number={4},
pages={46006},
year={2014},
}
```

---
