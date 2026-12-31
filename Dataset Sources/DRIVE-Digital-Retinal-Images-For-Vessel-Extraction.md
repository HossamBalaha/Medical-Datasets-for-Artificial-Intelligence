### 👁️ DRIVE: Digital Retinal Images for Vessel Extraction

**Study**: Staal, et al. (2004). Ridge-based vessel segmentation in color images of the retina. IEEE transactions on
medical imaging.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                             |
|-------------------------|-----------------------------------------------------|
| **📛 Title**            | DRIVE: Digital Retinal Images for Vessel Extraction |
| **🔗 Source**           | https://drive.grand-challenge.org/                  |
| **👁️ Target Organ**     | Eye (Retina / Fundus)                               |
| **📅 Last Accessed**    | December 18, 2026                                   |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Fundus Blood vessel)               |
| **📐 Image Size**       | ❓ Not specified in the source record               |
| **📁 Data Format**      | ❓ Not specified in the source record               |
| **👥 Demographics**     | ❓ Not specified in the source record               |
| **🔄 Train/Test Split** | ❓ Not specified in the source record               |

#### 📊 Dataset Composition

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 40                                    |
| **🏥 Imaging Modality** | Color Fundus Photography              |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of fundus blood vessel.
- **Target Structures**: 1 label(s) in the source record (Fundus Blood vessel).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for fundus blood vessel, built for segmentation research.
- 📅 The source record dates the collection to 2004.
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
@article{staal2004ridge,
title={Ridge-based vessel segmentation in color images of the retina},
author={Staal, Joes and Abr{\`a}moff, Michael D and Niemeijer, Meindert and Viergever, Max A and Van Ginneken, Bram},
journal={IEEE transactions on medical imaging},
volume={23},
number={4},
pages={501--509},
year={2004}
}
```

---
