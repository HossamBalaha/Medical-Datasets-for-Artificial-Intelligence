### 🫀 HCC-TACE-Seg

**Study**: Morshid, et al. (2019). A Machine Learning Model to Predict Hepatocellular Carcinoma Response to
Transcatheter Arterial Chemoembolization. Radiology: Artificial Intelligence.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                |
|-------------------------|----------------------------------------|
| **📛 Title**            | HCC-TACE-Seg                           |
| **🔗 Source**           | https://doi.org/10.7937/TCIA.5FNA-0924 |
| **🩺 Target Organ**     | Digestive System (Liver)               |
| **📅 Last Accessed**    | December 18, 2026                      |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Tumor)                |
| **📐 Image Size**       | ❓ Not specified in the source record  |
| **📁 Data Format**      | ❓ Not specified in the source record  |
| **👥 Demographics**     | ❓ Not specified in the source record  |
| **🔄 Train/Test Split** | ❓ Not specified in the source record  |

#### 📊 Dataset Composition

| Category                | Details                  |
|-------------------------|--------------------------|
| **🖼️ Total Images**     | 74                       |
| **🏥 Imaging Modality** | Computed Tomography (CT) |
| **🔐 License**          | CC BY 4.0                |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of tumor.
- **Target Structures**: 1 label(s) in the source record (Tumor).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for tumor, built for segmentation research.
- 📅 The source record dates the collection to 2022.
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
@article{HCC-TACE,
title={A Machine Learning Model to Predict Hepatocellular Carcinoma Response to Transcatheter Arterial Chemoembolization},
author={Morshid, Ahmed and Elsayes, Khaled M. and Khalaf, Ahmed M. and Elmohr, Mohamed M. and Yu, Jian and Kaseb, Ahmed O. and Hassan, Mohamed and Mahvash, Armeen and Wang, Zeshan and Hazle, John D. and Fuentes, David},
journal={Radiology: Artificial Intelligence},
volume={1},
number={5},
pages={e180021},
year={2019}
}
```

---
