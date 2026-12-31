### 🩺 PanSegData

**Study**: Zhang, et al. (2025). Large-scale multi-center CT and MRI segmentation of pancreas with deep learning.
Medical Image Analysis.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                               |
|-------------------------|---------------------------------------|
| **📛 Title**            | PanSegData                            |
| **🔗 Source**           | https://osf.io/kysnj/                 |
| **🩺 Target Organ**     | Gastrointestinal Tract (Pancreas)     |
| **📅 Last Accessed**    | December 18, 2026                     |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Pancreas)            |
| **📐 Image Size**       | ❓ Not specified in the source record |
| **📁 Data Format**      | ❓ Not specified in the source record |
| **👥 Demographics**     | ❓ Not specified in the source record |
| **🔄 Train/Test Split** | ❓ Not specified in the source record |

#### 📊 Dataset Composition

| Category                | Details                          |
|-------------------------|----------------------------------|
| **🖼️ Total Images**     | 767                              |
| **🏥 Imaging Modality** | Magnetic Resonance Imaging (MRI) |
| **🔐 License**          | GPL 3.0                          |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of pancreas.
- **Target Structures**: 1 label(s) in the source record (Pancreas).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for pancreas, built for segmentation research.
- 📅 The source record dates the collection to 2024.
- 🔐 License: GPL 3.0.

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
@article{PanSegData,
title = {Large-scale multi-center CT and MRI segmentation of pancreas with deep learning},
journal = {Medical Image Analysis},
author = {Zheyuan Zhang and Elif Keles and Gorkem Durak and Yavuz Taktak and Onkar Susladkar and Vandan Gorade and Debesh Jha and Asli C. Ormeci and Alpay Medetalibeyoglu and Lanhong Yao and Bin Wang and Ilkin Sevgi Isler and Linkai Peng and Hongyi Pan and Camila Lopes Vendrami and Amir Bourhani and Yury Velichko and Boqing Gong and Concetto Spampinato and Ayis Pyrros and Pallavi Tiwari and Derk C.F. Klatte and Megan Engels and Sanne Hoogenboom and Candice W. Bolan and Emil Agarunov and Nassier Harfouch and Chenchan Huang and Marco J. Bruno and Ivo Schoots and Rajesh N. Keswani and Frank H. Miller and Tamas Gonda and Cemal Yazici and Temel Tirkes and Baris Turkbey and Michael B. Wallace and Ulas Bagci},
volume = {99},
pages = {103382},
year = {2025}
}
```

---
