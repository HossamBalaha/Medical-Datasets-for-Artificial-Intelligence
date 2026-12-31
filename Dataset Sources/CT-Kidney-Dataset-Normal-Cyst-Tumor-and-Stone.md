### 🫘 CT Kidney Dataset: Normal, Cyst, Tumor, and Stone

**Study**: Islam, M. N., Hasan, M., Hossain, M., et al. (2022). Vision transformer and explainable transfer learning
models for auto detection of kidney cyst, stone and tumor from CT-radiography. *Scientific Reports*, 12(1), 1-4.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                                  |
|-------------------------|------------------------------------------------------------------------------------------|
| **📛 Title**            | CT KIDNEY DATASET: Normal-Cyst-Tumor and Stone                                           |
| **🔗 Source**           | https://www.kaggle.com/datasets/nazmul0087/ct-kidney-dataset-normal-cyst-tumor-and-stone |
| **🫘 Target Organ**     | Kidney                                                                                   |
| **📅 Last Accessed**    | November 23, 2026                                                                        |
| **🎯 Supported Tasks**  | 🏷️ Multiclass Classification                                                             |
| **📐 Image Size**       | Variable (extracted from DICOM regions of interest)                                      |
| **📁 Data Format**      | JPEG (.jpg) + CSV metadata                                                               |
| **👥 Demographics**     | ❌ Not included (de-identified)                                                          |
| **🔄 Train/Test Split** | ❌ Not provided (user-defined partitioning recommended)                                  |

#### 📊 Dataset Composition

| Category                | Details                                           |
|-------------------------|---------------------------------------------------|
| **🖼️ Total Images**     | 12,446 unique CT slices                           |
| **🏥 Imaging Modality** | Computed Tomography (CT)                          |
| **📦 Total Size**       | ~1.66 GB                                          |
| **🏥 Source**           | PACS from multiple hospitals in Dhaka, Bangladesh |

#### 🏷️ Classification Task Details

- **Task Type**: Multiclass classification of kidney conditions
- **Number of Classes**: 4️⃣
    - ✅ Normal (5,077 images)
    - 💧 Cyst (3,709 images)
    - 🪨 Stone (1,377 images)
    - 🟠 Tumor (2,283 images)

#### 💡 Usage Notes

- ✅ Derived from real-world clinical PACS data, including both contrast and non-contrast studies.
- ✅ Regions of interest (ROI) were carefully extracted and verified by a radiologist and medical technologist.
- ✅ Converted from DICOM to lossless JPG to facilitate easier integration with standard deep learning pipelines.
- 📚 Required to cite the original *Scientific Reports* publication when using this dataset.
- 🔐 Distributed under CC BY 4.0; attribution required.

#### ⚠️ Usage Considerations

| Aspect                      | Recommendation                                                                                                |
|-----------------------------|---------------------------------------------------------------------------------------------------------------|
| **🔍 Class Imbalance**      | "Normal" and "Cyst" classes dominate; apply class-weighted loss or stratified sampling.                       |
| **📐 Resolution Variance**  | ROIs vary in size; standardize dimensions prior to training.                                                  |
| **🧪 Clinical Translation** | Model should be evaluated on its ability to distinguish between benign (cyst) and malignant (tumor) findings. |

#### 💡 Suggested Preprocessing Pipeline

1. **Load directory structure**: Utilize framework-native utilities to ingest the class-labeled subfolders.
2. **Standardize input format**: Resize all images to a consistent resolution (e.g., 224×224 or 512×512).
3. **Apply intensity normalization**: Scale pixel values to [0, 1] or standardize using dataset-wide mean and standard
   deviation.
4. **Augmentation **(training only): Incorporate rotation, flipping, and intensity jittering to improve model
   generalization.
5. **Stratified evaluation**: Report per-class precision, recall, F1-score, and a confusion matrix to assess diagnostic
   performance across all four conditions.

#### 📚 Citation

If you use this dataset, please cite:

```bibtex
@article{islam2022vision,
    title = {Vision transformer and explainable transfer learning models for auto detection of kidney cyst, stone and tumor from CT-radiography},
    author = {Islam, MD Nazmul and Hasan, Mehedi and Hossain, Md and Alam, Md and Rabiul, G and Uddin, MZ and Soylu, A},
    journal = {Scientific Reports},
    volume = {12},
    number = {1},
    pages = {1--14},
    year = {2022},
    publisher = {Nature Publishing Group UK London}
}
```

---
