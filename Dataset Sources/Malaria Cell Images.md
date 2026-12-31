### 🧫 Malaria Cell Images

**Study**: Jaeger, et al. (2021). Malaria Screener. National Library of Medicine distribution record.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                                     |
|-------------------------|---------------------------------------------------------------------------------------------|
| **📛 Title**            | Malaria Cell Images                                                                         |
| **🔗 Source**           | https://lhncbc.nlm.nih.gov/LHC-research/LHC-projects/image-processing/malaria-screener.html |
| **🧫 Target Organ**     | Cells (Cell)                                                                                |
| **📅 Last Accessed**    | December 31, 2026                                                                           |
| **🎯 Supported Tasks**  | 🏷️ Binary Classification (Malaria infection)                                                |
| **📐 Image Size**       | ❓ Not specified in the source record                                                       |
| **📁 Data Format**      | ❓ Not specified in the source record                                                       |
| **👥 Demographics**     | ❓ Not specified in the source record                                                       |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                                       |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 27,558                                |
| **🏥 Imaging Modality** | Histopathology                        |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Classification Task Details

- **Task Type**: Classification of cell.
- **Number of Classes**: Binary (parasitized vs. uninfected)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2021.
- ✅ Carries diagnostic labels for cell classification.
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
@article{NIH2021,
title={ Malaria Screener },
author={ Stefan Jaeger, Hang Yu, Sameer Antani, Sivaramakrishnan Rajaraman, Feng Yang },
howpublished = { \url{https://lhncbc.nlm.nih.gov/LHC-research/LHC-projects/image-processing/malaria-screener.html} },
year={2021},
}
@misc{cell8160,
title = { 疟疾细胞图像数据集 },
author = { Vivian },
howpublished = { \url{https://www.heywhale.com/mw/dataset/5d007c76e727f8002c43d2bd} },
year = { 2019 },
}
```

---
