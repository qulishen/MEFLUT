# MEFLUT 优化版本：可直接训练的代码库

**这是一个非官方的代码库。（但可以直接用于训练）**

[🇺🇸 English Version](./README-en.md)

## [ICCV 2023] MEFLUT: Unsupervised 1D Lookup Tables for Multi-exposure Image Fusion [论文](https://arxiv.org/abs/2309.11847)

## 🚀 流程

![流程图](./assets/pipeline.png)

## 📖 使用方法
### 🛠 环境要求

此代码在以下环境下开发：

* Python 3.7.10
* Pytorch 1.12.1
* torchvision 0.13.1
* CUDA 10.0，运行于 Ubuntu 18.04

强烈建议使用 Anaconda 来确保可以获得与我们相同的结果。

安装所需依赖：

```bash
conda create -n meflut  python=3.7.10
conda activate meflut
pip install -r requirements.txt
```

### 📂 下载 SICE 数据集并放置于根目录

[Google Drive](https://drive.google.com/file/u/0/d/1HiLtYiyT9R7dR9DRTLRlUUrAicC4zzWN/view?pli=1)
```
|--MEFLUT
|  |--SICE
|  |  |--Dataset_Part1
...
```
### 🔄 转换 SICE 数据集为可处理格式

```
1. cd data_utils
2. python data_selection.py
3. cd ../train_processed
4. 创建一个名为 "train.txt" 的文件，包含训练索引，例如：
    1
    2
    3
    ...
    360
```
**注意：main.py 中的 --n_frames 参数应与 data_selection.py 中的帧数一致。**

### 🔄 转换 MEFLUT 数据集为可处理格式

对 [MEFLUT 数据集](https://huggingface.co/datasets/peterJing/MEFLUT/tree/main) 执行相同操作。

### 🏋️ 训练
```
1. cd MEFLUT
2. python main.py --status 1dluts_train 
```

### 🧪 测试
```
1. cd MEFLUT
2. python main.py --status 1dluts_eval
```

## 🙏 致谢

此项目基于 [MEFLUT](https://github.com/Hedlen/MEFLUT) 的优化。

