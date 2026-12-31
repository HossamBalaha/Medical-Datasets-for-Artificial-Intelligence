### 🧠 UCSF-PDGM

**Study**: Calabrese, et al. (2022). The University of California San Francisco preoperative diffuse glioma MRI dataset.
Radiology: Artificial Intelligence.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                |
|-------------------------|----------------------------------------|
| **📛 Title**            | UCSF-PDGM                              |
| **🔗 Source**           | https://doi.org/10.7937/tcia.bdgf-8v37 |
| **🧠 Target Organ**     | Central Nervous System (Brain)         |
| **📅 Last Accessed**    | December 18, 2026                      |
| **🎯 Supported Tasks**  | ✂️ Segmentation (brain lesion)         |
| **📐 Image Size**       | ❓ Not specified in the source record  |
| **📁 Data Format**      | ❓ Not specified in the source record  |
| **👥 Demographics**     | ❓ Not specified in the source record  |
| **🔄 Train/Test Split** | ❓ Not specified in the source record  |

#### 📊 Dataset Composition

| Category                | Details                          |
|-------------------------|----------------------------------|
| **🖼️ Total Images**     | 501                              |
| **🏥 Imaging Modality** | Magnetic Resonance Imaging (MRI) |
| **🔐 License**          | TCIA Restricted                  |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of brain lesion.
- **Target Structures**: 1 label(s) in the source record (brain lesion).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for brain lesion, built for segmentation research.
- 📅 The source record dates the collection to 2022.
- 🔐 License: TCIA Restricted.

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
@article{calabrese2022university,
title={The University of California San Francisco preoperative diffuse glioma MRI dataset},
author={Calabrese, Evan and Villanueva-Meyer, Javier E and Rudie, Jeffrey D and Rauschecker, Andreas M and Baid, Ujjwal and Bakas, Spyridon and Cha, Soonmee and Mongan, John T and Hess, Christopher P},
journal={Radiology: Artificial Intelligence},
volume={4},
number={6},
pages={e220058},
year={2022}
}
```

---
