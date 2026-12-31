### 🩺 Adrenal-ACC-Ki67-Seg

**Study**: Ahmed, et al. (2020). Radiomic mapping model for prediction of Ki-67 expression in adrenocortical carcinoma.
Clinical Radiology.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                    |
|-------------------------|--------------------------------------------|
| **📛 Title**            | Adrenal-ACC-Ki67-Seg                       |
| **🔗 Source**           | https://doi.org/10.7937/1FPG-VM46          |
| **🧬 Target Organ**     | Abdominal Region (Multi-organ)             |
| **📅 Last Accessed**    | December 18, 2026                          |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Adrenocortical carcinoma) |
| **📐 Image Size**       | ❓ Not specified in the source record      |
| **📁 Data Format**      | ❓ Not specified in the source record      |
| **👥 Demographics**     | ❓ Not specified in the source record      |
| **🔄 Train/Test Split** | ❓ Not specified in the source record      |

#### 📊 Dataset Composition

| Category                | Details                  |
|-------------------------|--------------------------|
| **🖼️ Total Images**     | 53                       |
| **🏥 Imaging Modality** | Computed Tomography (CT) |
| **🔐 License**          | CC BY 4.0                |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of adrenocortical carcinoma.
- **Target Structures**: 1 label(s) in the source record (Adrenocortical carcinoma).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for adrenocortical carcinoma, built for segmentation research.
- 📅 The source record dates the collection to 2020.
- 🔐 License: CC BY 4.0.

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
@article{Adrenal-ACC-Ki67,
title={Radiomic mapping model for prediction of Ki-67 expression in adrenocortical carcinoma},
author={Ahmed, AA and Elmohr, MM and Fuentes, D and Habra, MA and Fisher, SB and Perrier, ND and Zhang, M and Elsayes, KM},
journal={Clinical Radiology},
volume={75},
number={6},
pages={479--e17},
year={2020}
}
```

---
