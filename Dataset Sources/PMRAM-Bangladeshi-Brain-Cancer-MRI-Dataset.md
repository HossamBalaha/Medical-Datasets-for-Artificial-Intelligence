### 🧠 PMRAM: Bangladeshi Brain Cancer - MRI Dataset

**Study**: Mannan, P. M. S., Chowdhury, M., Rahman, R., Tamim, A. U., & Rahman, M. M. (2024). PMRAM: Bangladeshi Brain
Cancer - MRI Dataset. Mendeley Data, V1.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                           |
|-------------------------|-------------------------------------------------------------------|
| **📛 Title**            | PMRAM: Bangladeshi Brain Cancer - MRI Dataset                     |
| **🔗 Source**           | https://data.mendeley.com/datasets/m7w55sw88b/1                   |
| **🧠 Target Organ**     | Brain                                                             |
| **📅 Last Accessed**    | November 23, 2026                                                 |
| **🎯 Supported Tasks**  | 🏷️ Multiclass Classification                                      |
| **📐 Image Size**       | 512 × 512 pixels (standardized)                                   |
| **📁 Data Format**      | JPEG (.jpg)                                                       |
| **👥 Demographics**     | ❌ Not included (collected from multiple hospitals in Bangladesh) |
| **🔄 Train/Test Split** | ❌ Not provided (user-defined partitioning recommended)           |

#### 📊 Dataset Composition

| Category                | Details                                                                  |
|-------------------------|--------------------------------------------------------------------------|
| **🖼️ Total Images**     | 6,000 images (1,600 raw + 4,400 augmented)                               |
| **🏥 Imaging Modality** | Magnetic Resonance Imaging (MRI)                                         |
| **📦 Total Size**       | ~155 MB (compressed)                                                     |
| **🏥 Source**           | Ibn Sina Medical College, Dhaka Medical College, Cumilla Medical College |

#### 🏷️ Classification Task Details

- **Task Type**: Multiclass classification of brain tumors
- **Number of Classes**: 4️⃣ (1,500 augmented images per class)
    - 🧠 Glioma
    - 🧠 Meningioma
    - 🧠 Pituitary tumor
    - ✅ No Tumor

#### 💡 Usage Notes

- ✅ Specifically curated to represent the Bangladeshi demographic, adding geographic diversity to brain MRI datasets.
- ✅ Includes both raw data and a pre-augmented subset (rotation ±45°, shift ±20%, shear ±20%, zoom ±20%, horizontal
  flip).
- 📚 Required to cite the original Mendeley Data repository when using this dataset.
- 🔐 Distributed under CC BY 4.0; attribution required.

#### ⚠️ Usage Considerations

| Aspect                      | Recommendation                                                                                                        |
|-----------------------------|-----------------------------------------------------------------------------------------------------------------------|
| **🔍 Augmentation Leakage** | If using the augmented subset, ensure augmented versions of the same image do not appear in both train and test sets. |
| **📐 Resolution**           | Images are standardized to 512×512; resize to model-specific dimensions if needed.                                    |
| **🧪 Class Balance**        | The augmented dataset is perfectly balanced; the raw dataset may require verification.                                |

#### 💡 Suggested Preprocessing Pipeline

1. **Select subset**: Choose between raw or augmented data based on your augmentation strategy.
2. **Standardize input**: Resize to fixed dimensions (e.g., 224×224) and convert to grayscale or RGB as required.
3. **Intensity normalization**: Scale pixel values to [0, 1] or standardize using dataset-wide statistics.
4. **Stratified splitting**: Partition data to maintain class balance across train/validation/test sets.
5. **Evaluation metrics**: Report macro-averaged precision, recall, and F1-score to ensure fair evaluation across all
   four classes.

#### 📚 Citation

If you use this dataset, please cite:

```bibtex
@dataset{mannan2024pmram,
    author = {Mannan, Prottoy Md Shahriar and Chowdhury, Mahtab and Rahman, Redwan and Tamim, Azim Ullah and Rahman, Md Mizanur},
    title = {PMRAM: Bangladeshi Brain Cancer - MRI Dataset},
    year = {2024},
    publisher = {Mendeley Data},
    version = {1},
    doi = {10.17632/m7w55sw88b.1},
    url = {https://data.mendeley.com/datasets/m7w55sw88b/1}
}
```

---
