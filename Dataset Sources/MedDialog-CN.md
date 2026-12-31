### 📄 MedDialog-CN

**Study**: Chen, et al. (2020). MedDialog: A Large-Scale Medical Dialogue Dataset. arXiv.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                  |
|-------------------------|--------------------------------------------------------------------------|
| **📛 Title**            | MedDialog-CN                                                             |
| **🔗 Source**           | https://drive.google.com/drive/folders/1r09_i8nJ9c1nliXVGXwSqRYqklcHd9e2 |
| **📄 Target Organ**     | Clinical Documents                                                       |
| **📅 Last Accessed**    | December 31, 2026                                                        |
| **🎯 Supported Tasks**  | 💬 Dialogue Generation (Clinical conversations)                          |
| **📐 Image Size**       | ❓ Not specified in the source record                                    |
| **📁 Data Format**      | Text records                                                             |
| **👥 Demographics**     | ❓ Not specified in the source record                                    |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                    |

| Category                | Details                                |
|-------------------------|----------------------------------------|
| **🖼️ Total Images**     | 1.1 million dialogue pairs             |
| **🏥 Imaging Modality** | Clinical text (clinical conversations) |
| **🔐 License**          | ❓ Not specified in the source record  |

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2020.
- ✅ Carries diagnostic labels for clinical documents classification.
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
@article{chen2020meddiag,
title={MedDialog: a large-scale medical dialogue dataset},
author={Chen, Shu and Ju, Zeqian and Dong, Xiangyu and Fang, Hongchao and Wang, Sicheng and Yang, Yue and Zeng, Jiaqi and Zhang, Ruisi and Zhang, Ruoyu and Zhou, Meng and Zhu, Penghui and Xie, Pengtao},
journal={arXiv preprint arXiv:2004.03329},
year={2020}
}
```

---
