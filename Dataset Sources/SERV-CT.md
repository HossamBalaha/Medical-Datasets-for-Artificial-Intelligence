### 🩺 SERV-CT

**Study**: Edwards, et al. (2020). SERV-CT: A disparity dataset from CT for validation of soft-tissue endoscopy.
International Journal of Computer Assisted Radiology and Surgery.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                                                                                      |
|-------------------------|----------------------------------------------------------------------------------------------------------------------------------------------|
| **📛 Title**            | SERV-CT                                                                                                                                      |
| **🔗 Source**           | https://rdr.ucl.ac.uk/articles/dataset/SERV-CT_A_disparity_dataset_from_cone-beam_CT_for_validation_of_endoscopic_3D_reconstruction/26352199 |
| **🩺 Target Organ**     | Gastrointestinal                                                                                                                             |
| **📅 Last Accessed**    | December 31, 2026                                                                                                                            |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Surgical instruments), 🔍 Depth Estimation (Stereo endoscopy)                                                               |
| **📐 Image Size**       | 720 × 576 pixels                                                                                                                             |
| **📁 Data Format**      | JPEG images                                                                                                                                  |
| **👥 Demographics**     | ❓ Not specified in the source record                                                                                                        |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                                                                                        |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 16                                    |
| **🏥 Imaging Modality** | Endoscopy                             |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of the recorded target structures.
- **Target Structures**: As defined in the source record

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2020.
- ✅ Carries voxel-level annotations for gastrointestinal, assembled for segmentation research.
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
@article{edwards2020serv,
title={SERV-CT: A disparity dataset from CT for validation of endoscopic 3D reconstruction},
author={Edwards, PJ and Psychogyios, Dimitris and Speidel, Stefanie and Maier-Hein, Lena and Stoyanov, Danail},
journal={arXiv preprint arXiv:2012.11779},
year={2020}
}
```

---
