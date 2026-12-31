### 🩹 SCIN

**Study**: Ward, et al. (2024). Crowdsourcing Dermatology Images: The SCIN Dataset. arXiv.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                                 |
|-------------------------|-----------------------------------------------------------------------------------------|
| **📛 Title**            | SCIN                                                                                    |
| **🔗 Source**           | https://research.google/blog/scin-a-new-resource-for-representative-dermatology-images/ |
| **🩹 Target Organ**     | Skin                                                                                    |
| **📅 Last Accessed**    | December 31, 2026                                                                       |
| **🎯 Supported Tasks**  | 🏷️ Multiclass Classification (Skin conditions)                                          |
| **📐 Image Size**       | ❓ Not specified in the source record                                                   |
| **📁 Data Format**      | ❓ Not specified in the source record                                                   |
| **👥 Demographics**     | ❓ Not specified in the source record                                                   |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                                   |

| Category                | Details                                   |
|-------------------------|-------------------------------------------|
| **🖼️ Total Images**     | 10,080 smartphone dermatology photographs |
| **🏥 Imaging Modality** | Clinical photography                      |
| **🔐 License**          | ❓ Not specified in the source record     |

#### 🏷️ Classification Task Details

- **Task Type**: Classification of skin conditions.
- **Number of Classes**: Unspecified

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2023.
- ✅ Carries diagnostic labels for skin classification.
- Assembled from volunteer smartphone photographs across the United States — everyday conditions (rashes, allergies,
  infections) that clinical archives underrepresent.
- Each image carries condition labels from multiple reviewing dermatologists plus demographic context.
- 🔐 License: research use through Google's data access terms.

#### ⚠️ Usage Considerations

| Aspect                  | Recommendation                                                                                                                                                                      |
|-------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Class Balance**       | The class frequencies are uneven; report per-class precision, recall, and F1 alongside the overall accuracy, and consider class weighting or resampling.                            |
| **External Validation** | A single-center or single-scanner collection transfers poorly; validate any trained model on an external cohort before drawing clinical conclusions.                                |
| **Split Discipline**    | Follow the publisher's official train/validation/test split when one ships with the data; for challenge collections, keep the held-out set untouched for leaderboard comparability. |

#### 💡 Suggested Preprocessing Pipeline

1. **Preserve the Metadata**: Load the images with the publisher's reference reader and keep the original acquisition
   parameters and label definitions.
2. **Normalize per Modality**: Apply the modality's standard intensity scheme (windowing for CT, per-volume z-scoring
   for MRI, stain normalization for histology).
3. **Standardize the Inputs**: Resize to the model's working resolution while preserving aspect ratio, and keep the
   originals for final metric computation.
4. **Validate the Splits**: Check the class distribution inside every split before training; unexpected skew usually
   indicates a shuffled or corrupted partition.

#### 📚 Citation

```bibtex
@misc{ward2024crowdsourcing,
title={Crowdsourcing Dermatology Images with Google Search Ads: Creating a Real-World Skin Condition Dataset},
author={Abbi Ward and Jimmy Li and Julie Wang and Sriram Lakshminarasimhan and Ashley Carrick and Bilson Campana and Jay Hartford and Pradeep Kumar S and Tiya Tiyasirichokchai and Sunny Virmani and Renee Wong and Yossi Matias and Greg S. Corrado and Dale R. Webster and Dawn Siegel and Steven Lin and Justin Ko and Alan Karthikesalingam and Christopher Semturs and Pooja Rao},
year={2024},
eprint={2402.18545},
archivePrefix={arXiv},
primaryClass={cs.CY}
}
```

---
