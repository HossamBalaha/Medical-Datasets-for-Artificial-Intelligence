### 🚽 UroCell

**Study**: Mekuč, et al. (2020). Automatic segmentation of mitochondria and endolysosomes in volumetric electron
microscopy data. Computers in Biology and Medicine.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                       |
|-------------------------|-----------------------------------------------|
| **📛 Title**            | UroCell                                       |
| **🔗 Source**           | https://github.com/MancaZerovnikMekuc/UroCell |
| **🚽 Target Organ**     | Urinary System (Bladder)                      |
| **📅 Last Accessed**    | December 18, 2026                             |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Endolysosomes; Mitochondria) |
| **📐 Image Size**       | ❓ Not specified in the source record         |
| **📁 Data Format**      | ❓ Not specified in the source record         |
| **👥 Demographics**     | ❓ Not specified in the source record         |
| **🔄 Train/Test Split** | ❓ Not specified in the source record         |

#### 📊 Dataset Composition

| Category                | Details                             |
|-------------------------|-------------------------------------|
| **🖼️ Total Images**     | 5                                   |
| **🏥 Imaging Modality** | Electron Microscopy (Volumetric EM) |
| **🔐 License**          | CC-BY-NC-SA 4.0 license             |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of endolysosomes; mitochondria.
- **Target Structures**: 1 label(s) in the source record (Endolysosomes; Mitochondria).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for endolysosomes; mitochondria, built for segmentation research.
- 📅 The source record dates the collection to 2020.
- 🔐 License: CC-BY-NC-SA 4.0 license.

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
@article{ZerovnikMekuc2020,
author = {Manca {Žerovnik Mekuč} and Ciril Bohak and Samo Hudoklin and Byeong Hak Kim and Rok Romih and Min Young Kim and Matija Marolt},
title = {Automatic segmentation of mitochondria and endolysosomes in volumetric electron microscopy data},
journal = {Computers in Biology and Medicine},
volume = {119},
pages = {103693},
year = {2020},
issn = {0010-4825},
doi = {https://doi.org/10.1016/j.compbiomed.2020.103693},
url = {https://www.sciencedirect.com/science/article/pii/S0010482520300792}
}
```

---
