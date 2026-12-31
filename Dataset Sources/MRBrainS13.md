### 🧠 MRBrainS13

**Study**: Mendrik, et al. (2015). MRBrainS Challenge: Online Evaluation Framework for Brain Tissue Segmentation on MRI.
MICCAI Grand Challenges.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                |
|-------------------------|--------------------------------------------------------|
| **📛 Title**            | MRBrainS13                                             |
| **🔗 Source**           | https://mrbrains13.isi.uu.nl/index.html                |
| **🧠 Target Organ**     | Brain (Gray matter, white matter, cerebrospinal fluid) |
| **📅 Last Accessed**    | December 31, 2026                                      |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Brain tissue)                         |
| **📐 Image Size**       | ❓ Not specified in the source record                  |
| **📁 Data Format**      | NIfTI volumes (.nii)                                   |
| **👥 Demographics**     | ❓ Not specified in the source record                  |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                  |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 20                                    |
| **🏥 Imaging Modality** | Magnetic Resonance Imaging (MRI)      |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of gray matter, white matter, cerebrospinal fluid.
- **Target Structures**: 3 label(s) in the source record (Gray matter, white matter, cerebrospinal fluid)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2013.
- ✅ Carries voxel-level annotations for gray matter, white matter, cerebrospinal fluid, assembled for segmentation
  research.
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
@article{mendrik2015mrbrains,
title={MRBrainS challenge: online evaluation framework for brain image segmentation in 3T MRI scans},
author={Mendrik, Adri{\"e}nne M and Vincken, Koen L and Kuijf, Hugo J and Breeuwer, Marcel and Bouvy, Willem H and De Bresser, Jeroen and Alansary, Amir and De Bruijne, Marleen and Carass, Aaron and El-Baz, Ayman and others},
journal={Computational intelligence and neuroscience},
volume={2015},
number={1},
pages={813696},
year={2015},
publisher={Wiley Online Library}
}
```

---
