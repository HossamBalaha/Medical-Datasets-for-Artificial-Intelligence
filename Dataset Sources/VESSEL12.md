### 🫁 VESSEL12

**Study**: Rudyanto, et al. (2014). Comparing algorithms for automated vessel segmentation in computed tomography scans
of the lung: the VESSEL12 study. Medical Image Analysis.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                               |
|-------------------------|---------------------------------------|
| **📛 Title**            | VESSEL12                              |
| **🔗 Source**           | https://vessel12.grand-challenge.org/ |
| **🫁 Target Organ**     | Respiratory System (Lungs / Chest)    |
| **📅 Last Accessed**    | December 18, 2026                     |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Lung Vessel)         |
| **📐 Image Size**       | ❓ Not specified in the source record |
| **📁 Data Format**      | ❓ Not specified in the source record |
| **👥 Demographics**     | ❓ Not specified in the source record |
| **🔄 Train/Test Split** | ❓ Not specified in the source record |

#### 📊 Dataset Composition

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 40                                    |
| **🏥 Imaging Modality** | Computed Tomography (CT)              |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of lung vessel.
- **Target Structures**: 1 label(s) in the source record (Lung Vessel).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for lung vessel, built for segmentation research.
- 📅 The source record dates the collection to 2020.
- 🔐 License: ❓ Not specified in the source record.

#### ⚠️ Usage Considerations

| Aspect                | Recommendation                                                                                                                                                                      |
|-----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Sparse Foreground** | A single target structure makes the mask sparse; track Dice alongside boundary or Hausdorff metrics, and consider boundary-weighted or topology-aware losses.                       |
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
@article{RUDYANTO20141217,
title = "Comparing algorithms for automated vessel segmentation in computed tomography scans of the lung: the VESSEL12 study",
journal = "Medical Image Analysis",
volume = "18",
number = "7",
pages = "1217 - 1232",
year = "2014",
issn = "1361-8415",
author = "Rina D. Rudyanto and Sjoerd Kerkstra and Eva M. [van Rikxoort] and Catalin Fetita and Pierre-Yves Brillet and Christophe Lefevre and Wenzhe Xue and Xiangjun Zhu and Jianming Liang and İlkay Öksüz and Devrim Ünay and Kamuran Kadipaşaogˇlu and Raúl San José Estépar and James C. Ross and George R. Washko and Juan-Carlos Prieto and Marcela Hernández Hoyos and Maciej Orkisz and Hans Meine and Markus Hüllebrand and Christina Stöcker and Fernando Lopez Mir and Valery Naranjo and Eliseo Villanueva and Marius Staring and Changyan Xiao and Berend C. Stoel and Anna Fabijanska and Erik Smistad and Anne C. Elster and Frank Lindseth and Amir Hossein Foruzan and Ryan Kiros and Karteek Popuri and Dana Cobzas and Daniel Jimenez-Carretero and Andres Santos and Maria J. Ledesma-Carbayo and Michael Helmberger and Martin Urschler and Michael Pienn and Dennis G.H. Bosboom and Arantza Campo and Mathias Prokop and Pim A. [de Jong] and Carlos Ortiz-de-Solorzano and Arrate Muñoz-Barrutia and Bram [van Ginneken]"
}
```

---
