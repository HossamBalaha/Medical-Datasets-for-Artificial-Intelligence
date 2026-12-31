### 🫀 MAMA-MIA

**Study**: Garrucho, et al. (2025). A large-scale multicenter breast cancer DCE-MRI benchmark dataset with expert
segmentations. Scientific Data.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                                |
|-------------------------|----------------------------------------------------------------------------------------|
| **📛 Title**            | MAMA-MIA                                                                               |
| **🔗 Source**           | https://www.synapse.org/Synapse:syn60868042/wiki/628716                                |
| **🎀 Target Organ**     | Mammary Gland / Breast Tissue                                                          |
| **📅 Last Accessed**    | December 18, 2026                                                                      |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Breast Cancer lesions (primary tumors and non-mass-enhanced regions)) |
| **📐 Image Size**       | ❓ Not specified in the source record                                                  |
| **📁 Data Format**      | ❓ Not specified in the source record                                                  |
| **👥 Demographics**     | ❓ Not specified in the source record                                                  |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                                  |

#### 📊 Dataset Composition

| Category                | Details                          |
|-------------------------|----------------------------------|
| **🖼️ Total Images**     | 1506                             |
| **🏥 Imaging Modality** | Magnetic Resonance Imaging (MRI) |
| **🔐 License**          | CC BY-NC-ND 4.0                  |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of breast cancer lesions (primary tumors and non-mass-enhanced regions).
- **Target Structures**: 1 label(s) in the source record (Breast Cancer lesions (primary tumors and non-mass-enhanced
  regions)).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for breast cancer lesions (primary tumors and non-mass-enhanced regions), built for
  segmentation research.
- 📅 The source record dates the collection to 2025.
- 🔐 License: CC BY-NC-ND 4.0.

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
@article{garrucho2025large,
title={A large-scale multicenter breast cancer DCE-MRI benchmark dataset with expert segmentations},
author={Garrucho, Lidia and Kushibar, Kaisar and Reidel, Claire-Anne and Joshi, Smriti and Osuala, Richard and Tsirikoglou, Apostolia and Bobowicz, Maciej and Del Riego, Javier and Catanese, Alessandro and Gwo{\'z}dziewicz, Katarzyna and others},
journal={Scientific Data},
volume={12},
number={1},
pages={453},
year={2025},
publisher={Nature Publishing Group UK London}
}
```

---
