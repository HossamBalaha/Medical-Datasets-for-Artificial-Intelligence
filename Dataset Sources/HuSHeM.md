### 🧫 HuSHeM

**Study**: Shaker, et al. (2017). A dictionary learning approach for human sperm heads classification. Computers in
biology and medicine.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                         |
|-------------------------|-------------------------------------------------|
| **📛 Title**            | HuSHeM                                          |
| **🔗 Source**           | https://data.mendeley.com/datasets/tt3yj2pf38/3 |
| **🧫 Target Organ**     | Cells                                           |
| **📅 Last Accessed**    | December 31, 2026                               |
| **🎯 Supported Tasks**  | 🏷️ Multiclass Classification (Sperm morphology) |
| **📐 Image Size**       | ❓ Not specified in the source record           |
| **📁 Data Format**      | BMP images (.bmp)                               |
| **👥 Demographics**     | ❓ Not specified in the source record           |
| **🔄 Train/Test Split** | ❓ Not specified in the source record           |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 216                                   |
| **🏥 Imaging Modality** | Microscopy                            |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Classification Task Details

- **Task Type**: Classification of sperm morphology.
- **Number of Classes**: Multiclass (4 sperm-head classes)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2017.
- ✅ Carries diagnostic labels for cells classification.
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
@article{shaker2017dictionary,
title={A dictionary learning approach for human sperm heads classification},
author={Shaker, Fariba and Monadjemi, S Amirhassan and Alirezaie, Javad and Naghsh-Nilchi, Ahmad Reza},
journal={Computers in biology and medicine},
volume={91},
pages={181--190},
year={2017},
publisher={Elsevier}
}
```

---
