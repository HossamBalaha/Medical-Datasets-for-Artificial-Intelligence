### 🗣️ Sinus Surgery Endoscopic Image Datasets

**Study**: Lin, et al. (2020). LC-GAN: Image-to-Image Translation Based on Generative Adversarial Networks for
Endoscopic Sinus Surgery Images. arXiv.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                              |
|-------------------------|--------------------------------------------------------------------------------------|
| **📛 Title**            | Sinus Surgery Endoscopic Image Datasets                                              |
| **🔗 Source**           | https://github.com/SURA23/Sinus-Surgery-Endoscopic-Image-Datasets?tab=readme-ov-file |
| **🗣️ Target Organ**     | Head and Neck                                                                        |
| **📅 Last Accessed**    | December 31, 2026                                                                    |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Sinus surgery anatomy)                                              |
| **📐 Image Size**       | ❓ Not specified in the source record                                                |
| **📁 Data Format**      | JPEG images                                                                          |
| **👥 Demographics**     | ❓ Not specified in the source record                                                |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                                |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 9,003                                 |
| **🏥 Imaging Modality** | Endoscopy                             |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of the recorded target structures.
- **Target Structures**: As defined in the source record

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2020.
- ✅ Carries voxel-level annotations for head and neck, assembled for segmentation research.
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
@INPROCEEDINGS{9341556,
author={Lin, Shan and Qin, Fangbo and Li, Yangming and Bly, Randall A. and Moe, Kris S. and Hannaford, Blake},
booktitle={2020 IEEE/RSJ International Conference on Intelligent Robots and Systems (IROS)},
title={LC-GAN: Image-to-image Translation Based on Generative Adversarial Network for Endoscopic Images},
year={2020},
volume={},
number={},
pages={2914-2920},
doi={10.1109/IROS45743.2020.9341556}}
```

---
