import torchvision.models as models

# 加载权重信息
weights = models.ResNet34_Weights.DEFAULT
print(weights.transforms())