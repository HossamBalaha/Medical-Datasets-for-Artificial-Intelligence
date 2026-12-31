### 🫘 KiPA22

**Study**: He, et al. (2021). Meta Grayscale Adaptive Network for 3D Multi-modality Renal Tumor Segmentation. arXiv.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                  |
|-------------------------|------------------------------------------|
| **📛 Title**            | KiPA22                                   |
| **🔗 Source**           | https://kipa22.grand-challenge.org/      |
| **🫘 Target Organ**     | Kidney (Kidney)                          |
| **📅 Last Accessed**    | December 31, 2026                        |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Kidney and renal tumor) |
| **📐 Image Size**       | ❓ Not specified in the source record    |
| **📁 Data Format**      | NIfTI compressed volumes (.nii.gz)       |
| **👥 Demographics**     | ❓ Not specified in the source record    |
| **🔄 Train/Test Split** | ✅ Yes (70 training / 30 validation)     |

| Category                | Details                                          |
|-------------------------|--------------------------------------------------|
| **🖼️ Total Images**     | 70 for training, 30 for validation, 30 for test. |
| **🏥 Imaging Modality** | Computed Tomography Angiography (CTA)            |
| **🔐 License**          | ❓ Not specified in the source record            |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of kidney.
- **Target Structures**: 4 label(s) in the source record (Kidney)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2022.
- ✅ Carries voxel-level annotations for kidney, assembled for segmentation research.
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
@article{he2021meta,
title={Meta grayscale adaptive network for 3D integrated renal structures segmentation},
author={He, Yuting and Yang, Guanyu and Yang, Jian and Ge, Rongjun and Kong, Youyong and Zhu, Xiaomei and Zhang, Shaobo and Shao, Pengfei and Shu, Huazhong and Dillenseger, Jean-Louis and others},
journal={Medical image analysis},
volume={71},
pages={102055},
year={2021},
publisher={Elsevier}
}
@article{he2020dense,
title={Dense biased networks with deep priori anatomy and hard region adaptation: Semi-supervised learning for fine renal artery segmentation},
author={He, Yuting and Yang, Guanyu and Yang, Jian and Chen, Yang and Kong, Youyong and Wu, Jiasong and Tang, Lijun and Zhu, Xiaomei and Dillenseger, Jean-Louis and Shao, Pengfei and others},
journal={Medical image analysis},
volume={63},
pages={101722},
year={2020},
publisher={Elsevier}
}
@article{shao2011laparoscopic,
title={Laparoscopic partial nephrectomy with segmental renal artery clamping: technique and clinical outcomes},
author={Shao, Pengfei and Qin, Chao and Yin, Changjun and Meng, Xiaoxin and Ju, Xiaobing and Li, Jie and Lv, Qiang and Zhang, Wei and Xu, Zhengquan},
journal={European urology},
volume={59},
number={5},
pages={849--855},
year={2011},
publisher={Elsevier}
}
@article{shao2012precise,
title={Precise segmental renal artery clamping under the guidance of dual-source computed tomography angiography during laparoscopic partial nephrectomy},
author={Shao, Pengfei and Tang, Lijun and Li, Pu and Xu, Yi and Qin, Chao and Cao, Qiang and Ju, Xiaobing and Meng, Xiaoxin and Lv, Qiang and Li, Jie and others},
journal={European urology},
volume={62},
number={6},
pages={1001--1008},
year={2012},
publisher={Elsevier}
}
```

---
