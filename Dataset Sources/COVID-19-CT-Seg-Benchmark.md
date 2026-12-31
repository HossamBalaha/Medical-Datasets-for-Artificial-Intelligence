### 🫁 COVID-19-CT-Seg-Benchmark

**Study**: Antonelli, et al. (2022). The medical segmentation decathlon. Nature Communications.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                              |
|-------------------------|------------------------------------------------------|
| **📛 Title**            | COVID-19-CT-Seg-Benchmark                            |
| **🔗 Source**           | https://github.com/JunMa11/COVID-19-CT-Seg-Benchmark |
| **🫁 Target Organ**     | Respiratory System (Lungs / Chest)                   |
| **📅 Last Accessed**    | December 18, 2026                                    |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Lungs)                              |
| **📐 Image Size**       | ❓ Not specified in the source record                |
| **📁 Data Format**      | ❓ Not specified in the source record                |
| **👥 Demographics**     | ❓ Not specified in the source record                |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                |

#### 📊 Dataset Composition

| Category                | Details                  |
|-------------------------|--------------------------|
| **🖼️ Total Images**     | 402                      |
| **🏥 Imaging Modality** | Computed Tomography (CT) |
| **🔐 License**          | CC BY 3.0                |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of lungs.
- **Target Structures**: 2 label(s) in the source record (Lungs).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for lungs, built for segmentation research.
- 📅 The source record dates the collection to 2021.
- 🔐 License: CC BY 3.0.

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
@article{antonelli2022medical,
title={The medical segmentation decathlon},
author={Antonelli, Michela and Reinke, Annika and Bakas, Spyridon and Farahani, Keyvan and Kopp-Schneider, Annette and Landman, Bennett A and Litjens, Geert and Menze, Bjoern and Ronneberger, Olaf and Summers, Ronald M and others},
journal={Nature Communications},
volume={13},
number={1},
pages={4128},
year={2022}
}
```

---
