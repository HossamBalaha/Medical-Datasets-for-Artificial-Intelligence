### ❤️ HVSMR

**Study**: Pace, et al. (2024). HVSMR-2.0: A 3D cardiovascular MR dataset for whole-heart segmentation in congenital
heart disease. Scientific Data.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                               |
|-------------------------|-------------------------------------------------------|
| **📛 Title**            | HVSMR                                                 |
| **🔗 Source**           | https://segchd.csail.mit.edu/data.html                |
| **❤️ Target Organ**     | Cardiovascular System (Heart)                         |
| **📅 Last Accessed**    | December 18, 2026                                     |
| **🎯 Supported Tasks**  | ✂️ Segmentation (blood pool / ventricular myocardium) |
| **📐 Image Size**       | ❓ Not specified in the source record                 |
| **📁 Data Format**      | ❓ Not specified in the source record                 |
| **👥 Demographics**     | ❓ Not specified in the source record                 |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                 |

#### 📊 Dataset Composition

| Category                | Details                          |
|-------------------------|----------------------------------|
| **🖼️ Total Images**     | 60                               |
| **🏥 Imaging Modality** | Magnetic Resonance Imaging (MRI) |
| **🔐 License**          | CC BY 4.0                        |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of blood pool, ventricular myocardium.
- **Target Structures**: 2 label(s) in the source record (blood pool, ventricular myocardium).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for blood pool, ventricular myocardium, built for segmentation research.
- 📅 The source record dates the collection to 2016.
- 🔐 License: CC BY 4.0.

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
@article{pace2024hvsmr,
title={HVSMR-2.0: A 3D cardiovascular MR dataset for whole-heart segmentation in congenital heart disease},
author={Pace, Danielle F and Contreras, Hannah TM and Romanowicz, Jennifer and Ghelani, Shruti and Rahaman, Imon and Zhang, Yue and Gao, Patricia and Jubair, Mohammad Imrul and Yeh, Tom and Golland, Polina and others},
journal={Scientific Data},
volume={11},
number={1},
pages={721},
year={2024},
publisher={Nature Publishing Group UK London}
}
```

---
