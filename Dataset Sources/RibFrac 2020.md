### 🦴 RibFrac 2020

**Study**: Yang, et al. (2024). Deep Rib Fracture Instance Segmentation and Detection Model Trained on a Large-Scale
Dataset of 6,284 Cases. arXiv.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                               |
|-------------------------|-----------------------------------------------------------------------|
| **📛 Title**            | RibFrac 2020                                                          |
| **🔗 Source**           | https://ribfrac.grand-challenge.org/                                  |
| **🦴 Target Organ**     | Bone (Rib fractures)                                                  |
| **📅 Last Accessed**    | December 31, 2026                                                     |
| **🎯 Supported Tasks**  | 📍 Detection (Rib fractures), ✂️ Segmentation (Rib fracture instance) |
| **📐 Image Size**       | ❓ Not specified in the source record                                 |
| **📁 Data Format**      | NIfTI compressed volumes (.nii.gz)                                    |
| **👥 Demographics**     | ❓ Not specified in the source record                                 |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                 |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 660                                   |
| **🏥 Imaging Modality** | Computed Tomography (CT)              |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of rib fractures.
- **Target Structures**: 4 label(s) in the source record (Rib fractures)

#### 🏷️ Detection Task Details

- **Task Type**: Detection of the recorded targets.

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2020.
- ✅ Carries voxel-level annotations for rib fractures, assembled for segmentation research.
- 🔐 License: ❓ Not specified in the source record.

#### ⚠️ Usage Considerations

| Aspect                     | Recommendation                                                                                                                                                                      |
|----------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Structure Balance**      | The target structures differ in size and prevalence; report per-structure Dice and surface distances, not only the case-level mean.                                                 |
| **Annotation Granularity** | Detection labels mark the lesion, not its extent; match the evaluation metric (box IoU versus mask Dice) to the annotation type before comparing methods.                           |
| **Split Discipline**       | Follow the publisher's official train/validation/test split when one ships with the data; for challenge collections, keep the held-out set untouched for leaderboard comparability. |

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
@article{ribfracchallenge2024,
title={Deep Rib Fracture Instance Segmentation and Classification from CT on the RibFrac Challenge},
author={Yang, Jiancheng and Shi, Rui and Jin, Liang and Huang, Xiaoyang and Kuang, Kaiming and Wei, Donglai and Gu, Shixuan and Liu, Jianying and Liu, Pengfei and Chai, Zhizhong and Xiao, Yongjie and Chen, Hao and Xu, Liming and Du, Bang and Yan, Xiangyi and Tang, Hao and Alessio, Adam and Holste, Gregory and Zhang, Jiapeng and Wang, Xiaoming and He, Jianye and Che, Lixuan and Pfister, Hanspeter and Li, Ming and Ni, Bingbing},
journal={arXiv Preprint},
year={2024}
}

@article{ribfracclinical2020,
title={Deep-Learning-Assisted Detection and Segmentation of Rib Fractures from CT Scans: Development and Validation of FracNet},
author={Jin, Liang and Yang, Jiancheng and Kuang, Kaiming and Ni, Bingbing and Gao, Yiyi and Sun, Yingli and Gao, Pan and Ma, Weiling and Tan, Mingyu and Kang, Hui and Chen, Jiajun and Li, Ming},
journal={eBioMedicine},
year={2020},
publisher={Elsevier}
}
```

---
