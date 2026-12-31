### 🔬 ANHIR

**Study**: Borovec, et al. (2020). ANHIR: automatic non-rigid histological image registration challenge. IEEE
transactions on medical imaging.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                               |
|-------------------------|---------------------------------------|
| **📛 Title**            | ANHIR                                 |
| **🔗 Source**           | https://anhir.grand-challenge.org/    |
| **🧫 Target Organ**     | Cells (Cell, Tissue)                  |
| **📅 Last Accessed**    | December 31, 2026                     |
| **🎯 Supported Tasks**  | 🔁 Registration (Histological images) |
| **📐 Image Size**       | ❓ Not specified in the source record |
| **📁 Data Format**      | JPEG images                           |
| **👥 Demographics**     | ❓ Not specified in the source record |
| **🔄 Train/Test Split** | ❓ Not specified in the source record |

| Category                | Details                                                     |
|-------------------------|-------------------------------------------------------------|
| **🖼️ Total Images**     | 481 registration image pairs (222 training, 259 validation) |
| **🏥 Imaging Modality** | Histopathology                                              |
| **🔐 License**          | ❓ Not specified in the source record                       |

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2020.
- ✅ Carries diagnostic labels for cell, tissue classification.
- 🔐 License: ❓ Not specified in the source record.

#### ⚠️ Usage Considerations

| Aspect               | Recommendation                                                                                                                                                                      |
|----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Task Fit**         | Confirm the task's evaluation protocol against the publisher's definition before comparing results with published baselines.                                                        |
| **Split Discipline** | Follow the publisher's official train/validation/test split when one ships with the data; for challenge collections, keep the held-out set untouched for leaderboard comparability. |

#### 💡 Suggested Preprocessing Pipeline

1. **Preserve the Metadata**: Load the images with the publisher's reference reader and keep the original acquisition
   parameters and label definitions.
2. **Normalize per Modality**: Apply the modality's standard intensity scheme (windowing for CT, per-volume z-scoring
   for MRI, stain normalization for histology).
3. **Standardize the Inputs**: Resize to the model's working resolution while preserving aspect ratio, and keep the
   originals for final metric computation.
4. **Validate the Splits**: Check the class distribution inside every split before training; unexpected skew usually
   indicates a shuffled or corrupted partition.

#### 📚 Citation

```bibtex
@article{borovec2020anhir,
title={ANHIR: automatic non-rigid histological image registration challenge},
author={Borovec, Ji{\v{r}}{\'\i} and Kybic, Jan and Arganda-Carreras, Ignacio and Sorokin, Dmitry V and Bueno, Gloria and Khvostikov, Alexander V and Bakas, Spyridon and Eric, I and Chang, Chao and Heldmann, Stefan and others},
journal={IEEE transactions on medical imaging},
volume={39},
number={10},
pages={3042--3052},
year={2020},
publisher={IEEE}
}
```

---
