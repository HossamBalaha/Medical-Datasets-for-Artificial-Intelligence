### 🩺 PROMISE12

**Study**: Litjens, et al. (2014). Evaluation of prostate segmentation algorithms for MRI: the PROMISE12 challenge.
Medical image analysis.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                   |
|-------------------------|-------------------------------------------|
| **📛 Title**            | PROMISE12                                 |
| **🔗 Source**           | https://zenodo.org/records/8026660        |
| **🩺 Target Organ**     | Pelvic Region (Prostate, Bladder, Rectum) |
| **📅 Last Accessed**    | December 18, 2026                         |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Prostate)                |
| **📐 Image Size**       | ❓ Not specified in the source record     |
| **📁 Data Format**      | ❓ Not specified in the source record     |
| **👥 Demographics**     | ❓ Not specified in the source record     |
| **🔄 Train/Test Split** | ❓ Not specified in the source record     |

#### 📊 Dataset Composition

| Category                | Details                          |
|-------------------------|----------------------------------|
| **🖼️ Total Images**     | 50                               |
| **🏥 Imaging Modality** | Magnetic Resonance Imaging (MRI) |
| **🔐 License**          | CC BY-NC                         |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of prostate.
- **Target Structures**: 1 label(s) in the source record (Prostate).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for prostate, built for segmentation research.
- 📅 The source record dates the collection to 2023.
- 🔐 License: CC BY-NC.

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
@article{litjens2014evaluation,
title={Evaluation of prostate segmentation algorithms for MRI: the PROMISE12 challenge},
author={Litjens, Geert and Toth, Robert and Van De Ven, Wendy and Hoeks, Caroline and Kerkstra, Sjoerd and Van Ginneken, Bram and Vincent, Graham and Guillard, Gwenael and Birbeck, Neil and Zhang, Jindang and others},
journal={Medical image analysis},
volume={18},
number={2},
pages={359--373},
year={2014}
}
```

---
