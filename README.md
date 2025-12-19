# MEFLUT Optimized Version: Ready-to-Train Code Repository

**This is an unofficial repository. (But can be directly used for training)**

## [ICCV 2023] MEFLUT: Unsupervised 1D Lookup Tables for Multi-exposure Image Fusion [Paper](https://arxiv.org/abs/2309.11847)

## Abstract

In this paper, we introduce a new approach for high-quality multi-exposure image fusion (MEF). We show that the fusion weights of an exposure can be encoded into a 1D lookup table (LUT), which takes pixel intensity value as input and produces fusion weight as output. We learn one 1D LUT for each exposure, then all the pixels from different exposures can query 1D LUT of that exposure independently for high-quality and efficient fusion. Specifically, to learn these 1D LUTs, we involve attention mechanism in various dimensions including frame, channel and spatial ones into the MEF task so as to bring us significant quality improvement over the state-of-the-art (SOTA). In addition, we collect a new MEF dataset consisting of 960 samples, 155 of which are manually tuned by professionals as ground-truth for evaluation. Our network is trained by this dataset in an unsupervised manner. Extensive experiments are conducted to demonstrate the effectiveness of all the newly proposed components, and results show that our approach outperforms the SOTA in our and another representative dataset SICE, both qualitatively and quantitatively. Moreover, our 1D LUT approach takes less than 4ms to run a 4K image on a PC GPU. Given its high quality, efficiency and robustness, our method has been shipped into millions of Android mobiles across multiple brands world-wide.

## Pipeline

![pipeline](./assets/pipeline.png)

## Usage
### Requirements

This code is developed under 

* Python 3.7.10
* Pytorch 1.12.1
* torchvision 0.13.1
* CUDA 10.0 on Ubuntu 18.04

We strongly recommend you using anaconda to ensure you can get the same results as us. 

Install the require dependencies:

```bash
conda create -n meflut  python=3.7.10
conda activate meflut
pip install -r requirements.txt
```

## Usage

### Download SICE and place in root

[Google Drive](https://drive.google.com/file/u/0/d/1HiLtYiyT9R7dR9DRTLRlUUrAicC4zzWN/view?pli=1)
```
|--MEFLUT
|  |--SICE
|  |  |--Dataset_Part1
...
```
### Convert SICE to Proceed SICE

```
1. cd data_utils
2. python data_selection.py
3. cd ../train_processed
4. make a file "train.txt" containing the index for training like
    1
    2
    3
    ...
    360
```
**Note: --n_frames in main.py should be the same frames as the data_selection.py.**

### Convert MEFLUT dataset to Proceed

The same operation for [MEFLUT dataset](https://huggingface.co/datasets/peterJing/MEFLUT/tree/main)

### Training
```
1. cd MEFLUT
2. python main.py --status 1dluts_train 
```

### Testing
```
1. cd MEFLUT
2. python main.py --status 1dluts_eval
```



