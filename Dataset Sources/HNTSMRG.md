### 🗣️ HNTSMRG

**Study**: The challenge's training-data record on Zenodo — HNTSMRG 2024: Head and Neck Tumor Segmentation and MR-to-CT
Radiotherapy Planning (2024).
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                               |
|-------------------------|---------------------------------------|
| **📛 Title**            | HNTSMRG                               |
| **🔗 Source**           | https://zenodo.org/records/11199559   |
| **🗣️ Target Organ**     | Head and Neck Region                  |
| **📅 Last Accessed**    | December 18, 2026                     |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Tumor)               |
| **📐 Image Size**       | ❓ Not specified in the source record |
| **📁 Data Format**      | ❓ Not specified in the source record |
| **👥 Demographics**     | ❓ Not specified in the source record |
| **🔄 Train/Test Split** | ❓ Not specified in the source record |

#### 📊 Dataset Composition

| Category                | Details                          |
|-------------------------|----------------------------------|
| **🖼️ Total Images**     | 150                              |
| **🏥 Imaging Modality** | Magnetic Resonance Imaging (MRI) |
| **🔐 License**          | CC-BY-NC 4.0                     |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of tumor.
- **Target Structures**: 1 label(s) in the source record (Tumor).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for tumor, built for segmentation research.
- 📅 The source record dates the collection to 2024.
- 🔐 License: CC-BY-NC 4.0.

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
@dataset{HNTSMRG,
author = {Wahid, Kareem and
Dede, Cem and
Naser, Mohamed and
Fuller, Clifton},
title = {Training Dataset for HNTSMRG 2024 Challenge},
month = may,
year = 2024,
publisher = {Zenodo},
doi = {10.5281/zenodo.11199559},
url = {https://doi.org/10.5281/zenodo.11199559},
}
```

---
