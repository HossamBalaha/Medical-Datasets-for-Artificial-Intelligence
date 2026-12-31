### 🧠 L2R-OASIS

**Study**: Marcus, et al. (2007). Open Access Series of Imaging Studies (OASIS): Cross-Sectional MRI Data in Young,
Middle Aged, Nondemented, and Demented Older Adults. Journal of Cognitive Neuroscience.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                         |
|-------------------------|-------------------------------------------------|
| **📛 Title**            | L2R-OASIS                                       |
| **🔗 Source**           | https://learn2reg.grand-challenge.org/Datasets/ |
| **🧠 Target Organ**     | Brain (Brain)                                   |
| **📅 Last Accessed**    | December 31, 2026                               |
| **🎯 Supported Tasks**  | 🔁 Registration (Brain MRI), ✂️ Segmentation    |
| **📐 Image Size**       | ❓ Not specified in the source record           |
| **📁 Data Format**      | NIfTI compressed volumes (.nii.gz)              |
| **👥 Demographics**     | ❓ Not specified in the source record           |
| **🔄 Train/Test Split** | ❓ Not specified in the source record           |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 416                                   |
| **🏥 Imaging Modality** | Magnetic Resonance Imaging (MRI)      |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of brain.
- **Target Structures**: 35 label(s) in the source record (Brain)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2007.
- ✅ Carries voxel-level annotations for brain, assembled for segmentation research.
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
@article{marcus2007open,
title={Open Access Series of Imaging Studies (OASIS): cross-sectional MRI data in young, middle aged, nondemented, and demented older adults},
author={Marcus, Daniel S and Wang, Tracy H and Parker, Jamie and Csernansky, John G and Morris, John C and Buckner, Randy L},
journal={Journal of cognitive neuroscience},
volume={19},
number={9},
pages={1498--1507},
year={2007},
publisher={MIT Press One Rogers Street, Cambridge, MA 02142-1209, USA journals-info~…}
}
```

---
