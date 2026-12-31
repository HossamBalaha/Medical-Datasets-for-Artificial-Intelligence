### 👁️ OCTA-500

**Study**: Li, et al. (2019). OCTA-500. IEEE Transactions on Medical Imaging (dataset release article).
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                        |
|-------------------------|------------------------------------------------|
| **📛 Title**            | OCTA-500                                       |
| **🔗 Source**           | https://ieee-dataport.org/open-access/octa-500 |
| **👁️ Target Organ**     | Eye (Eye)                                      |
| **📅 Last Accessed**    | December 31, 2026                              |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Retinal vasculature on OCTA)  |
| **📐 Image Size**       | 400 × 400 pixels                               |
| **📁 Data Format**      | ❓ Not specified in the source record          |
| **👥 Demographics**     | ❓ Not specified in the source record          |
| **🔄 Train/Test Split** | ❓ Not specified in the source record          |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 300 images                            |
| **🏥 Imaging Modality** | Fundus photography                    |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of eye.
- **Target Structures**: 1 label(s) in the source record (Eye)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2020.
- ✅ Carries voxel-level annotations for eye, assembled for segmentation research.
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
@article{li2019octa,
title={OCTA-500},
author={Li, Mingchao and Chen, Yerui and Yuan, Songtao and Chen, Qiang},
journal={IEEE Transactions on Medical Imaging},
volume={39},
number={9},
pages={2806--2818},
year={2019},
publisher={IEEE},
doi={10.1109/TMI.2020.2992244},
url={https://doi.org/10.1109/TMI.2020.2992244}
}

@ARTICLE{9085991,
author={Li, Mingchao and Chen, Yerui and Ji, Zexuan and Xie, Keren and Yuan, Songtao and Chen, Qiang and Li, Shuo},
journal={IEEE Transactions on Medical Imaging},
title={Image Projection Network: 3D to 2D Image Segmentation in OCTA Images},
year={2020},
volume={39},
number={11},
pages={3343-3354},
doi={10.1109/TMI.2020.2992244}}
```

---
