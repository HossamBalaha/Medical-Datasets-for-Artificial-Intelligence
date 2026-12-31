### 🧠 INSTANCE22

**Study**: Li, et al. (2023). The state-of-the-art 3D anisotropic intracranial hemorrhage segmentation on non-contrast
head CT: The INSTANCE challenge. .
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                            |
|-------------------------|----------------------------------------------------|
| **📛 Title**            | INSTANCE22                                         |
| **🔗 Source**           | https://instance.grand-challenge.org/Instance2022/ |
| **🧠 Target Organ**     | Central Nervous System (Brain)                     |
| **📅 Last Accessed**    | December 18, 2026                                  |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Intracranial Hemorrhage)          |
| **📐 Image Size**       | ❓ Not specified in the source record              |
| **📁 Data Format**      | ❓ Not specified in the source record              |
| **👥 Demographics**     | ❓ Not specified in the source record              |
| **🔄 Train/Test Split** | ❓ Not specified in the source record              |

#### 📊 Dataset Composition

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 100                                   |
| **🏥 Imaging Modality** | Computed Tomography (CT)              |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of intracranial hemorrhage.
- **Target Structures**: 1 label(s) in the source record (Intracranial Hemorrhage).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for intracranial hemorrhage, built for segmentation research.
- 📅 The source record dates the collection to 2022.
- 🔐 License: ❓ Not specified in the source record.

#### ⚠️ Usage Considerations

| Aspect                | Recommendation                                                                                                                                                                      |
|-----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Sparse Foreground** | A single target structure makes the mask sparse; track Dice alongside boundary or Hausdorff metrics, and consider boundary-weighted or topology-aware losses.                       |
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
@article{INSTANCE22,
Author = {Xiangyu Li and Gongning Luo and Kuanquan Wang and Hongyu Wang and Jun Liu and Xinjie Liang and Jie Jiang and Zhenghao Song and Chunyue Zheng and Haokai Chi and Mingwang Xu and Yingte He and Xinghua Ma and Jingwen Guo and Yifan Liu and Chuanpu Li and Zeli Chen and Md Mahfuzur Rahman Siddiquee and Andriy Myronenko and Antoine P. Sanner and Anirban Mukhopadhyay and Ahmed E. Othman and Xingyu Zhao and Weiping Liu and Jinhuang Zhang and Xiangyuan Ma and Qinghui Liu and Bradley J. MacIntosh and Wei Liang and Moona Mazher and Abdul Qayyum and Valeriia Abramova and Xavier Lladó and Shuo Li},
Title = {The state-of-the-art 3D anisotropic intracranial hemorrhage segmentation on non-contrast head CT: The INSTANCE challenge},
Year = {2023},
Eprint = {arXiv:2301.03281},
}
```

---
