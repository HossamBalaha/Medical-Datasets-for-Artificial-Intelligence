### 🚽 Urinary Bladder Histopathology Dataset

**Study**: UCI Machine Learning (2026). Urinary Bladder Histopathology Dataset. Kaggle.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                                   |
|-------------------------|-------------------------------------------------------------------------------------------|
| **📛 Title**            | Urinary Bladder Histopathology Dataset                                                    |
| **🔗 Source**           | https://www.kaggle.com/datasets/ucimachinelearning/urinary-bladder-histopathology-dataset |
| **🚽 Target Organ**     | Urinary Bladder                                                                           |
| **📅 Last Accessed**    | December 18, 2026                                                                         |
| **🎯 Supported Tasks**  | 🏷️ Binary Classification (Healthy vs Urothelial Cell Carcinoma)                           |
| **📐 Image Size**       | 224 × 224 pixels                                                                          |
| **📁 Data Format**      | PNG (.png)                                                                                |
| **👥 Demographics**     | ❌ Not included                                                                           |
| **🔄 Train/Test Split** | ❌ Not provided (class folders only)                                                      |

#### 📊 Dataset Composition

| Category                | Details                                                           |
|-------------------------|-------------------------------------------------------------------|
| **🖼️ Total Images**     | 3,045 H&E-stained histopathology images                           |
| **🏥 Imaging Modality** | Histopathology (H&E stained, 20× magnification, light microscope) |
| **📦 Total Size**       | ~894 MB                                                           |
| **🏥 Source**           | Published through the UCI Machine Learning account on Kaggle      |

#### 🏷️ Classification Task Details

- **Task Type**: Binary lesion classification at the image level
- **Number of Classes**: 2️⃣
    - ✅ **Healthy**: 1,435 images (normal urinary bladder tissue)
    - 🔴 **Urothelial Cell Carcinoma (UCC)**: 1,610 images (bladder cancer tissue)

#### 💡 Usage Notes

- ✅ A publicly available digital pathology dataset for developing and evaluating machine and deep learning approaches to
  urinary bladder lesion classification.
- ✅ Images were captured from tissue regions with a digital camera mounted on a light microscope at 20× magnification,
  each at a fixed 224 × 224 pixel resolution in PNG format.
- ✅ Every image was manually examined and classified by a pathologist at the image level — more detailed annotations
  than conventional slide-level datasets.
- 🔐 License: CC0: Public Domain.

#### ⚠️ Usage Considerations

| Aspect                        | Recommendation                                                                                                                                                                                                                                                                           |
|-------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **🔍 Near-Balanced Classes**  | Healthy (1,435) and UCC (1,610) are close to even, so accuracy is still meaningful; nevertheless report balanced accuracy and the confusion matrix for clinical credibility.                                                                                                             |
| **🧪 No Patient-Level Split** | The dataset ships class folders only, with no train/test split or patient identifiers. Images from the same slide or patient may straddle a naive split, inflating performance. Build a patient-aware or slide-aware split when possible, and state the split policy in any publication. |
| **📐 Fixed Small Tiles**      | Every image is a fixed 224 × 224 pixel field, so no tiling pipeline is needed — but spatial context beyond the field is absent, and diagnoses that depend on tissue architecture at low magnification are not supported.                                                                 |
| **🔬 Single Magnification**   | Only 20× magnification is provided; models trained here may not generalize to 40× or whole-slide imaging pipelines without augmentation or re-staining simulation.                                                                                                                       |

#### 💡 Suggested Preprocessing Pipeline

1. **Directory Parsing**: Load the `Healthy` and `UCC` folders under `bladder_histopathology_data` and encode the labels
   (0 = Healthy, 1 = UCC).
2. **Standardize Input**: The images already share a fixed 224 × 224 resolution; convert to 3-channel RGB tensors and
   normalize with ImageNet statistics when using pretrained backbones.
3. **Stain Augmentation**: Apply stain jitter (e.g., Hematoxylin-Eosin perturbations) to simulate variation in H&E
   staining protocols across laboratories.
4. **Geometric Augmentation**: Use random rotations and flips, which are valid for microscopy fields that carry no
   canonical orientation.
5. **Split Design**: Hold out a patient-aware or slide-aware test set before any augmentation, and report the split
   policy alongside the metrics.

#### 📚 Citation

The publisher's page provides no formal citation entry. If you use this dataset, please credit the dataset by its Kaggle
page URL: https://www.kaggle.com/datasets/ucimachinelearning/urinary-bladder-histopathology-dataset

---
