### ❤️ CAMUS

**Study**: Leclerc, et al. (2019). Deep learning for segmentation using an open large-scale dataset in 2D
echocardiography. IEEE transactions on medical imaging.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                           |
|-------------------------|-----------------------------------------------------------------------------------|
| **📛 Title**            | CAMUS                                                                             |
| **🔗 Source**           | https://www.creatis.insa-lyon.fr/Challenge/camus/index.html                       |
| **❤️ Target Organ**     | Cardiovascular System (Heart)                                                     |
| **📅 Last Accessed**    | December 18, 2026                                                                 |
| **🎯 Supported Tasks**  | ✂️ Segmentation (left ventricle / myocardium / left atrium; LV / Myocardium / RV) |
| **📐 Image Size**       | ❓ Not specified in the source record                                             |
| **📁 Data Format**      | ❓ Not specified in the source record                                             |
| **👥 Demographics**     | ❓ Not specified in the source record                                             |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                             |

#### 📊 Dataset Composition

| Category                | Details                                                         |
|-------------------------|-----------------------------------------------------------------|
| **🖼️ Total Images**     | 1000 and 500 (the source list records these across its entries) |
| **🏥 Imaging Modality** | Medical Ultrasound Imaging                                      |
| **🔐 License**          | ❓ Not specified in the source record                           |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of left ventricle, myocardium, left atrium; lv, myocardium, rv.
- **Target Structures**: 3 label(s) in the source record (left ventricle, myocardium, left atrium; LV, Myocardium, RV).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for left ventricle, myocardium, left atrium; lv, myocardium, rv, built for
  segmentation research.
- 📅 The source record dates the collection to 2019.
- 🔐 License: ❓ Not specified in the source record.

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
@article{leclerc2019deep,
title={Deep learning for segmentation using an open large-scale dataset in 2D echocardiography},
author={Leclerc, Sarah and Smistad, Erik and Pedrosa, Joao and {\O}stvik, Andreas and Cervenansky, Frederic and Espinosa, Florian and Espeland, Torvald and Berg, Erik Andreas Rye and Jodoin, Pierre-Marc and Grenier, Thomas and others},
journal={IEEE transactions on medical imaging},
volume={38},
number={9},
pages={2198--2210},
year={2019},
publisher={IEEE}
}
```

---
