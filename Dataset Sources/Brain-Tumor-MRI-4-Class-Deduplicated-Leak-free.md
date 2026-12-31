### 🧠 Brain Tumor MRI 4-Class: Deduplicated, Leak-free

**Study**: Khan, M. A. (2026). Brain Tumor MRI 4-Class: Deduplicated, Leak-free. Kaggle.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                   |
|-------------------------|---------------------------------------------------------------------------|
| **📛 Title**            | Brain Tumor MRI 4-Class: Deduplicated, Leak-free                          |
| **🔗 Source**           | https://www.kaggle.com/datasets/arifkhan118/unique-brain-tumor-mri-4class |
| **🧠 Target Organ**     | Brain                                                                     |
| **📅 Last Accessed**    | November 23, 2026                                                         |
| **🎯 Supported Tasks**  | 🏷️ Multiclass Classification                                              |
| **📐 Image Size**       | Variable (standardized during preprocessing)                              |
| **📁 Data Format**      | JPEG (.jpg) + CSV metadata                                                |
| **👥 Demographics**     | ❌ Not included                                                           |
| **🔄 Train/Test Split** | ✅ Yes (70/15/15 stratified group k-fold, leakage-free)                   |

#### 📊 Dataset Composition

| Category                | Details                                                          |
|-------------------------|------------------------------------------------------------------|
| **🖼️ Total Images**     | 6,178 brain MRI slices                                           |
| **🏥 Imaging Modality** | Magnetic Resonance Imaging (MRI)                                 |
| **📦 Total Size**       | ~110.17 MB                                                       |
| **🏥 Source**           | Merged from 6 public datasets (e.g., Nickparvar, BRISC, BDNeuro) |

#### 🏷️ Classification Task Details

- **Task Type**: Multiclass classification of brain tumors
- **Number of Classes**: 4️⃣
    - 🧠 Glioma
    - 🧠 Meningioma
    - 🧠 Pituitary tumor
    - ✅ No Tumor

#### 💡 Usage Notes

- ✅ **Rigorously Deduplicated**: Removed 2,651 near-duplicates using 64-bit perceptual hash (pHash) with Hamming
  distance ≤ 4.
- ✅ **Leakage-Free Splits**: Images within Hamming distance 8 are guaranteed to stay in the same split, preventing
  patient-level data leakage.
- ✅ **Independent Test Set**: Includes 369 test images that are completely independent of the popular "Brain Tumor MRI
  Dataset (Nickparvar)" and "BRISC 2025" datasets.
- 📚 Required to cite the original Kaggle repository and acknowledge the source datasets.
- 🔐 Distributed under CC BY 4.0; attribution required.

#### ⚠️ Usage Considerations

| Aspect                     | Recommendation                                                                                                                                    |
|----------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------|
| **🔍 Class Imbalance**     | "No Tumor" class is ~15% (deduplication removed many copies); use macro-F1 or class-weighted loss.                                                |
| **🧪 Evaluation Protocol** | For models trained on external datasets (e.g., Nickparvar), evaluate ONLY on the `independent_of_btmd_brisc = True` test subset to avoid leakage. |
| **📐 Resolution**          | Verify image dimensions; resize to model-specific requirements (e.g., 224×224).                                                                   |

#### 💡 Suggested Preprocessing Pipeline

1. **Load metadata**: Parse `metadata.csv` to access file paths, labels, splits, and independence flags.
2. **Filter for independence **(optional): If evaluating a model trained on Nickparvar/BRISC, filter the test set to
   `independent_of_btmd_brisc == True`.
3. **Standardize input**: Resize images to fixed dimensions and convert to grayscale or RGB.
4. **Intensity normalization**: Scale pixel values to [0, 1] or standardize using dataset-wide statistics.
5. **Stratified evaluation**: Report per-class precision, recall, and macro-F1-score to account for class imbalance.

#### 📚 Citation

If you use this dataset, please cite:

```bibtex
@dataset{khan2026braintumor4class,
    author = {Khan, Md. Arif},
    title = {Brain Tumor MRI 4-Class: Deduplicated, Leak-free},
    year = {2026},
    publisher = {Kaggle},
    url = {https://www.kaggle.com/datasets/arifkhan118/unique-brain-tumor-mri-4class}
}
```

---
