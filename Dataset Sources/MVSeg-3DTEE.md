### ❤️ MVSeg-3DTEE

**Study**: Carnahan (2023). Towards Patient-Specific Mitral Valve Modeling from 3D Transesophageal Echocardiography.
Western University Electronic Thesis and Dissertation Repository.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                        |
|-------------------------|----------------------------------------------------------------|
| **📛 Title**            | MVSeg-3DTEE                                                    |
| **🔗 Source**           | https://www.synapse.org/Synapse:syn51186045/wiki/621356        |
| **❤️ Target Organ**     | Heart (Mitral valve)                                           |
| **📅 Last Accessed**    | December 31, 2026                                              |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Mitral valve on 3D TEE)                       |
| **📐 Image Size**       | ❓ Not specified in the source record                          |
| **📁 Data Format**      | NIfTI compressed volumes (.nii.gz)                             |
| **👥 Demographics**     | ❓ Not specified in the source record                          |
| **🔄 Train/Test Split** | ✅ Yes (as recorded in the source: train 105, val 30, test 40) |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | train 105, val 30, test 40            |
| **🏥 Imaging Modality** | Ultrasound                            |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of mitral valve.
- **Target Structures**: 2 label(s) in the source record (Mitral valve)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2023.
- ✅ Carries voxel-level annotations for mitral valve, assembled for segmentation research.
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
@article{carnahan2023towards,
title={Towards Patient Specific Mitral Valve Modelling via Dynamic 3D Transesophageal Echocardiography},
author={Carnahan, Patrick},
year={2023}
}
```

---
