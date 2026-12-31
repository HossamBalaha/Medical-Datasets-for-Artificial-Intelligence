### 🩺 NCI-ISBI

**Study**: Bloch, et al. (2015). NCI-ISBI 2013 Challenge: Automated Segmentation of Prostate Structures. The Cancer
Imaging Archive.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                       |
|-------------------------|-----------------------------------------------|
| **📛 Title**            | NCI-ISBI                                      |
| **🔗 Source**           | https://doi.org/10.7937/K9/TCIA.2015.zF0vlOPv |
| **🩺 Target Organ**     | Pelvic Region (Prostate, Bladder, Rectum)     |
| **📅 Last Accessed**    | December 18, 2026                             |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Prostate)                    |
| **📐 Image Size**       | ❓ Not specified in the source record         |
| **📁 Data Format**      | ❓ Not specified in the source record         |
| **👥 Demographics**     | ❓ Not specified in the source record         |
| **🔄 Train/Test Split** | ❓ Not specified in the source record         |

#### 📊 Dataset Composition

| Category                | Details                          |
|-------------------------|----------------------------------|
| **🖼️ Total Images**     | 30                               |
| **🏥 Imaging Modality** | Magnetic Resonance Imaging (MRI) |
| **🔐 License**          | CC BY 3.0                        |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of prostate.
- **Target Structures**: 1 label(s) in the source record (Prostate).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for prostate, built for segmentation research.
- 📅 The source record dates the collection to 2015.
- 🔐 License: CC BY 3.0.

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
@article{bloch2015nci,
title={NCI-ISBI 2013 Challenge: Automated Segmentation of Prostate Structures},
author={Bloch, Nathan and Madabhushi, Anant and Huisman, Henkjan and Freymann, John and Kirby, Justin and Grauer, Michael and Enquobahrie, Andinet and Jaffe, Carl and Clarke, Laurence and Farahani, Keyvan},
journal={The Cancer Imaging Archive},
year={2015}
}
```

---
