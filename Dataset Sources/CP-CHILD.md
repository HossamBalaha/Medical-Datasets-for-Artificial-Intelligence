### 🩺 CP-CHILD

**Study**: Wang, et al. (2020). An improved deep learning approach and its applications on colonic polyp images
detection. BMC Medical Imaging.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                           |
|-------------------------|-----------------------------------------------------------------------------------|
| **📛 Title**            | CP-CHILD                                                                          |
| **🔗 Source**           | https://www.kaggle.com/datasets/mahdieh002/colonoscopy-cp-child?resource=download |
| **🩺 Target Organ**     | Gastrointestinal (Colon)                                                          |
| **📅 Last Accessed**    | December 31, 2026                                                                 |
| **🎯 Supported Tasks**  | 🏷️ Binary Classification                                                          |
| **📐 Image Size**       | 256 × 256 pixels                                                                  |
| **📁 Data Format**      | JPEG images                                                                       |
| **👥 Demographics**     | ❓ Not specified in the source record                                             |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                             |

| Category                | Details                                           |
|-------------------------|---------------------------------------------------|
| **🖼️ Total Images**     | ~9,500 pediatric colonoscopy images (two subsets) |
| **🏥 Imaging Modality** | Endoscopy                                         |
| **🔐 License**          | ❓ Not specified in the source record             |

#### 🏷️ Classification Task Details

- **Task Type**: Classification of colon.
- **Number of Classes**: Binary (polyp vs. non-polyp)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2020.
- ✅ Carries diagnostic labels for colon classification.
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
@article{wang2020improved,
title={An improved deep learning approach and its applications on colonic polyp images detection},
author={Wang, Wei and Tian, Jinge and Zhang, Chengwen and Luo, Yanhong and Wang, Xin and Li, Ji},
journal={BMC Medical Imaging},
volume={20},
pages={1--14},
year={2020},
publisher={Springer}
}
```

---
