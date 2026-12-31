### 🩺 Medical Segmentation Decathlon (MSD)

**Study**: Antonelli, et al. (2022). The medical segmentation decathlon. Nature communications.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                                                                                                                                                               |
|-------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **📛 Title**            | Medical Segmentation Decathlon (MSD)                                                                                                                                                                                  |
| **🔗 Source**           | https://www.nature.com/articles/s41467-022-30695-9                                                                                                                                                                    |
| **🩺 Target Organ**     | Multi-region (Chest, Abdomen, Pelvis) / Whole Body                                                                                                                                                                    |
| **📅 Last Accessed**    | December 18, 2026                                                                                                                                                                                                     |
| **🎯 Supported Tasks**  | ✂️ Segmentation (ten clinical task collections covering the colon / hepatic vessels / hippocampus / heart (left atrium) / liver and liver tumor / lung tumor / pancreas and pancreatic tumor / prostate / and spleen) |
| **📐 Image Size**       | ❓ Not specified in the source record                                                                                                                                                                                 |
| **📁 Data Format**      | ❓ Not specified in the source record                                                                                                                                                                                 |
| **👥 Demographics**     | ❓ Not specified in the source record                                                                                                                                                                                 |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                                                                                                                                                                 |

#### 📊 Dataset Composition

| Category                | Details                                                                                                                                                             |
|-------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **🖼️ Total Images**     | 1,883 volumes across the nine task subsets the source list carries (the full decathlon ships ten tasks)                                                             |
| **🏥 Imaging Modality** | Computed Tomography (CT) and Magnetic Resonance Imaging (MRI)                                                                                                       |
| **🏥 Source**           | The decathlon portal (medicaldecathlon.com) distributes the data; its TLS certificate is currently misconfigured, so the descriptor paper is the durable reference. |
| **🔐 License**          | CC BY / CC BY-SA 4.0 (the per-task licenses vary)                                                                                                                   |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of ten clinical task collections covering the colon, hepatic vessels, hippocampus, heart
  (left atrium), liver and liver tumor, lung tumor, pancreas and pancreatic tumor, prostate, and spleen.
- **Target Structures**: Multiclass (the task subsets carry 1 to 2 target structures each, across ten task collections).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for ten clinical task collections covering the colon, hepatic vessels, hippocampus,
  heart (left atrium), liver and liver tumor, lung tumor, pancreas and pancreatic tumor, prostate, and spleen, built for
  segmentation research.
- 📅 The source record dates the collection to 2022.
- 🔐 License: CC BY / CC BY-SA 4.0 (the per-task licenses vary).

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
@article{antonelli2022medical,
title={The medical segmentation decathlon},
author={Antonelli, Michela and Reinke, Annika and Bakas, Spyridon and Farahani, Keyvan and Kopp-Schneider, Annette and Landman, Bennett A and Litjens, Geert and Menze, Bjoern and Ronneberger, Olaf and Summers, Ronald M and others},
journal={Nature communications},
volume={13},
number={1},
pages={4128},
year={2022}
}
```

---
