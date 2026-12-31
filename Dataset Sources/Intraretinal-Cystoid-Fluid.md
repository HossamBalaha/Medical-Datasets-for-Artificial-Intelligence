### 👁️ Intraretinal Cystoid Fluid

**Study**: Ahmed, et al. (2022). Deep learning based automated detection of intraretinal cystoid fluid. International
Journal of Imaging Systems and Technology.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                 |
|-------------------------|-----------------------------------------|
| **📛 Title**            | Intraretinal Cystoid Fluid              |
| **🔗 Source**           | https://doi.org/10.1002/ima.22662       |
| **👁️ Target Organ**     | Eye (Retina / Fundus)                   |
| **📅 Last Accessed**    | December 18, 2026                       |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Cystoid Macular Edema) |
| **📐 Image Size**       | ❓ Not specified in the source record   |
| **📁 Data Format**      | ❓ Not specified in the source record   |
| **👥 Demographics**     | ❓ Not specified in the source record   |
| **🔄 Train/Test Split** | ❓ Not specified in the source record   |

#### 📊 Dataset Composition

| Category                | Details                            |
|-------------------------|------------------------------------|
| **🖼️ Total Images**     | 1460                               |
| **🏥 Imaging Modality** | Optical Coherence Tomography (OCT) |
| **🔐 License**          | CC BY-NC-SA 4.0                    |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of cystoid macular edema.
- **Target Structures**: 1 label(s) in the source record (Cystoid Macular Edema).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for cystoid macular edema, built for segmentation research.
- 📅 The source record dates the collection to 2021.
- 🔐 License: CC BY-NC-SA 4.0.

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
@article{ahmed2022deep,
title={Deep learning based automated detection of intraretinal cystoid fluid},
author={Ahmed, Zeeshan and Panhwar, Shahbaz Qamar and Baqai, Attiya and Umrani, Fahim Aziz and Ahmed, Munawar and Khan, Arbaaz},
journal={International Journal of Imaging Systems and Technology},
volume={32},
number={3},
pages={902--917},
year={2022}
}
```

---
