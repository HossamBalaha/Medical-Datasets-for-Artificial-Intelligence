### 👁️ BEH (Bangladesh Eye Hospital)

**Study**: Islam, et al. (2022). Deep Learning-Based Glaucoma Detection With Cropped Optic Cup and Disc and Blood Vessel
Segmentation. IEEE Access.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                                                                                |
|-------------------------|----------------------------------------------------------------------------------------------------------------------------------------|
| **📛 Title**            | BEH (Bangladesh Eye Hospital)                                                                                                          |
| **🔗 Source**           | https://github.com/mirtanvirislam/Deep-Learning-Based-Glaucoma-Detection-with-Cropped-Optic-Cup-and-Disc-and-Blood-Vessel-Segmentation |
| **👁️ Target Organ**     | Eye                                                                                                                                    |
| **📅 Last Accessed**    | December 31, 2026                                                                                                                      |
| **🎯 Supported Tasks**  | 🏷️ Binary Classification, ✂️ Segmentation (Optic disc and cup)                                                                         |
| **📐 Image Size**       | Variable (min 793 × 613 to max 3380 × 2600 pixels)                                                                                     |
| **📁 Data Format**      | JPEG images                                                                                                                            |
| **👥 Demographics**     | ❓ Not specified in the source record                                                                                                  |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                                                                                  |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 634 fundus images                     |
| **🏥 Imaging Modality** | Fundus photography                    |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of the recorded target structures.
- **Target Structures**: As defined in the source record

#### 🏷️ Classification Task Details

- **Task Type**: Classification of the recorded diagnostic classes.
- **Number of Classes**: Binary (glaucoma vs. normal)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2021.
- ✅ Carries voxel-level annotations for eye, assembled for segmentation research.
- 🔐 License: ❓ Not specified in the source record.

#### ⚠️ Usage Considerations

| Aspect                  | Recommendation                                                                                                                                                                      |
|-------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Sparse Foreground**   | A single target structure makes the mask sparse; track Dice alongside boundary or Hausdorff metrics, and consider boundary-weighted or topology-aware losses.                       |
| **Class Balance**       | The class frequencies are uneven; report per-class precision, recall, and F1 alongside the overall accuracy, and consider class weighting or resampling.                            |
| **External Validation** | A single-center or single-scanner collection transfers poorly; validate any trained model on an external cohort before drawing clinical conclusions.                                |
| **Split Discipline**    | Follow the publisher's official train/validation/test split when one ships with the data; for challenge collections, keep the held-out set untouched for leaderboard comparability. |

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
@ARTICLE{9664528,
author={Islam, Mir Tanvir and Mashfu, Shafin T. and Faisal, Abrar and Siam, Sadman Chowdhury and Naheen, Intisar Tahmid and Khan, Riasat},
journal={IEEE Access},
title={Deep Learning-Based Glaucoma Detection With Cropped Optic Cup and Disc and Blood Vessel Segmentation},
year={2022},
volume={10},
number={},
pages={2828-2841},
keywords={Optical imaging;Retina;Image segmentation;Adaptive optics;Feature extraction;Optical sensors;Blood vessels;EfficientNet;fundus image;glaucoma;image classification;image segmentation;MobileNet;U-net},
doi={10.1109/ACCESS.2021.3139160}}
```

---
