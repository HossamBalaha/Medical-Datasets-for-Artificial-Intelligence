### 🩺 DigestPath 2019

**Study**: Da, et al. (2022). DigestPath: A benchmark dataset with challenge review for the pathological detection and
segmentation of digestive-system. Medical Image Analysis.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                |
|-------------------------|--------------------------------------------------------|
| **📛 Title**            | DigestPath 2019                                        |
| **🔗 Source**           | https://digestpath2019.grand-challenge.org/Home/       |
| **🩺 Target Organ**     | Gastrointestinal                                       |
| **📅 Last Accessed**    | December 31, 2026                                      |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Digestive lesions), 📍 Detection      |
| **📐 Image Size**       | Variable (min 2516 × 4297 to max 22701 × 19314 pixels) |
| **📁 Data Format**      | ❓ Not specified in the source record                  |
| **👥 Demographics**     | ❓ Not specified in the source record                  |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                  |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 250                                   |
| **🏥 Imaging Modality** | Histopathology                        |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of the recorded target structures.
- **Target Structures**: As defined in the source record

#### 🏷️ Detection Task Details

- **Task Type**: Detection of the recorded targets.

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2019.
- ✅ Carries voxel-level annotations for gastrointestinal, assembled for segmentation research.
- 🔐 License: ❓ Not specified in the source record.

#### ⚠️ Usage Considerations

| Aspect                     | Recommendation                                                                                                                                                                      |
|----------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Sparse Foreground**      | A single target structure makes the mask sparse; track Dice alongside boundary or Hausdorff metrics, and consider boundary-weighted or topology-aware losses.                       |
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
@article{da2022digestpath,
title={DigestPath: A benchmark dataset with challenge review for the pathological detection and segmentation of digestive-system},
author={Da, Qian and Huang, Xiaodi and Li, Zhongyu and Zuo, Yanfei and Zhang, Chenbin and Liu, Jingxin and Chen, Wen and Li, Jiahui and Xu, Dou and Hu, Zhiqiang and others},
journal={Medical Image Analysis},
volume={80},
pages={102485},
year={2022},
publisher={Elsevier}
}
```

---
