### 🎀 MIST-HER2

**Study**: Li, et al. (2023). Adaptive Supervised PatchNCE Loss for Learning H&E-to-IHC Stain Translation with
Inconsistent Ground-Truth Image Pairs. Medical Image Computing and Computer-Assisted Intervention (MICCAI).
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                              |
|-------------------------|--------------------------------------------------------------------------------------|
| **📛 Title**            | MIST-HER2                                                                            |
| **🔗 Source**           | https://drive.google.com/drive/folders/146V99Zv1LzoHFYlXvSDhKmflIL-joo6p?usp=sharing |
| **🎀 Target Organ**     | Breast                                                                               |
| **📅 Last Accessed**    | December 31, 2026                                                                    |
| **🎯 Supported Tasks**  | 🔄 Image-to-Image Translation (H&E to IHC)                                           |
| **📐 Image Size**       | 1024 × 1024 pixels                                                                   |
| **📁 Data Format**      | JPEG images                                                                          |
| **👥 Demographics**     | ❓ Not specified in the source record                                                |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                                |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 22,688                                |
| **🏥 Imaging Modality** | Histopathology                        |
| **🔐 License**          | ❓ Not specified in the source record |

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2023.
- ✅ Carries diagnostic labels for breast classification.
- 🔐 License: ❓ Not specified in the source record.

#### ⚠️ Usage Considerations

| Aspect               | Recommendation                                                                                                                                                                      |
|----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Task Fit**         | Confirm the task's evaluation protocol against the publisher's definition before comparing results with published baselines.                                                        |
| **Split Discipline** | Follow the publisher's official train/validation/test split when one ships with the data; for challenge collections, keep the held-out set untouched for leaderboard comparability. |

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
@inproceedings{li2023adaptive,
title={Adaptive supervised patchnce loss for learning h\&e-to-ihc stain translation with inconsistent groundtruth image pairs},
author={Li, Fangda and Hu, Zhiqiang and Chen, Wen and Kak, Avinash},
booktitle={International Conference on Medical Image Computing and Computer-Assisted Intervention},
pages={632--641},
year={2023},
organization={Springer}
}
```

---
