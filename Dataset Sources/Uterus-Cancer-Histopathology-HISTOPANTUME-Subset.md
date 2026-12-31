### 🩸 Uterus Cancer Histopathology (HISTOPANTUME Subset)

**Study**: Zamanitajeddin, N., Jahanifar, M., Siraj, F., & Rajpoot, N. (2024). HISTOPANTUME: Histological Pan-cancer Tumor Image Dataset. Zenodo.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                           |
|-------------------------|------------------------------------------------------------------------------------|
| **📛 Title**            | Uterus Cancer Histopathology (HISTOPANTUME Subset)                                  |
| **🔗 Source**           | https://www.kaggle.com/datasets/samihamuntahamahin/uterus-cancer                    |
| **🤰 Target Organ**     | Uterus                                                                              |
| **📅 Last Accessed**   | December 18, 2026                                                                   |
| **🎯 Supported Tasks**  | 🏷️ Binary Classification (Tumor vs Non-Tumor)                                       |
| **📐 Image Size**       | 224 × 224 pixels                                                                   |
| **📁 Data Format**      | JPEG (.jpg)                                                                        |
| **👥 Demographics**     | ❓ Not specified in the source record                                                |
| **🔄 Train/Test Split** | ❌ Not provided (class folders only)                                                 |

#### 📊 Dataset Composition

| Category                | Details                                                      |
|-------------------------|--------------------------------------------------------------|
| **🖼️ Total Images**    | 6,334 histopathological image patches                        |
| **🏥 Imaging Modality** | Histopathology (TCGA-derived image patches)                  |
| **📦 Total Size**       | ~135 MB                                                       |
| **🏥 Source**           | Curated subset of the HISTOPANTUME pan-cancer dataset (TCGA)  |

#### 🏷️ Classification Task Details

- **Task Type**: Binary histopathological tumor detection
- **Number of Classes**: 2️⃣
    - 🔴 **Tumor**: 3,000 images
    - ✅ **Non-Tumor**: 3,334 images

#### 💡 Usage Notes

- ✅ A curated subset of HISTOPANTUME (Histological Pan-cancer Tumor Image dataset), focusing exclusively on the uterus cancer domain and sampled from throughout the original class folders rather than as a contiguous block.
- ✅ Intended for binary tumor detection, transfer learning, self-supervised and semi-supervised learning, domain generalization, uncertainty estimation, and explainable AI (Grad-CAM) experiments.
- ⚠️ This is a subset, not an independent dataset: the publisher requires citing the original HISTOPANTUME dataset and its associated publication.
- 🔐 License: CC0: Public Domain.

#### ⚠️ Usage Considerations

| Aspect                     | Recommendation                                                                                                                                                       |
|----------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Subset Provenance**      | The images were sampled from the middle to the end of the source class folders; verify your split does not overlap with any HISTOPANTUME-derived split you reuse. |
| **No Patient Split**       | The subset ships class folders only, with no patient identifiers; images from the same TCGA slide can straddle a naive split, so state the split policy in any publication. |
| **Patch-Level Labels**     | Labels are patch-level; do not infer slide- or patient-level diagnoses from single patches.                                                                       |

#### 💡 Suggested Preprocessing Pipeline

1. **Directory Parsing**: Load the `tumour` and `non-tumour` folders and encode the labels (0 = Non-Tumor, 1 = Tumor).
2. **Standardize Input**: The patches already share a fixed 224 × 224 resolution; convert to 3-channel RGB tensors and normalize with ImageNet statistics when using pretrained backbones.
3. **Stain Augmentation**: Apply H&E stain jitter to simulate laboratory staining variation.
4. **Cite the Original**: Credit HISTOPANTUME and its benchmark publication rather than the subset alone.

#### 📚 Citation

```bibtex
@dataset{zamanitajeddin2024histopantume,
  author = {Zamanitajeddin, N. and Jahanifar, M. and Siraj, F. and Rajpoot, N.},
  title = {HISTOPANTUME: Histological Pan-cancer Tumor Image Dataset (Version 0.1)},
  year = {2024},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.14555794},
  url = {https://doi.org/10.5281/zenodo.14555794}
}
```

The associated benchmark publication is "Benchmarking Domain Generalization Algorithms in Computational Pathology" (arXiv:2409.17063).

---
