### 🧠 Multi-Source Combined Brain Tumor MRI Dataset

**Study**: Hasan, M. (2026). Multi-Source Combined Brain Tumor MRI Dataset. Kaggle.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                                        |
|-------------------------|------------------------------------------------------------------------------------------------|
| **📛 Title**            | Multi-Source Combined Brain Tumor MRI Dataset                                                  |
| **🔗 Source**           | https://www.kaggle.com/datasets/mahamodullearner/multi-source-combined-brain-tumor-mri-dataset |
| **🧠 Target Organ**     | Brain                                                                                          |
| **📅 Last Accessed**    | November 23, 2026                                                                              |
| **🎯 Supported Tasks**  | 🏷️ Multiclass Classification                                                                   |
| **📐 Image Size**       | 512 × 512 pixels (standardized with aspect-ratio-preserving padding)                           |
| **📁 Data Format**      | JPEG (.jpg) + CSV metadata                                                                     |
| **👥 Demographics**     | ❌ Not included                                                                                |
| **🔄 Train/Test Split** | ✅ Yes (27,968 Train / 4,000 Test, balanced test set)                                          |

#### 📊 Dataset Composition

| Category                | Details                                             |
|-------------------------|-----------------------------------------------------|
| **🖼️ Total Images**     | 31,968 brain MRI images                             |
| **🏥 Imaging Modality** | Magnetic Resonance Imaging (MRI)                    |
| **📦 Total Size**       | ~3.39 GB                                            |
| **🏥 Source**           | Aggregated and deduplicated from 10 public datasets |

#### 🏷️ Classification Task Details

- **Task Type**: Multiclass classification of brain tumors
- **Number of Classes**: 4️⃣
    - 🧠 Glioma (9,354 total: 8,354 train / 1,000 test)
    - 🧠 Meningioma (7,690 total: 6,690 train / 1,000 test)
    - 🧠 Pituitary tumor (7,980 total: 6,980 train / 1,000 test)
    - ✅ No Tumor (6,944 total: 5,944 train / 1,000 test)

#### 💡 Usage Notes

- ✅ **Rigorously Deduplicated**: Multi-stage deduplication using SHA-256, canonical pixel hashing, pHash, dHash, and
  SSIM to remove near-duplicates.
- ✅ **Balanced Test Set**: Exactly 1,000 images per class in the test set for unbiased evaluation.
- ✅ **Standardized Preprocessing**: Converted to grayscale, resized to 512×512, and normalized using robust 1st–99th
  percentile intensity normalization.
- 📚 Required to cite the original Kaggle repository and acknowledge the 10 source datasets.
- 🔐 Distributed under CC BY-NC-SA 4.0; verify source dataset licenses for commercial use.

#### ⚠️ Usage Considerations

| Aspect                     | Recommendation                                                                                           |
|----------------------------|----------------------------------------------------------------------------------------------------------|
| **🔍 Train Imbalance**     | Training set is imbalanced; apply class-weighted loss or focal loss during training.                     |
| **🧪 Evaluation Protocol** | The test set is balanced; report macro-averaged metrics to reflect true performance across all classes.  |
| **🔐 Licensing**           | Compilation includes 10 third-party sources; ensure compliance with the most restrictive source license. |

#### 💡 Suggested Preprocessing Pipeline

1. **Load metadata**: Parse the provided CSV manifest to access file paths, labels, and split assignments.
2. **Standardize input**: The dataset is already resized to 512×512; resize further if your model requires smaller
   inputs (e.g., 224×224).
3. **Intensity normalization**: The dataset uses 1st–99th percentile normalization; verify compatibility with your
   model's expected input range (e.g., scale to [0, 1]).
4. **Augmentation **(training only): Incorporate rotation, flipping, and mild intensity jittering.
5. **Stratified evaluation**: Report per-class precision, recall, F1-score, and a confusion matrix to assess diagnostic
   performance.

#### 📚 Citation

If you use this dataset, please cite:

```bibtex
@dataset{hasan2026multisource,
    author = {Hasan, Mahamodul},
    title = {Multi-Source Combined Brain Tumor MRI Dataset},
    year = {2026},
    publisher = {Kaggle},
    url = {https://www.kaggle.com/datasets/mahamodullearner/multi-source-combined-brain-tumor-mri-dataset}
}
```

---
