### 🧠 MCND: Multi-Class Brain MRI Scans (AD, BT, MS)

**Study**: Fatahi, A., Zamani, H., & Nadimi-Shahraki, M. H. (2026). A Deep Multiscale Neural Network for Accurate
Neurological Disorder Detection from MRI Scans and Real-Time Web Deployment. arXiv preprint arXiv:2606.29106.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                            |
|-------------------------|------------------------------------------------------------------------------------|
| **📛 Title**            | MCND dataset - Multi-Class Brain MRI Scans                                         |
| **🔗 Source**           | https://www.kaggle.com/datasets/alifatahi/mcnd-dataset-multi-class-brain-mri-scans |
| **🧠 Target Organ**     | Brain                                                                              |
| **📅 Last Accessed**    | November 23, 2026                                                                  |
| **🎯 Supported Tasks**  | 🏷️ Multiclass Classification                                                       |
| **📐 Image Size**       | Variable (cropped and standardized during preprocessing)                           |
| **📁 Data Format**      | JPEG (.jpg)                                                                        |
| **👥 Demographics**     | ❌ Not included                                                                    |
| **🔄 Train/Test Split** | ✅ Yes (5 predefined folds + dedicated test sets for AD classes)                   |

#### 📊 Dataset Composition

| Category                | Details                                                                    |
|-------------------------|----------------------------------------------------------------------------|
| **🖼️ Total Images**     | 12,148 preprocessed brain MRI images                                       |
| **🏥 Imaging Modality** | Magnetic Resonance Imaging (MRI)                                           |
| **📦 Total Size**       | ~373.56 MB                                                                 |
| **🏥 Source**           | Merged from Kaggle datasets (Alzheimer’s, Brain Tumor, Multiple Sclerosis) |

#### 🏷️ Classification Task Details

- **Task Type**: Multiclass classification of neurological disorders
- **Number of Classes**: 8️⃣
    - 🧠 AD-Mild Dementia (AD-MD)
    - 🧠 AD-Moderate Dementia (AD-MoD)
    - 🧠 AD-Very Mild Dementia (AD-VMD)
    - 🧠 BT-Glioma
    - 🧠 BT-Meningioma
    - 🧠 BT-Pituitary tumor
    - 🧠 Multiple Sclerosis (MS)
    - ✅ Normal

#### 💡 Usage Notes

- ✅ Unique multi-disorder dataset combining Alzheimer's, Brain Tumors, and Multiple Sclerosis.
- ✅ Addresses class imbalance in Alzheimer's subsets via WGAN-GP augmentation (for AD-MD and AD-MoD) and random
  undersampling (for AD-VMD).
- ✅ Provides 5 predefined cross-validation folds with strict separation of WGAN-GP generated images from evaluation
  sets.
- 📚 Required to cite the original arXiv publication when using this dataset.
- 🔐 Distributed under CC BY 4.0; attribution required.

#### ⚠️ Usage Considerations

| Aspect                  | Recommendation                                                                                                                                              |
|-------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **🔍 Synthetic Data**   | AD-MD and AD-MoD classes contain WGAN-GP augmented images; evaluate on the dedicated `Test-AD-MD` and `Test-AD-MoD` folders which contain only real images. |
| **🧪 Cross-Validation** | Utilize the provided 5-fold protocol to ensure fair comparison with the baseline paper.                                                                     |
| **📐 Resolution**       | Images were cropped and standardized; verify dimensions before feeding to models.                                                                           |

#### 💡 Suggested Preprocessing Pipeline

1. **Respect the splits**: Use the provided `fold_1` to `fold_5` directories for training/validation, and the dedicated
   `Test-AD-*` folders for final evaluation.
2. **Standardize input**: Resize images to a fixed resolution (e.g., 224×224).
3. **Intensity normalization**: Scale pixel values to [0, 1] or standardize using dataset-wide statistics.
4. **Augmentation **(training only): Apply mild geometric transformations; avoid aggressive augmentations that might
   distort neurological features.
5. **Stratified evaluation**: Report macro-averaged F1-score and per-class recall to assess performance across all 8
   neurological conditions.

#### 📚 Citation

If you use this dataset, please cite:

```bibtex
@article{fatahi2026deep,
    title = {A Deep Multiscale Neural Network for Accurate Neurological Disorder Detection from MRI Scans and Real-Time Web Deployment},
    author = {Fatahi, Ali and Zamani, H. and Nadimi-Shahraki, M. H.},
    journal = {arXiv preprint arXiv:2606.29106},
    year = {2026}
}
```

---
