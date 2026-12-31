### 🦴 EBHI-Seg: Enteroscope Biopsy Histopathological Image Dataset

**Study**: Shi, L., et al. (2023). EBHI-Seg: A novel enteroscope biopsy histopathological hematoxylin and eosin image
dataset for image segmentation tasks. Frontiers in Medicine, 10, 1114673.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                               |
|-------------------------|-----------------------------------------------------------------------|
| **📛 Title**            | EBHI-Seg: Enteroscope Biopsy Histopathological Image Dataset          |
| **🔗 Source**           | https://www.kaggle.com/datasets/alibabaei78/ebhi-seg                  |
| **🩺 Target Organ**     | Colon (colorectal biopsies)                                           |
| **📅 Last Accessed**    | December 18, 2026                                                     |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Tissue Regions), 🏷️ Grading (Differentiation Stages) |
| **📐 Image Size**       | 224 × 224 pixels                                                      |
| **📁 Data Format**      | PNG (.png) — section images with matching ground-truth masks          |
| **👥 Demographics**     | ❓ Not specified in the source record                                 |
| **🔄 Train/Test Split** | ❌ Not provided (the source lists no shipped split)                   |

#### 📊 Dataset Composition

| Category                | Details                                                                                              |
|-------------------------|------------------------------------------------------------------------------------------------------|
| **🖼️ Total Images**     | 4,456 images (2,228 histopathology sections and 2,228 ground-truth masks)                            |
| **🏥 Imaging Modality** | Histopathology (H&E stained, 400× magnification)                                                     |
| **📦 Total Size**       | ~275 MB                                                                                              |
| **🏥 Source**           | H&E-treated histopathological sections of colon tissues, Cancer Hospital of China Medical University |

#### 🏷️ Classification Task Details

- **Task Type**: Segmentation (and grading) of colorectal tumor differentiation stages
- **Number of Classes**: 6️⃣
    - ✅ **Normal**: 76 images
    - 🟡 **Polyp**: 474 images
    - 🟠 **Low-grade intraepithelial neoplasia**: 639 images
    - 🔴 **High-grade intraepithelial neoplasia**: 186 images
    - 🟣 **Serrated adenoma**: 58 images
    - ⚫ **Adenocarcinoma**: 795 images

#### 💡 Usage Notes

- ✅ Every section image ships with a corresponding ground-truth segmentation mask, making the collection directly usable
  for semantic segmentation and object-detection research on colorectal histopathology.
- ✅ Acquired at 400× magnification (10× eyepiece, 40× objective) with an Olympus microscope; curated by 12 biomedical
  researchers following specific guidelines under two histopathologists' supervision.
- ✅ Image labels reflect the single most severe and prominent differentiation stage observed in each image.
- 🔐 License: Attribution 4.0 International (CC BY 4.0).

#### ⚠️ Usage Considerations

| Aspect                  | Recommendation                                                                                                                                                              |
|-------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Class Imbalance**     | The six stages are heavily imbalanced (58 serrated adenoma vs 639 low-grade IN); apply class weighting, focal loss, or targeted oversampling, and report per-class metrics. |
| **Ordinal Structure**   | The stages follow an ordinal progression (Normal → Adenocarcinoma); ordinal-aware losses or staged evaluation often beat plain categorical treatment.                       |
| **Single-Label Policy** | Each image carries exactly one label even when multiple stages are visible; models must not treat the label as an exhaustive description of the field.                      |
| **Magnification Bound** | All images are 400×; results may not transfer to 20×/40× pipelines without retraining or domain adaptation.                                                                 |

#### 💡 Suggested Preprocessing Pipeline

1. **Pair Parsing**: Load each section image together with its `GT…png` mask twin, keeping the pairing explicit.
2. **Stain Normalization**: Apply H&E stain normalization (for example Macenko or Reinhard) before augmentation.
3. **Patch Discipline**: The 224 × 224 fields tile directly; keep the mask/image resize policy aligned to avoid label
   drift at the boundaries.
4. **Ordinal Evaluation**: Report the confusion across adjacent stages separately from the overall accuracy — that is
   where clinical mistakes matter.

#### 📚 Citation

```bibtex
@article{shi2023ebhi,
  author = {Shi, Liyu and Li, Xiaoyan and Hu, Weiming and Chen, Haoyuan and Chen, Jing and Fan, Zizhen and Gao, Minghe and Jing, Yujie and Lu, Guotao and Ma, Deguo and Ma, Zhiyu and Meng, Qingtao and Tang, Dechao and Sun, Hongzan and Grzegorzek, Marcin and Qi, Shouliang and Teng, Yueyang and Li, Chen},
  title = {EBHI-Seg: A novel enteroscope biopsy histopathological hematoxylin and eosin image dataset for image segmentation tasks},
  journal = {Frontiers in Medicine},
  volume = {10},
  pages = {1114673},
  year = {2023},
  doi = {10.3389/fmed.2023.1114673}
}
```

---

The publisher's own distribution of the dataset also lives on figshare
at https://figshare.com/articles/dataset/EBHI-SEG/21540159/1.
