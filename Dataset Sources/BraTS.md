### 🧠 BraTS

**Study**: Menze, et al. (2014). The multimodal brain tumor image segmentation benchmark (BRATS). IEEE Transactions on
Medical Imaging.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                               |
|-------------------------|---------------------------------------|
| **📛 Title**            | BraTS                                 |
| **🔗 Source**           | https://www.synapse.org/brats_goat    |
| **🧠 Target Organ**     | Central Nervous System (Brain)        |
| **📅 Last Accessed**    | December 18, 2026                     |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Brain Lesion)        |
| **📐 Image Size**       | ❓ Not specified in the source record |
| **📁 Data Format**      | ❓ Not specified in the source record |
| **👥 Demographics**     | ❓ Not specified in the source record |
| **🔄 Train/Test Split** | ❓ Not specified in the source record |

#### 📊 Dataset Composition

| Category                | Details                                                                                                                                                                                 |
|-------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **🖼️ Total Images**     | 1350                                                                                                                                                                                    |
| **🏥 Imaging Modality** | Magnetic Resonance Imaging (MRI)                                                                                                                                                        |
| **🏥 Source**           | The historical challenge portal (braintumorsegmentation.org) serves its content over plain http only; the BraTS Cluster of Challenges portal on Synapse is the durable https reference. |
| **🔐 License**          | CC BY-NC                                                                                                                                                                                |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of brain lesion.
- **Target Structures**: 3 label(s) in the source record (Brain Lesion).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for brain lesion, built for segmentation research.
- 📅 The source record dates the collection to 2021.
- 🔐 License: CC BY-NC.

#### ⚠️ Usage Considerations

| Aspect                | Recommendation                                                                                                                                                                      |
|-----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Structure Balance** | The target structures differ in size and prevalence; report per-structure Dice and surface distances, not only the case-level mean.                                                 |
| **Split Discipline**  | Follow the publisher's official train/validation/test split when one ships with the data; for challenge collections, keep the held-out set untouched for leaderboard comparability. |

#### 💡 Suggested Preprocessing Pipeline

1. **Preserve the Metadata**: Load the images with the publisher's reference reader and keep the original spacing,
   orientation, and label definitions.
2. **Normalize per Modality**: Apply the modality's standard intensity scheme (windowing for CT, per-volume z-scoring
   for MRI, stain normalization for histology).
3. **Resample and Patch**: Resample to the model's working resolution, pad or crop to a coherent patch grid, and keep
   the original resolution for final metric computation.
4. **Validate the Labels**: Reconcile the label set against the source record before training; unexpected label values
   usually indicate a silent reader or encoding mismatch.

#### 📚 Citation

```bibtex
@article{Brats15-TMI,
title={The multimodal brain tumor image segmentation benchmark (BRATS)},
author={Menze, Bjoern H and Jakab, Andras and Bauer, Stefan and Kalpathy-Cramer, Jayashree and Farahani, Keyvan and Kirby, Justin and Burren, Yuliya and Porz, Nicole and Slotboom, Johannes and Wiest, Roland and others},
journal={IEEE Transactions on Medical Imaging},
volume={34},
number={10},
pages={1993--2024},
year={2014}
}
```

---
