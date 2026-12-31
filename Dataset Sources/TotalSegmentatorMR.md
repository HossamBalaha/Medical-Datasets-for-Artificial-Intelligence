### 🩺 TotalSegmentatorMR

**Study**: D'Antonoli, et al. (2024). TotalSegmentator MRI: Sequence-Independent Segmentation of 59 Anatomical
Structures in MR images. arXiv:2405.19492.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                            |
|-------------------------|----------------------------------------------------|
| **📛 Title**            | TotalSegmentatorMR                                 |
| **🔗 Source**           | https://zenodo.org/records/14710732                |
| **🩺 Target Organ**     | Multi-region (Chest, Abdomen, Pelvis) / Whole Body |
| **📅 Last Accessed**    | December 18, 2026                                  |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Whole body organs)                |
| **📐 Image Size**       | ❓ Not specified in the source record              |
| **📁 Data Format**      | ❓ Not specified in the source record              |
| **👥 Demographics**     | ❓ Not specified in the source record              |
| **🔄 Train/Test Split** | ❓ Not specified in the source record              |

#### 📊 Dataset Composition

| Category                | Details                          |
|-------------------------|----------------------------------|
| **🖼️ Total Images**     | 616                              |
| **🏥 Imaging Modality** | Magnetic Resonance Imaging (MRI) |
| **🔐 License**          | CC BY 4.0                        |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of whole body organs.
- **Target Structures**: 50 label(s) in the source record (Whole body organs).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for whole body organs, built for segmentation research.
- 📅 The source record dates the collection to 2024.
- 🔐 License: CC BY 4.0.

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
@article{TotalSegmentatorMR,
Author = {Tugba Akinci D'Antonoli and Lucas K. Berger and Ashraya K. Indrakanti and Nathan Vishwanathan and Jakob Weiß and Matthias Jung and Zeynep Berkarda and Alexander Rau and Marco Reisert and Thomas Küstner and Alexandra Walter and Elmar M. Merkle and Martin Segeroth and Joshy Cyriac and Shan Yang and Jakob Wasserthal},
Title = {TotalSegmentator MRI: Sequence-Independent Segmentation of 59 Anatomical Structures in MR images},
Year = {2024},
Journal = {arXiv:2405.19492},
}
```

---
