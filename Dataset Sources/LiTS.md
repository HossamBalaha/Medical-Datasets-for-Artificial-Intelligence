### 🩺 LiTS

**Study**: Bilic, et al. (2023). The Liver Tumor Segmentation Benchmark (LiTS). Medical Image Analysis.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                             |
|-------------------------|-----------------------------------------------------|
| **📛 Title**            | LiTS                                                |
| **🔗 Source**           | https://competitions.codalab.org/competitions/17094 |
| **🩺 Target Organ**     | Liver (Liver)                                       |
| **📅 Last Accessed**    | December 31, 2026                                   |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Liver and liver tumors)            |
| **📐 Image Size**       | ❓ Not specified in the source record               |
| **📁 Data Format**      | NIfTI compressed volumes (.nii.gz)                  |
| **👥 Demographics**     | ❓ Not specified in the source record               |
| **🔄 Train/Test Split** | ✅ Yes (131 training / 70 test)                     |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 131 for training, 70 for test         |
| **🏥 Imaging Modality** | Computed Tomography (CT)              |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of liver.
- **Target Structures**: 2 label(s) in the source record (Liver)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2017.
- ✅ Carries voxel-level annotations for liver, assembled for segmentation research.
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
@article{bilic2023liver,
title={The liver tumor segmentation benchmark (lits)},
author={Bilic, Patrick and Christ, Patrick and Li, Hongwei Bran and Vorontsov, Eugene and Ben-Cohen, Avi and Kaissis, Georgios and Szeskin, Adi and Jacobs, Colin and Mamani, Gabriel Efrain Humpire and Chartrand, Gabriel and others},
journal={Medical Image Analysis},
volume={84},
pages={102680},
year={2023},
publisher={Elsevier}
}
```

---
