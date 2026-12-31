### 🩻 MedFM 2023

**Study**: Wang, et al. (2023). A Real-World Dataset and Benchmark for Foundation-Model-Based Medical Image
Classification with Few-Shot Learning. Scientific Data.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                        |
|-------------------------|----------------------------------------------------------------|
| **📛 Title**            | MedFM 2023                                                     |
| **🔗 Source**           | https://github.com/wllfore/MedFMC_fewshot_baseline             |
| **🧬 Target Organ**     | Multi-organ                                                    |
| **📅 Last Accessed**    | December 31, 2026                                              |
| **🎯 Supported Tasks**  | 🏷️ Multiclass Classification (Few-shot disease classification) |
| **📐 Image Size**       | Variable (min 567 × 567 to max 2953 × 2965 pixels)             |
| **📁 Data Format**      | ❓ Not specified in the source record                          |
| **👥 Demographics**     | ❓ Not specified in the source record                          |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                          |

| Category                | Details                                                                                           |
|-------------------------|---------------------------------------------------------------------------------------------------|
| **🖼️ Total Images**     | 18,722 images across three tracks (4,848 chest DR, 10,009 colonoscopy histology, 3,865 endoscopy) |
| **🏥 Imaging Modality** | X-ray, histopathology, and endoscopy                                                              |
| **🔐 License**          | ❓ Not specified in the source record                                                             |

#### 🏷️ Classification Task Details

- **Task Type**: Classification of few-shot disease classification.
- **Number of Classes**: Multiclass (disease categories per track)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2023.
- ✅ Carries diagnostic labels for multi-organ classification.
- A NeurIPS 2023 challenge benchmarking foundation models under one-shot and few-shot adaptation on three clinical
  tracks.
- The tracks span chest digital radiography, colonoscopy histology, and endoscopy.
- 🔐 License: Not specified in the source record.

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
@article{wang2023real,
title={A real-world dataset and benchmark for foundation model adaptation in medical image classification},
author={Wang, Dequan and Wang, Xiaosong and Wang, Lilong and Li, Mengzhang and Da, Qian and Liu, Xiaoqiang and Gao, Xiangyu and Shen, Jun and He, Junjun and Shen, Tian and others},
journal={Scientific Data},
volume={10},
number={1},
pages={574},
year={2023},
publisher={Nature Publishing Group UK London}
}
```

---
