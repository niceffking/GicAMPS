# GicAMPS

**GicAMPS** is an integrated, web-based platform for **antimicrobial peptide (AMP) analysis and design**. It combines three core capabilities — **de novo AMP generation**, **binary AMP classification**, and **multi-label activity prediction** — behind a web interface.

**The platform is deployed online at <http://www.gic4amps.com/> — just open the URL to use it; no local setup is required.**

The overall workflow is: a Conditional Variational Autoencoder (CVAE) generates candidate peptide sequences conditioned on target bacteria → an ensemble model fuses Mistral-Peptide language-model embeddings with traditional physicochemical features to decide whether a sequence is antimicrobial → a multi-label model predicts its activity against multiple bacterial strains. Together they form a complete "generate → screen → predict" pipeline.

---

## Key Features

| Feature | Description |
|---------|-------------|
| **Peptide Generation** | Samples from the latent space of a Conditional Variational Autoencoder (CVAE), conditioned on six bacterial labels, and decodes candidate AMP sequences |
| **Binary Classification** | Fuses Mistral-Peptide sequence embeddings with traditional physicochemical features via a weighted ensemble to predict whether a sequence is antimicrobial, together with a confidence score |
| **Multi-Label Activity Prediction** | Predicts, for one input sequence, its activity against six strains: *E. coli*, *S. aureus*, *P. aeruginosa*, *C. albicans*, *B. subtilis*, *S. epidermidis* |
| **Dataset Download** | Packages and downloads the full, balanced, or original dataset directly from the web page |

---

## Web User Guide

The platform is deployed online and can be used directly at **<http://www.gic4amps.com/>**. No local environment setup is required — simply open the URL in any modern browser. The site has a shared top navigation bar linking all pages. The following describes how to use each page. **No programming is required — every function is driven from the web pages.**

### 1. Home (`/`)

The landing page gives an overview of the platform.

- Shows the workflow diagram (Figure 1) of the AMP analysis pipeline.
- Provides three feature cards: **Peptide Generation**, **Binary Classification**, and **Multi-Label Classification**. Click the button on any card to jump to that tool.
- Displays the research team's authorship and contact information at the bottom.

### 2. Peptide Generation (`/generator`)

Use this page to generate new candidate AMP sequences.

1. Enter the **Number to Generate** in the numeric input (range 1–50; default 5).
2. Click **Generate Peptide Sequences**.
3. A "Generating, please wait..." message appears; results then load below.
4. Each generated result is a peptide **sequence** in one-letter amino-acid code. When the generation is conditioned on target strains, an **"Active Against"** line lists the corresponding bacteria.
5. If something goes wrong, an error message (e.g., a server/network error) is shown in red.

> Tip: Keep the requested count modest for a fast response. Generated sequences are candidates only and should be validated experimentally.

### 3. Binary Classification (`/binary_classification`)

Use this page to check whether a sequence is antimicrobial.

1. Type or paste a peptide sequence into the **Enter Peptide Sequence** box (one-letter amino-acid code, e.g. `GLFDIVKKVVGALGSL`).
   - Alternatively, click one of the provided **Examples** buttons to fill the box automatically.
   - You may also choose a **FASTA file** via the file selector (`.fasta` / `.txt`).
2. Click **Start Analysis**.
3. Results appear as a colored banner:
   - **Green (success)**: the sequence is **predicted to have** antimicrobial activity, with a confidence percentage.
   - **Yellow (warning)**: the sequence is **predicted to lack** antimicrobial activity, with a confidence percentage.
   - **Red (danger)**: an input or server error message.

### 4. Multi-Label Classification (`/multi_label`)

Use this page to predict activity against multiple bacterial strains at once.

1. Enter a peptide sequence in the **Enter Peptide Sequence** box, or click an **Examples** button, or select a **FASTA file**.
2. Click **Start Analysis**.
3. The page reports every strain predicted as active as a **green "Positive prediction"** banner (e.g. *E. coli*, *S. aureus*, …).
4. If no strain is predicted active, a **yellow** message ("No positive activity labels were detected.") is shown.
5. Input or server errors are displayed in a **red** banner.

### 5. Dataset Download (`/download`)

Use this page to obtain the AMP datasets used in the study. Three channels are offered:

- **Local Server** — packs and downloads the dataset from the platform server on the fly.
  - **Full Dataset (ZIP)** — the complete `AMP-dataset`.
  - **Balanced Dataset** — the class-balanced splits.
  - **Original Dataset** — the original, unbalanced data.
  - If a dataset is unavailable on the server, its button is disabled and a warning is shown.
- **GitHub Mirror** — link to the dataset hosted on GitHub (`https://github.com/niceffking/GicAMPS`).
- **Baidu Netdisk** — mirror for fast downloads within mainland China (extraction code: `9757`).

The page also lists **what's in the dataset** (balanced vs. original, fold splits, file naming) and **download tips** (switch mirrors if download is slow; a short delay before the ZIP starts is normal; contact the team before commercial use or redistribution).

### 6. Contact (`/contact`)

Use this page to reach the research team.

- Displays the **Research Team** block with the full author list, affiliations, and contact emails.
- Provides a **Leave a Message** form with **Name**, **Email**, and **Message** fields. Fill them in and click **Submit** to see a confirmation message ("Submission successful…").

---

## Environment (optional, for self-hosting)

You do **not** need this to use the online platform. The dependencies below are only relevant if you choose to run the repository locally.

```
python >= 3.9
torch
transformers                 # loads Mistral-Peptide
flask                        # web service
numpy, pandas
scikit-learn
xgboost, lightgbm, catboost  # ensemble classifiers
joblib
biopython                    # physicochemical features (Bio.SeqUtils)
tqdm
```

Install example:

```bash
pip install torch transformers flask numpy pandas scikit-learn xgboost lightgbm catboost joblib biopython tqdm
```

---

## File Structure

```
GicAMPS/
├── README.md                          # Project documentation (this file)
│
├── AMP-dataset/                       # Antimicrobial peptide datasets
│   ├── create_tsv.py                  # Convert .fa sequences into k-mer split .tsv training format
│   ├── Balanced_dataset/              # Class-balanced dataset
│   │   ├── all_data/                  # Full pools: AMP.fa / NAMP.fa
│   │   ├── AMPScan/  Bi-LSTM/  MAMP/  iAMP/   # Source-specific subsets
│   │   └── fold0/ ~ fold4/            # 5-fold cross-validation splits
│   │       └── AMP_tr.fa, AMP_te.fa, NAMP_tr.fa, NAMP_te.fa
│   │
│   └── Ori_dataset/                   # Original (unbalanced) dataset, same layout as above
│       └── fold0/balance.py           # Down-samples negatives so the training set is balanced
│
├── models/                            # Model definitions (generation model)
│   ├── models_onehot.py               # CVAE (Encoder/Decoder) sequence-level conditional generator
│   ├── models_trans.py                # Alternative CVAE (overall feature-vector based)
│   └── train_test_epoch.py            # Training loop, checkpointing, one-hot → amino-acid decoding
│
├── models_saved/                      # Generation & binary-classifier weights
│   ├── best_model.pth                 # Best CVAE generation model
│   ├── model_epoch_9901.pth           # A saved checkpoint from training
│   └── voting_models_mistral.joblib   # Binary voting model on Mistral embeddings
│
├── model_saved_max_upsampling_3/      # Multi-label models (3 base models)
│   ├── model_0.joblib
│   ├── model_1.joblib
│   └── model_2.joblib
│
├── GRAMPA/
│   └── grampa.csv                     # GRAMPA dataset (CSV)
│
└── ZBYAMP/
    ├── positive_all_merged.faste      # Merged positive (AMP) sequences (FASTA)
    └── negative_all_merged.faste      # Merged negative (non-AMP) sequences (FASTA)
```

---

## Key Files

### Model definitions

- **models/models_onehot.py** — Sequence-level Conditional VAE (CVAE); input is a one-hot sequence plus a condition vector of bacterial labels; used for AMP generation.
- **models/models_trans.py** — Alternative CVAE that takes an overall feature vector as input.
- **models/train_test_epoch.py** — Provides the `train` loop (validation, periodic checkpointing, best-model saving, visualization) and `decode_one_hot_amp` to decode one-hot outputs into amino-acid sequences. Amino-acid mapping is `ACDEFGHIKLMNPQRSTVWY + X`.

### Data & weights

- **AMP-dataset/** — Two dataset versions (balanced and original), organized by source (`AMPScan`, `Bi-LSTM`, `MAMP`, `iAMP`) and by `fold0–4` cross-validation splits; files are FASTA (`AMP_tr/te.fa`, `NAMP_tr/te.fa`).
- **models_saved/, model_saved_max_upsampling_3/** — Trained weights (`.pth` / `.joblib`) used directly for web inference.
- **Mistral-Peptide-v1-422M** — The pretrained peptide language model (~422M parameters, simplified from Mixtral), used for embedding-based feature extraction.

---

## Authors

**Yun Zuo¹\*, Zhihao Liu¹, Bangyi Zhang², Zhaohong Deng¹, Hongwei Yin³, Xiangxiang Zeng²\*, Anjing Zhao⁴\***

1. School of Artificial Intelligence and Computer Science, Jiangnan University and Engineering Research Center of Intelligent Technology for Healthcare, Ministry of Education, Wuxi 214122, China.
2. College of Computer Science and Electronic Engineering, Hunan University, Changsha 410082, China.
3. Neurovascular Center, the First Affiliated Hospital of Naval Military Medical University, Shanghai, 200000, China.
4. Department of Oncology, the First Affiliated Hospital of Naval Military Medical University, Shanghai, 200000, China.

\* To whom correspondence should be addressed.

**Contact:** zuoyun@jiangnan.edu.cn, xzeng@hnu.edu.cn, dr_zhaoaj@smmu.edu.cn
