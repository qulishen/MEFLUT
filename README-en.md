# MEFLUT Optimized Version: Ready-to-Train Code Repository

**This is an unofficial repository. (But can be directly used for training)**

## [ICCV 2023] MEFLUT: Unsupervised 1D Lookup Tables for Multi-exposure Image Fusion [Paper](https://arxiv.org/abs/2309.11847)

[🇨🇳 中文版](./README.md)

## 🚀 Pipeline

![pipeline](./assets/pipeline.png)

## 📖 Usage
### 🛠 Requirements

This code is developed under:

* Python 3.7.10
* Pytorch 1.12.1
* torchvision 0.13.1
* CUDA 10.0 on Ubuntu 18.04

We strongly recommend using Anaconda to ensure you can get the same results as us. 

Install the required dependencies:

```bash
conda create -n meflut  python=3.7.10
conda activate meflut
pip install -r requirements.txt
```

### 📂 Download SICE and place in root

[Google Drive](https://drive.google.com/file/u/0/d/1HiLtYiyT9R7dR9DRTLRlUUrAicC4zzWN/view?pli=1)
```
|--MEFLUT
|  |--SICE
|  |  |--Dataset_Part1
...
```
### 🔄 Convert SICE to Proceed SICE

```
1. cd data_utils
2. python data_selection.py
3. cd ../train_processed
4. Create a file "train.txt" containing the index for training like:
    1
    2
    3
    ...
    360
```
**Note: --n_frames in main.py should be the same frames as the data_selection.py.**

### 🔄 Convert MEFLUT dataset to Proceed

The same operation for [MEFLUT dataset](https://huggingface.co/datasets/peterJing/MEFLUT/tree/main)

### 🏋️ Training
```
1. cd MEFLUT
2. python main.py --status 1dluts_train 
```

### 🧪 Testing
```
1. cd MEFLUT
2. python main.py --status 1dluts_eval
```

## 🙏 Acknowledgement

This project is based on the optimization of [MEFLUT](https://github.com/Hedlen/MEFLUT).

---
