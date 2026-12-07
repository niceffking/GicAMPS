# GicAMPS

**GicAMPS** 是一个面向**抗菌肽（Antimicrobial Peptides, AMPs）**的智能化分析与设计 Web 平台，集成三大核心能力：**抗菌肽从头生成**、**抗菌肽二分类判别** 与 **多标签活性预测**。

**平台已在线部署：<http://www.gic4amps.com/>。直接打开该网址即可使用，无需本地搭建环境。**

整体流程为：条件变分自编码器（CVAE）以目标菌种为条件生成候选肽序列 → 集成模型融合 Mistral-Peptide 语言模型嵌入与传统理化性质特征，判别序列是否为抗菌肽 → 多标签模型预测其对多种菌株的活性，从而形成完整的"生成 → 筛选 → 预测"流水线。

---

## 核心功能

| 功能 | 说明 |
|------|------|
| **抗菌肽生成（Generation）** | 在条件变分自编码器（CVAE）的潜在空间中采样，以 6 种细菌标签为条件解码生成候选抗菌肽序列 |
| **二分类判别（Binary Classification）** | 融合 Mistral-Peptide 序列嵌入特征与传统理化性质特征，通过加权集成预测序列是否具有抗菌活性，并给出置信度 |
| **多标签活性预测（Multi-Label）** | 对单条输入序列同时预测其对 6 种菌株（大肠杆菌 *E. coli*、金黄色葡萄球菌 *S. aureus*、铜绿假单胞菌 *P. aeruginosa*、白色念珠菌 *C. albicans*、枯草芽孢杆菌 *B. subtilis*、表皮葡萄球菌 *S. epidermidis*）的活性 |
| **数据集下载（Download）** | 在网页端直接打包下载完整、平衡或原始数据集 |

---

## 网站使用说明

平台已在线部署，可直接访问 **<http://www.gic4amps.com/>** 使用。无需任何本地环境配置——用任意现代浏览器打开该网址即可。网站顶部有统一的导航栏，链接到所有页面。以下逐页说明使用方法，**全程无需编程，所有功能均在网页上完成。**

### 1. 主页（`/`）

主页用于总览平台信息。

- 展示抗菌肽分析流程示意图（Figure 1）。
- 提供三张功能卡片：**Peptide Generation（抗菌肽生成）**、**Binary Classification（二分类）**、**Multi-Label Classification（多标签分类）**。点击卡片上的按钮即可跳转到对应工具。
- 页面底部展示研究团队作者信息与联系方式。

### 2. 抗菌肽生成（`/generator`）

用于生成新的候选抗菌肽序列。

1. 在 **Number to Generate** 数字输入框中填写要生成的序列数量（范围 1–50，默认 5）。
2. 点击 **Generate Peptide Sequences**。
3. 页面先显示"Generating, please wait..."，随后在下方加载结果。
4. 每条结果为一串单字母氨基酸编码的**多肽序列**。当生成以目标菌种为条件时，会有一行 **"Active Against"** 列出对应的细菌。
5. 若出错，会以红色显示错误信息（如服务器/网络错误）。

> 提示：请求数量不宜过多以获得较快响应。生成的序列仅为候选，仍需通过湿实验验证。

### 3. 二分类（`/binary_classification`）

用于判断一条序列是否为抗菌肽。

1. 在 **Enter Peptide Sequence** 文本框中输入或粘贴多肽序列（单字母氨基酸编码，例如 `GLFDIVKKVVGALGSL`）。
   - 也可点击下方提供的 **Examples** 示例按钮自动填入。
   - 还可通过文件选择器上传 **FASTA 文件**（`.fasta` / `.txt`）。
2. 点击 **Start Analysis**。
3. 结果以彩色提示条显示：
   - **绿色（成功）**：预测该序列**具有**抗菌活性，并给出置信度百分比。
   - **黄色（警告）**：预测该序列**不具有**抗菌活性，并给出置信度百分比。
   - **红色（危险）**：输入或服务器错误信息。

### 4. 多标签分类（`/multi_label`）

用于一次性预测对多种菌株的活性。

1. 在 **Enter Peptide Sequence** 输入序列，或点击 **Examples** 示例按钮，或上传 **FASTA 文件**。
2. 点击 **Start Analysis**。
3. 页面会把每个被预测为有活性的菌株以**绿色 "Positive prediction"** 提示条列出（如 *E. coli*、*S. aureus* 等）。
4. 若没有任何菌株被预测为有活性，则显示**黄色**提示（"No positive activity labels were detected."）。
5. 输入或服务器错误以**红色**提示条显示。

### 5. 数据集下载（`/download`）

用于获取本研究使用的抗菌肽数据集。页面提供三个下载渠道：

- **Local Server（本地服务器）**——由平台服务器实时打包并下载。
  - **Full Dataset (ZIP)**——完整的 `AMP-dataset`。
  - **Balanced Dataset**——类别平衡的数据划分。
  - **Original Dataset**——原始（未平衡）数据。
  - 若服务器上某数据集不可用，对应按钮将被禁用并显示警告。
- **GitHub Mirror（GitHub 镜像）**——托管于 GitHub 的数据集链接（`https://github.com/niceffking/GicAMPS`）。
- **Baidu Netdisk（百度网盘）**——面向中国大陆用户的加速下载镜像（提取码：`9757`）。

页面还列出了**数据集内容**（平衡版 vs 原始版、各 fold 划分、文件命名）与**下载提示**（下载慢时请切换镜像；ZIP 打包需要短暂等待属正常现象；商业使用或再分发前请先联系研究团队）。

### 6. 联系方式（`/contact`）

用于联系研究团队。

- 展示 **Research Team** 区块，包含完整作者列表、单位与联系邮箱。
- 提供 **Leave a Message** 留言表单，含 **Name**、**Email**、**Message** 字段。填写后点击 **Submit**，将显示提交成功提示（"Submission successful…"）。

---

## 环境依赖（可选，仅用于自行部署）

使用在线平台**无需**以下环境。以下依赖仅在您选择在本地运行本仓库时才需要。

```
python >= 3.9
torch
transformers                 # 加载 Mistral-Peptide
flask                        # Web 服务
numpy, pandas
scikit-learn
xgboost, lightgbm, catboost  # 集成分类模型
joblib
biopython                    # 理化性质计算 (Bio.SeqUtils)
tqdm
```

安装示例：

```bash
pip install torch transformers flask numpy pandas scikit-learn xgboost lightgbm catboost joblib biopython tqdm
```

---

## 文件结构

```
GicAMPS/
├── README.md                          # 项目说明文档（英文）
├── README_zh.md                       # 项目说明文档（中文，本文件）
│
├── AMP-dataset/                       # 抗菌肽数据集
│   ├── create_tsv.py                  # 将 .fa 序列转为 k-mer 切分的 .tsv 训练格式
│   ├── Balanced_dataset/              # 平衡数据集
│   │   ├── all_data/                  # 全量数据池：AMP.fa / NAMP.fa
│   │   ├── AMPScan/  Bi-LSTM/  MAMP/  iAMP/   # 不同来源子集
│   │   └── fold0/ ~ fold4/            # 5 折交叉验证划分
│   │       └── AMP_tr.fa, AMP_te.fa, NAMP_tr.fa, NAMP_te.fa
│   │
│   └── Ori_dataset/                   # 原始（未平衡）数据集，目录结构同上
│       └── fold0/balance.py           # 对负样本下采样，使训练集正负平衡
│
├── models/                            # 模型结构定义（生成模型）
│   ├── models_onehot.py               # CVAE（Encoder/Decoder）序列级条件生成模型
│   ├── models_trans.py                # 另一版 CVAE（基于整体特征向量）
│   └── train_test_epoch.py            # 训练循环、模型保存、独热编码解码为氨基酸序列
│
├── models_saved/                      # 生成模型与二分类模型权重
│   ├── best_model.pth                 # 最佳 CVAE 生成模型
│   ├── model_epoch_9901.pth           # 训练过程中保存的某一轮模型
│   └── voting_models_mistral.joblib   # 基于 Mistral 嵌入特征的二分类投票模型
│
├── model_saved_max_upsampling_3/      # 多标签分类模型（3 个基模型）
│   ├── model_0.joblib
│   ├── model_1.joblib
│   └── model_2.joblib
│
├── GRAMPA/
│   └── grampa.csv                     # GRAMPA 数据集（CSV）
│
└── ZBYAMP/
    ├── positive_all_merged.faste      # 阳性（抗菌肽）合并序列（FASTA）
    └── negative_all_merged.faste      # 阴性（非抗菌肽）合并序列（FASTA）
```

---

## 关键文件说明

### 模型定义

- **models/models_onehot.py**——序列级条件变分自编码器（CVAE），输入为独热编码序列 + 菌种条件向量，用于生成抗菌肽。
- **models/models_trans.py**——另一版本的 CVAE，直接以整体特征向量作为输入。
- **models/train_test_epoch.py**——提供 `train` 训练循环（含验证、定期保存、最优模型保存、可视化）及 `decode_one_hot_amp` 将独热输出解码为氨基酸序列。氨基酸映射为 `ACDEFGHIKLMNPQRSTVWY + X`。

### 数据与权重

- **AMP-dataset/**——包含平衡与原始两套数据集，按来源（`AMPScan`、`Bi-LSTM`、`MAMP`、`iAMP`）与 `fold0–4` 交叉验证折划分，文件以 FASTA 格式（`AMP_tr/te.fa`、`NAMP_tr/te.fa`）组织。
- **models_saved/、model_saved_max_upsampling_3/**——训练完成的权重文件（`.pth` / `.joblib`），供 Web 端直接推理。
- **Mistral-Peptide-v1-422M**——预训练肽语言模型（约 422M 参数，基于 Mixtral 简化而来），用于序列嵌入特征提取。

---

## 作者信息

**Yun Zuo¹\*, Zhihao Liu¹, Bangyi Zhang², Zhaohong Deng¹, Hongwei Yin³, Xiangxiang Zeng²\*, Anjing Zhao⁴\***

1. School of Artificial Intelligence and Computer Science, Jiangnan University and Engineering Research Center of Intelligent Technology for Healthcare, Ministry of Education, Wuxi 214122, China.
2. College of Computer Science and Electronic Engineering, Hunan University, Changsha 410082, China.
3. Neurovascular Center, the First Affiliated Hospital of Naval Military Medical University, Shanghai, 200000, China.
4. Department of Oncology, the First Affiliated Hospital of Naval Military Medical University, Shanghai, 200000, China.

\* To whom correspondence should be addressed.

**Contact:** zuoyun@jiangnan.edu.cn, xzeng@hnu.edu.cn, dr_zhaoaj@smmu.edu.cn
