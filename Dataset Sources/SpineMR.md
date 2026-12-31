### 🦴 SpineMR

**Study**: Zuki\'c, et al. (2014). Robust detection and segmentation for diagnosis of vertebral diseases using routine
MR images. Computer Graphics Forum.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                    |
|-------------------------|----------------------------------------------------------------------------|
| **📛 Title**            | SpineMR                                                                    |
| **🔗 Source**           | https://www.cg.informatik.uni-siegen.de/en/spine-segmentation-and-analysis |
| **🦴 Target Organ**     | Skeletal System (Bone and Spine)                                           |
| **📅 Last Accessed**    | December 18, 2026                                                          |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Spine)                                                    |
| **📐 Image Size**       | ❓ Not specified in the source record                                      |
| **📁 Data Format**      | ❓ Not specified in the source record                                      |
| **👥 Demographics**     | ❓ Not specified in the source record                                      |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                      |

#### 📊 Dataset Composition

| Category                | Details                          |
|-------------------------|----------------------------------|
| **🖼️ Total Images**     | 172                              |
| **🏥 Imaging Modality** | Magnetic Resonance Imaging (MRI) |
| **🔐 License**          | CC BY-NC                         |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of spine.
- **Target Structures**: 18 label(s) in the source record (Spine).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for spine, built for segmentation research.
- 📅 The source record dates the collection to 2014.
- 🔐 License: CC BY-NC.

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
@inproceedings{zukic2014robust,
title={Robust detection and segmentation for diagnosis of vertebral diseases using routine MR images},
author={Zuki{\'c}, D{\v{z}}enan and Vlas{\'a}k, Ale{\v{s}} and Egger, Jan and Ho{\v{r}}{\'\i}nek, Daniel and Nimsky, Christopher and Kolb, Andreas},
booktitle={Computer Graphics Forum},
volume={33},
number={6},
pages={190--204},
year={2014}
}
```

---
