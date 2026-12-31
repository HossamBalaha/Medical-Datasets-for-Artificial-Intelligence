### 🩺 PI-CAI

**Study**: Saha, et al. (2024). Artificial intelligence and radiologists in prostate cancer detection on MRI (PI-CAI):
an international, paired, non-inferiority, confirmatory study. The Lancet Oncology.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                   |
|-------------------------|-------------------------------------------|
| **📛 Title**            | PI-CAI                                    |
| **🔗 Source**           | https://zenodo.org/records/6624726        |
| **🩺 Target Organ**     | Pelvic Region (Prostate, Bladder, Rectum) |
| **📅 Last Accessed**    | December 18, 2026                         |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Prostate Cancer)         |
| **📐 Image Size**       | ❓ Not specified in the source record     |
| **📁 Data Format**      | ❓ Not specified in the source record     |
| **👥 Demographics**     | ❓ Not specified in the source record     |
| **🔄 Train/Test Split** | ❓ Not specified in the source record     |

#### 📊 Dataset Composition

| Category                | Details                          |
|-------------------------|----------------------------------|
| **🖼️ Total Images**     | 1500                             |
| **🏥 Imaging Modality** | Magnetic Resonance Imaging (MRI) |
| **🔐 License**          | CC BY-NC 4.0                     |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of prostate cancer.
- **Target Structures**: 1 label(s) in the source record (Prostate Cancer).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for prostate cancer, built for segmentation research.
- 📅 The source record dates the collection to 2022.
- 🔐 License: CC BY-NC 4.0.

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
@article{PI-CAI,
title = {Artificial intelligence and radiologists in prostate cancer detection on MRI (PI-CAI): an international, paired, non-inferiority, confirmatory study},
journal = {The Lancet Oncology},
volume = {25},
number = {7},
pages = {879-887},
year = {2024},
author = {Anindo Saha and Joeran S Bosma and Jasper J Twilt and Bram {van Ginneken} and Anders Bjartell and Anwar R Padhani and David Bonekamp and Geert Villeirs and Georg Salomon and Gianluca Giannarini and Jayashree Kalpathy-Cramer and Jelle Barentsz and Klaus H Maier-Hein and Mirabela Rusu and Olivier Rouvière and Roderick {van den Bergh} and Valeria Panebianco and Veeru Kasivisvanathan and Nancy A Obuchowski and Derya Yakar and Mattijs Elschot and Jeroen Veltman and Jurgen J Fütterer and Maarten {de Rooij} and Henkjan Huisman and Anindo Saha and Joeran S. Bosma and Jasper J. Twilt and Bram {van Ginneken} and Constant R. Noordman and Ivan Slootweg and Christian Roest and Stefan J. Fransen and Mohammed R.S. Sunoqrot and Tone F. Bathen and Dennis Rouw and Jos Immerzeel and Jeroen Geerdink and Chris {van Run} and Miriam Groeneveld and James Meakin and Ahmet Karagöz and Alexandre Bône and Alexandre Routier and Arnaud Marcoux and Clément Abi-Nader and Cynthia Xinran Li and Dagan Feng and Deniz Alis and Ercan Karaarslan and Euijoon Ahn and François Nicolas and Geoffrey A. Sonn and Indrani Bhattacharya and Jinman Kim and Jun Shi and Hassan Jahanandish and Hong An and Hongyu Kan and Ilkay Oksuz and Liang Qiao and Marc-Michel Rohé and Mert Yergin and Mohamed Khadra and Mustafa E. Şeker and Mustafa S. Kartal and Noëlie Debs and Richard E. Fan and Sara Saunders and Simon J.C. Soerensen and Stefania Moroianu and Sulaiman Vesal and Yuan Yuan and Afsoun Malakoti-Fard and Agnė Mačiūnien and Akira Kawashima and Ana M.M. de M.G. {de Sousa Machadov} and Ana Sofia L. Moreira and Andrea Ponsiglione and Annelies Rappaport and Arnaldo Stanzione and Arturas Ciuvasovas and Baris Turkbey and Bart {de Keyzer} and Bodil G. Pedersen and Bram Eijlers and Christine Chen and Ciabattoni Riccardo and Deniz Alis and Ewout F.W. {Courrech Staal} and Fredrik Jäderling and Fredrik Langkilde and Giacomo Aringhieri and Giorgio Brembilla and Hannah Son and Hans Vanderlelij and Henricus P.J. Raat and Ingrida Pikūnienė and Iva Macova and Ivo Schoots and Iztok Caglic and Jeries P. Zawaideh and Jonas Wallström and Leonardo K. Bittencourt and Misbah Khurram and Moon H. Choi and Naoki Takahashi and Nelly Tan and Paolo N. Franco and Patricia A. Gutierrez and Per Erik Thimansson and Pieter Hanus and Philippe Puech and Philipp R. Rau and Pieter {de Visschere} and Ramette Guillaume and Renato Cuocolo and Ricardo O. Falcão and Rogier S.A. {van Stiphout} and Rossano Girometti and Ruta Briediene and Rūta Grigienė and Samuel Gitau and Samuel Withey and Sangeet Ghai and Tobias Penzkofer and Tristan Barrett and Varaha S. Tammisetti and Vibeke B. Løgager and Vladimír Černý and Wulphert Venderink and Yan M. Law and Young J. Lee and Anders Bjartell and Anwar R. Padhani and David Bonekamp and Geert Villeirs and Georg Salomon and Gianluca Giannarini and Jayashree Kalpathy-Cramer and Jelle Barentsz and Klaus H. Maier-Hein and Mirabela Rusu and Nancy A. Obuchowski and Olivier Rouvière and Roderick {van den Bergh} and Valeria Panebianco and Veeru Kasivisvanathan and Derya Yakar and Mattijs Elschot and Jeroen Veltman and Jurgen J. Fütterer and Maarten {de Rooij} and Henkjan Huisman}
}
```

---
