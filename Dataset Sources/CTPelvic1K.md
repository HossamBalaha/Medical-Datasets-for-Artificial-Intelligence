### 🦴 CTPelvic1K

**Study**: Liu, et al. (2021). Deep learning to segment pelvic bones: large-scale CT datasets and baseline models.
International Journal of Computer Assisted Radiology and Surgery.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                      |
|-------------------------|----------------------------------------------|
| **📛 Title**            | CTPelvic1K                                   |
| **🔗 Source**           | https://github.com/MIRACLE-Center/CTPelvic1K |
| **🩺 Target Organ**     | Pelvis (Pelvis)                              |
| **📅 Last Accessed**    | December 31, 2026                            |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Pelvic bones)               |
| **📐 Image Size**       | ❓ Not specified in the source record        |
| **📁 Data Format**      | NIfTI compressed volumes (.nii.gz)           |
| **👥 Demographics**     | ❓ Not specified in the source record        |
| **🔄 Train/Test Split** | ❓ Not specified in the source record        |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 1,184 pelvic CT volumes               |
| **🏥 Imaging Modality** | Computed Tomography (CT)              |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of pelvis.
- **Target Structures**: 4 label(s) in the source record (Pelvis)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2020.
- ✅ Carries voxel-level annotations for pelvis, assembled for segmentation research.
- 🔐 License: ❓ Not specified in the source record.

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
@article{deep_learning_to_segment_pelvic_bones:_large-scale_ct_datasets_and_baseline_models,
title = {Deep learning to segment pelvic bones: large-scale CT datasets and baseline models},
author = {Liu, Pengbo and Han, Hu and Du, Yuanqi and Zhu, Heqin and Li, Yinhao and Gu, Feng and Xiao, Honghu and Li, Jun and Zhao, Chunpeng and Xiao, Li and Wu, Xinbao and Zhou, S. Kevin},
journal = {International Journal of Computer Assisted Radiology and Surgery},
volume = {16},
number = {5},
year = {2021},
pages = {749},
doi = {10.1007/s11548-021-02363-8},
abstract = {Pelvic bone segmentation in CT has always been an essential step in clinical diagnosis and surgery planning of pelvic bone diseases. Existing methods for pelvic bone segmentation are either hand-crafted or semi-automatic and achieve limited accuracy when dealing with image appearance variations due to the multi-site domain shift, the presence of contrasted vessels, coprolith and chyme, bone fractures, low dose, metal artifacts, etc. Due to the lack of a large-scale pelvic CT dataset with annotations, deep learning methods are not fully explored.},
url = {https://doi.org/10.1007/s11548-021-02363-8},
}
```

---
