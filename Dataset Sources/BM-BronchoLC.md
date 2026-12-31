### 🫁 BM-BronchoLC

**Study**: Vu, et al. (2024). BM-BronchoLC-A rich bronchoscopy dataset for anatomical landmarks and lung cancer lesion
recognition. Scientific Data.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                            |
|-------------------------|--------------------------------------------------------------------|
| **📛 Title**            | BM-BronchoLC                                                       |
| **🔗 Source**           | https://figshare.com/articles/dataset/BM-BronchoLC/24243670        |
| **🫁 Target Organ**     | Lungs (Bronchial tube)                                             |
| **📅 Last Accessed**    | December 31, 2026                                                  |
| **🎯 Supported Tasks**  | 🏷️ Multiclass Classification, 📍 Detection (Bronchoscopic lesions) |
| **📐 Image Size**       | 480 × 480 pixels                                                   |
| **📁 Data Format**      | ❓ Not specified in the source record                              |
| **👥 Demographics**     | ❓ Not specified in the source record                              |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                              |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 2,921 bronchoscopy frames             |
| **🏥 Imaging Modality** | Bronchoscopy                          |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Classification Task Details

- **Task Type**: Classification of bronchial tube.
- **Number of Classes**: Multiclass (11 lesion types and 7 anatomical levels)

#### 🏷️ Detection Task Details

- **Task Type**: Detection of the recorded targets.

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2023.
- ✅ Carries target annotations for bronchial tube, assembled for detection research.
- 🔐 License: ❓ Not specified in the source record.

#### ⚠️ Usage Considerations

| Aspect                     | Recommendation                                                                                                                                                                      |
|----------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Class Balance**          | The class frequencies are uneven; report per-class precision, recall, and F1 alongside the overall accuracy, and consider class weighting or resampling.                            |
| **External Validation**    | A single-center or single-scanner collection transfers poorly; validate any trained model on an external cohort before drawing clinical conclusions.                                |
| **Annotation Granularity** | Detection labels mark the lesion, not its extent; match the evaluation metric (box IoU versus mask Dice) to the annotation type before comparing methods.                           |
| **Split Discipline**       | Follow the publisher's official train/validation/test split when one ships with the data; for challenge collections, keep the held-out set untouched for leaderboard comparability. |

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
@article{vu2024bm,
title={BM-BronchoLC-A rich bronchoscopy dataset for anatomical landmarks and lung cancer lesion recognition},
author={Vu, Van Giap and Hoang, Anh Duc and Phan, Thu Phuong and Nguyen, Ngoc Du and Nguyen, Thanh Thuy and Nguyen, Duc Nghia and Dao, Ngoc Phu and Doan, Thi Phuong Lan and Nguyen, Thi Thanh Huyen and Trinh, Thi Huong and others},
journal={Scientific Data},
volume={11},
number={1},
pages={321},
year={2024},
publisher={Nature Publishing Group UK London}
}
```

---
