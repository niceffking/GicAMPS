# GicAMPS

面向抗菌肽（Antimicrobial Peptides, AMPs）的「条件生成 + 活性判别 + 抗菌谱预测」一体化项目，并提供 Flask Web 平台。

三条功能线路：

1. **生成**：以病原菌为条件变量的条件变分自编码器（CVAE），采样生成候选抗菌肽序列；
2. **二分类判别**：判断一条肽是否具有抗菌活性；
3. **多标签抗菌谱预测**：预测一条肽对 6 株重点病原/条件致病菌的活性组合。

判别目标菌：`E. coli`（大肠杆菌）、`S. aureus`（金黄色葡萄球菌）、`P. aeruginosa`（铜绿假单胞菌）、`C. albicans`（白色念珠菌）、`B. subtilis`（枯草芽孢杆菌）、`S. epidermidis`（表皮葡萄球菌）。

---

## 目录结构

```
GicAMPS-main/
├── models/                            # CVAE 模型定义与训练/解码工具
├── models_saved/                      # CVAE 权重 + 语言模型嵌入集成分类器
├── model_saved_max_upsampling_3/      # 抗菌谱多标签模型
├── GRAMPA/                            # 病原菌 MIC 活性记录表
├── ZBYAMP/                            # 抗菌肽 / 非抗菌蛋白语料
├── 抗菌肽数据集/                        # 公开二分类基准数据集与预处理脚本
└── AMP-web项目/web_local/              # 完整可运行的 Web 应用（含全部模型与依赖）
```

> `models/`、`models_saved/`、`model_saved_max_upsampling_3/` 与 `AMP-web项目/web_local/` 下的同名目录互为副本。**实际运行请使用 `AMP-web项目/web_local/`**，顶层目录为算法与权重的抽取版本。

---

## 各目录与文件说明

### `models/`

| 文件 | 用途 |
| --- | --- |
| `models_onehot.py` | CVAE 的 `Encoder` / `Decoder` / `CVAE` 网络定义（独热序列输入，展平全连接） |
| `models_trans.py` | CVAE 的逐位置 / token 级变体，面向已嵌入化的输入 |
| `train_test_epoch.py` | 训练循环（含最优模型与检查点保存），以及独热 → 氨基酸序列的解码函数 |

### `models_saved/`

| 文件 | 用途 |
| --- | --- |
| `best_model.pth` | CVAE 最优权重（按验证集损失选出），Web 端生成肽时加载 |
| `model_epoch_9901.pth` | CVAE 训练后期检查点 |
| `voting_models_mistral.joblib` | 基于肽语言模型嵌入的集成分类器（抗菌活性二分类） |

顶层 `models_saved/` 不含 `voting_models_traditional.joblib`，该文件在 `AMP-web项目/web_local/models_saved/` 下。

### `AMP-web项目/web_local/models_saved/`

| 文件 | 用途 |
| --- | --- |
| `best_model.pth` | 同上，CVAE 权重 |
| `voting_models_mistral.joblib` | 语言模型嵌入线路的集成分类器 |
| `voting_models_traditional.joblib` | 传统理化/组成特征线路的集成分类器 |

### `model_saved_max_upsampling_3/`

| 文件 | 用途 |
| --- | --- |
| `model_0.joblib` · `model_1.joblib` · `model_2.joblib` | 抗菌谱多标签预测模型，预测一条肽对上述 6 株菌的活性组合；三个模型按位投票 |

目录名中的 `max_upsampling_3` 指负样本上采样配置。

### `GRAMPA/`

| 文件 | 用途 |
| --- | --- |
| `grampa.csv` | 病原菌抗菌活性定量表，51,345 条记录，覆盖 766 类菌、2,351 个菌株 |

字段：`sequence`、`bacterium`、`strain`、`value`（活性强度，−log₁₀(MIC/µM)）、`unit`（均为 `uM`）、`modifications`、`is_modified`、`has_unusual_modification`、`has_cterminal_amidation`、`database`、`url_source`。数据来源包括 DBAASP、DRAMP、YADAMP、APD、DADP。

本项目的条件标签与抗菌谱监督信号来自该表。

### `ZBYAMP/`

| 文件 | 用途 |
| --- | --- |
| `positive_all_merged.faste` | 抗菌肽（阳性）序列集合，5,943 条 |
| `negative_all_merged.faste` | 非抗菌蛋白（阴性）序列集合，3,245 条 |

序列 ID 形如 `>APD3_00719|1`、`>uniprot_P20658|0`，竖线后即二分类标签。阳性集主要来自 APD3、DRAMP、LAMP、AMPfun、CAMPSQ、ADAM、dbAMP、AVP 等数据库；阴性集来自 UniProt 与 repoPD。

### `抗菌肽数据集/`

公开抗菌肽二分类基准数据集，按「4 个已发表基准 + 5 折交叉验证」组织。

| 路径 | 内容 |
| --- | --- |
| `Ori_dataset/` | 原始版本，负样本数量明显多于正样本 |
| `Balanced_dataset/` | 负样本下采样后的平衡版本（正负 1:1） |
| `create_tsv.py` | 将 FASTA 转换为 k-mer（k = 1–4）TSV 语料的脚本 |
| `Ori_dataset/fold0/balance.py` | 负样本随机下采样到与正样本等量的脚本 |

子目录与文件命名：

| 子目录 | 说明 |
| --- | --- |
| `AMPScan/` · `Bi-LSTM/` · `iAMP/` · `MAMP/` | 四个已发表的抗菌肽预测基准各自的数据划分 |
| `fold0/` – `fold4/` | 5 折交叉验证划分 |
| `all_data/`（仅 Balanced 侧） | 上述四个基准合并后的总表 |

每个子目录下含四类 FASTA：`AMP_tr.fa`（抗菌肽训练集）、`AMP_te.fa`（抗菌肽测试集）、`NAMP_tr.fa`（非抗菌肽训练集）、`NAMP_te.fa`（非抗菌肽测试集）。`Ori_dataset/Bi-LSTM/` 与 `Balanced_dataset/all_data/` 使用不带后缀的 `AMP.fa` / `NAMP.fa`。

### `AMP-web项目/web_local/`

| 路径 | 用途 |
| --- | --- |
| `app.py` | Flask 应用入口，提供三个功能页面与推理接口 |
| `final_model.py` | 特征提取与集成模型加载、推理封装 |
| `final_model.ipynb` | 判别模型训练与分析 notebooks |
| `new_amp.py` | 批量生成候选肽并导出 CSV 的脚本 |
| `base/loss.py` | CVAE 损失函数 |
| `models/` | CVAE 网络与训练/解码工具（同顶层副本） |
| `models_saved/` | CVAE 权重与两套集成分类器 |
| `model_saved_max_upsampling_3/` | 抗菌谱多标签模型 |
| `mistral_peptide/` | 微调后的肽语言模型主干（Mistral-Peptide-v1-422M，safetensors + tokenizer） |
| `templates/` | 页面模板：`index` / `generator` / `binary_classification` / `multi_label` / `contact` |
| `static/` | 前端资源：Bootstrap、`style.css`、`main.js`、流程示意图 `image/Figure1.png` |

---

## 快速开始

### 环境

Python 3.9 或 3.10。

```bash
pip install torch numpy pandas scikit-learn xgboost lightgbm catboost joblib \
            transformers tqdm biopython flask
```

### 启动 Web 平台

```bash
cd AMP-web项目/web_local
python app.py
```

浏览器打开 `http://127.0.0.1:5000`。首页展示技术流程图与三个功能入口：

| 页面 | 使用方式 |
| --- | --- |
| `/generator` | 填写要生成的肽数量（1–50），返回生成序列及其对应的假定活性菌 |
| `/binary_classification` | 输入一条氨基酸序列，返回是否具有抗菌活性及置信度 |
| `/multi_label` | 输入一条氨基酸序列，返回对 6 株菌各自的活性判定（`active` 真/假） |
| `/contact` | 课题组信息与留言页面 |

### 批量生成候选肽

```bash
cd AMP-web项目/web_local
python new_amp.py
```

生成 20,000 条候选肽，输出到 `results/generated_sequences20000.csv`（需先创建 `results/` 目录）。每行含 `sequence`、`label`、`binary_label`，其中 `binary_label` 形如 `>101000`，表示该序列对应的 6 株菌活性组合。

生成序列建议再经判别页面或 `final_model.py` 复核活性，并结合湿实验验证。

### 数据集预处理

```bash
cd 抗菌肽数据集
python create_tsv.py                    # 需先创建 {1,2,3,4}kmer_tsv_data/<Subset>/ 目录
python Ori_dataset/fold0/balance.py     # 就地覆写该 fold 的 NAMP_tr.fa
```

---

## 作者

**Yun Zuo¹\*, Zhihao Liu¹, Bangyi Zhang², Zhaohong Deng¹, Hongwei Yin³, Xiangxiang Zeng²\*, Anjing Zhao⁴\***

¹ School of Artificial Intelligence and Computer Science, Jiangnan University and Engineering Research Center of Intelligent Technology for Healthcare, Ministry of Education, Wuxi 214122, China  
² College of Computer Science and Electronic Engineering, Hunan University, Changsha 410082, China  
³ Neurovascular Center, the First Affiliated Hospital of Naval Military Medical University, Shanghai 200000, China  
⁴ Department of Oncology, the First Affiliated Hospital of Naval Military Medical University, Shanghai 200000, China  

\* 通讯作者

联系方式：zuoyun@jiangnan.edu.cn · xzeng@hnu.edu.cn · dr_zhaoaj@smmu.edu.cn

---

## 数据来源与致谢

- `GRAMPA/grampa.csv`：GRAMPA 抗菌肽活性数据，原始记录来自 DBAASP、DRAMP、YADAMP、APD、DADP；
- `抗菌肽数据集/`：AMPScan、Bi-LSTM、iAMP、MAMP 四个公开抗菌肽预测基准的原始数据划分；
- `ZBYAMP/`：抗菌肽阳性集来自 APD3、DRAMP、LAMP、AMPfun、CAMPSQ、ADAM、dbAMP、AVP 等数据库，阴性集来自 UniProt 与 repoPD；
- `mistral_peptide/`：主干模型基于 `RaphaelMourad/Mistral-Peptide-v1-422M` 微调得到。

仓库内未提供 `LICENSE` 文件，使用前请确认各上游数据集与模型的许可条款。
