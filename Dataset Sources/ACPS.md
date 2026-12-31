### 👁️ ACPS

**Study**: Chiu, et al. (2013). Automatic cone photoreceptor segmentation using graph theory and dynamic programming.
Biomedical optics express.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                 |
|-------------------------|---------------------------------------------------------|
| **📛 Title**            | ACPS                                                    |
| **🔗 Source**           | https://people.duke.edu/~sf59/Chiu_BOE_2013_dataset.htm |
| **👁️ Target Organ**     | Eye (Cone photoreceptors)                               |
| **📅 Last Accessed**    | December 31, 2026                                       |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Cone photoreceptors)                   |
| **📐 Image Size**       | ❓ Not specified in the source record                   |
| **📁 Data Format**      | MATLAB matrices (.mat)                                  |
| **👥 Demographics**     | ❓ Not specified in the source record                   |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                   |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 840 adaptive-optics retinal images    |
| **🏥 Imaging Modality** | Optical imaging                       |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of cone photoreceptors.
- **Target Structures**: 1 label(s) in the source record (Cone photoreceptors)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2013.
- ✅ Carries voxel-level annotations for cone photoreceptors, assembled for segmentation research.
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
@article{chiu2013automatic,
title={Automatic cone photoreceptor segmentation using graph theory and dynamic programming},
author={Chiu, Stephanie J and Lokhnygina, Yuliya and Dubis, Adam M and Dubra, Alfredo and Carroll, Joseph and Izatt, Joseph A and Farsiu, Sina},
journal={Biomedical optics express},
volume={4},
number={6},
pages={924--937},
year={2013},
publisher={Optica Publishing Group}
}
```

---
