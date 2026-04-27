# 🌺 基于ResNet的花卉图像分类系统 (Flower Classification)

## 📖 项目简介
本项目基于 PyTorch 框架，实现了对花卉数据集（如雏菊、蒲公英、玫瑰、向日葵、郁金香）的图像分类。通过迁移学习（Transfer Learning），在预训练的 ResNet/MobileNet 模型基础上进行微调，实现了高效、准确的图像识别。

## 🚀 技术栈
* Python 3.x
* PyTorch & Torchvision
* Matplotlib (数据可视化)

## 🛠️ 快速开始
1. **安装依赖**：`pip install -r requirements.txt`
2. **准备数据**：将花卉数据集解压至 `data/` 目录。
3. **开始训练**：运行 `python train.py`，模型权重将保存在 `weights/` 目录下。
4. **单张预测**：运行 `python predict.py`。


