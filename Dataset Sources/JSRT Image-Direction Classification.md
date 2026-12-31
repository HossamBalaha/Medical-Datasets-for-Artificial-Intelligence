### 🫁 JSRT Image-Direction Classification

**Study**: Shiraishi, et al. (2000). Development of a Digital Image Database for Chest Radiographs with and without a
Lung Nodule. American Journal of Roentgenology.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                               |
|-------------------------|-------------------------------------------------------|
| **📛 Title**            | JSRT Image-Direction Classification                   |
| **🔗 Source**           | https://imgcom.jsrt.or.jp/minijsrtdb/                 |
| **🫁 Target Organ**     | Lungs (Lung)                                          |
| **📅 Last Accessed**    | December 31, 2026                                     |
| **🎯 Supported Tasks**  | 🏷️ Multiclass Classification (Radiograph orientation) |
| **📐 Image Size**       | 128 × 128 pixels                                      |
| **📁 Data Format**      | ❓ Not specified in the source record                 |
| **👥 Demographics**     | ❓ Not specified in the source record                 |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                 |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 988                                   |
| **🏥 Imaging Modality** | X-ray                                 |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Classification Task Details

- **Task Type**: Classification of lung.
- **Number of Classes**: Multiclass (4 direction classes)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2000.
- ✅ Carries diagnostic labels for lung classification.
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
@article{shiraishi2000development,
title={Development of a digital image database for chest radiographs with and without a lung nodule: receiver operating characteristic analysis of radiologists' detection of pulmonary nodules},
author={Shiraishi, Junji and Katsuragawa, Shigehiko and Ikezoe, Junpei and Matsumoto, Tsuneo and Kobayashi, Takeshi and Komatsu, Ken-ichi and Matsui, Mitate and Fujita, Hiroshi and Kodera, Yoshie and Doi, Kunio},
journal={American journal of roentgenology},
volume={174},
number={1},
pages={71--74},
year={2000},
publisher={Am Roentgen Ray Soc}
}
```

---
