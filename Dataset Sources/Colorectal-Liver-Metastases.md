### 🫀 Colorectal Liver Metastases (CRLM)

**Study**: Simpson, et al. (2024). Preoperative CT and survival data for patients undergoing resection of colorectal
liver metastases. Scientific Data.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                      |
|-------------------------|------------------------------------------------------------------------------|
| **📛 Title**            | Colorectal Liver Metastases (CRLM)                                           |
| **🔗 Source**           | https://www.cancerimagingarchive.net/collection/colorectal-liver-metastases/ |
| **🩺 Target Organ**     | Digestive System (Liver)                                                     |
| **📅 Last Accessed**    | December 18, 2026                                                            |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Liver / Colorectal Liver Metastases)                        |
| **📐 Image Size**       | ❓ Not specified in the source record                                        |
| **📁 Data Format**      | ❓ Not specified in the source record                                        |
| **👥 Demographics**     | ❓ Not specified in the source record                                        |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                        |

#### 📊 Dataset Composition

| Category                | Details                  |
|-------------------------|--------------------------|
| **🖼️ Total Images**     | 197                      |
| **🏥 Imaging Modality** | Computed Tomography (CT) |
| **🔐 License**          | CC BY 4.0                |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of liver, colorectal liver metastases.
- **Target Structures**: 3 label(s) in the source record (Liver, Colorectal Liver Metastases).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for liver, colorectal liver metastases, built for segmentation research.
- 📅 The source record dates the collection to 2023.
- 🔐 License: CC BY 4.0.

#### ⚠️ Usage Considerations

| Aspect                | Recommendation                                                                                                                                                                      |
|-----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Structure Balance** | The target structures differ in size and prevalence; report per-structure Dice and surface distances, not only the case-level mean.                                                 |
| **Split Discipline**  | Follow the publisher's official train/validation/test split when one ships with the data; for challenge collections, keep the held-out set untouched for leaderboard comparability. |

#### 💡 Suggested Preprocessing Pipeline

1. **Preserve the Metadata**: Load the images with the publisher's reference reader and keep the original spacing,
   orientation, and label definitions.
2. **Normalize per Modality**: Apply the modality's standard intensity scheme (windowing for CT, per-volume z-scoring
   for MRI, stain normalization for histology).
3. **Resample and Patch**: Resample to the model's working resolution, pad or crop to a coherent patch grid, and keep
   the original resolution for final metric computation.
4. **Validate the Labels**: Reconcile the label set against the source record before training; unexpected label values
   usually indicate a silent reader or encoding mismatch.

#### 📚 Citation

```bibtex
@article{simpson2024preoperative,
title={Preoperative CT and survival data for patients undergoing resection of colorectal liver metastases},
author={Simpson, Amber L and Peoples, Jacob and Creasy, John M and Fichtinger, Gabor and Gangai, Natalie and Keshavamurthy, Krishna N and Lasso, Andras and Shia, Jinru and D’Angelica, Michael I and Do, Richard KG},
journal={Scientific Data},
volume={11},
number={1},
pages={172},
year={2024}
}
```

---
