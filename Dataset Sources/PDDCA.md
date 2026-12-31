### 🗣️ PDDCA

**Study**: Raudaschl, et al. (2017). Evaluation of Segmentation Methods for Head and Neck Structures in Radiation
Therapy on a Multi-Institutional Dataset. Radiation Oncology.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                        |
|-------------------------|------------------------------------------------|
| **📛 Title**            | PDDCA                                          |
| **🔗 Source**           | https://www.imagenglab.com/newsite/pddca/      |
| **🗣️ Target Organ**     | Head and Neck                                  |
| **📅 Last Accessed**    | December 31, 2026                              |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Head and neck organs at risk) |
| **📐 Image Size**       | ❓ Not specified in the source record          |
| **📁 Data Format**      | NRRD volumes (.nrrd)                           |
| **👥 Demographics**     | ❓ Not specified in the source record          |
| **🔄 Train/Test Split** | ❓ Not specified in the source record          |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 48                                    |
| **🏥 Imaging Modality** | Computed Tomography (CT)              |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of brainstem, optic chiasm, mandible, left and right optic nerves, left and right parotid
  glands, left and right submandibular glands.
- **Target Structures**: 9 label(s) in the source record (Brainstem, Optic Chiasm, Mandible, Left and Right Optic
  Nerves, Left and Right Parotid Glands, Left and Right Submandibular Glands)

#### 💡 Usage Notes

- 📅 The source record dates the collection to March 8th, 2017.
- ✅ Carries voxel-level annotations for brainstem, optic chiasm, mandible, left and right optic nerves, left and right
  parotid glands, left and right submandibular glands, assembled for segmentation research.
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
@article{raudaschl2017evaluation,
title={Evaluation of segmentation methods on head and neck CT: auto-segmentation challenge 2015},
author={Raudaschl, Patrik F and Zaffino, Paolo and Sharp, Gregory C and Spadea, Maria Francesca and Chen, Antong and Dawant, Benoit M and Albrecht, Thomas and Gass, Tobias and Langguth, Christoph and L{\"u}thi, Marcel and others},
journal={Medical physics},
volume={44},
number={5},
pages={2020--2036},
year={2017},
publisher={Wiley Online Library}
}
```

---
