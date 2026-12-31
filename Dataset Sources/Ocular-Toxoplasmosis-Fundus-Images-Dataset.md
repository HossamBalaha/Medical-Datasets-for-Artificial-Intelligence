### 👁️ Ocular Toxoplasmosis Fundus Images Dataset

**Study**: Cardozo, O., et al. (2023). Dataset of fundus images for the diagnosis of ocular toxoplasmosis. *Data in
Brief*, 48, 109056.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                            |
|-------------------------|------------------------------------------------------------------------------------|
| **📛 Title**            | Ocular Toxoplasmosis Fundus Images Dataset                                         |
| **🔗 Source**           | https://www.kaggle.com/datasets/nafin59/ocular-toxoplasmosis-fundus-images-dataset |
| **👁️ Target Organ**     | Retina / Fundus                                                                    |
| **📅 Last Accessed**    | November 23, 2026                                                                  |
| **🎯 Supported Tasks**  | 🏷️ Multiclass / Binary Classification                                              |
| **📐 Image Size**       | Variable (2124×2056 or 1536×1152 pixels)                                           |
| **📁 Data Format**      | JPEG (.jpg)                                                                        |
| **👥 Demographics**     | ✅ Includes pediatric patients (<18 years) and adults                              |
| **🔄 Train/Test Split** | ❌ Not provided (user-defined partitioning recommended)                            |

#### 📊 Dataset Composition

| Category                | Details                                                                            |
|-------------------------|------------------------------------------------------------------------------------|
| **🖼️ Total Images**     | 412 raw fundus images (291 from Hospital de Clínicas, 121 from Niños de Acosta Ñú) |
| **🏥 Imaging Modality** | Color fundus photography                                                           |
| **📦 Total Size**       | ~361.62 MB (includes processed subset)                                             |
| **🏥 Source**           | Two hospital centers in Paraguay                                                   |

#### 🏷️ Classification Task Details

- **Task Type**: Multiclass or Binary classification of ocular toxoplasmosis
- **Number of Classes**:
    - **Multiclass (6 classes)**: Healthy, Inactive only, Active only, Active/Inactive, and sub-divisions.
    - **Binary (Processed subset)**: Healthy vs. Diseased (combined active/inactive).

#### 💡 Usage Notes

- ✅ First publicly available dataset dedicated to the automated diagnosis of ocular toxoplasmosis chorioretinitis.
- ✅ Includes a rigorously benchmarked "Processed" subset with denoising, normalization, contrast enhancement, and
  illumination equalization.
- ✅ Annotated by three expert ophthalmologists specializing in toxoplasmosis.
- 📚 Required to cite the original *Data in Brief* publication and the benchmarking paper.
- 🔐 Distributed under CC BY 4.0; attribution required.

#### ⚠️ Usage Considerations

| Aspect                      | Recommendation                                                                             |
|-----------------------------|--------------------------------------------------------------------------------------------|
| **🔍 Small Dataset Size**   | Only 412 raw images; employ strong regularization, transfer learning, or cross-validation. |
| **🎨 Resolution Variance**  | Images come from two different centers with different resolutions; standardize dimensions. |
| **🧪 Clinical Translation** | Early detection prevents blindness; models should prioritize high sensitivity (recall).    |

#### 💡 Suggested Preprocessing Pipeline

1. **Select subset**: Use the `Data_Processed_Paper` folder for binary classification to leverage the optimized
   preprocessing pipeline.
2. **Standardize input**: Resize images to a fixed resolution (e.g., 224×224 or 512×512).
3. **Intensity normalization**: Scale pixel values to [0, 1] or standardize using ImageNet statistics.
4. **Augmentation **(training only): Incorporate rotation, flipping, and mild color jittering to simulate varied fundus
   imaging conditions.
5. **Stratified evaluation**: Report AUC-ROC, sensitivity, and specificity, prioritizing sensitivity for disease
   detection.

#### 📚 Citation

If you use this dataset, please cite:

```bibtex
@article{cardozo2023dataset,
  title={Dataset of fundus images for the diagnosis of ocular toxoplasmosis},
  author={Cardozo, Olivia and Ojeda, Verena and Parra, Rodrigo and Mello-Rom{\'a}n, Julio C{\'e}sar and Noguera, Jos{\'e} Luis V{\'a}zquez and Garc{\'\i}a-Torres, Miguel and others},
  journal={Data in Brief},
  volume={48},
  pages={109056},
  year={2023},
  publisher={Elsevier}
}
```

---
