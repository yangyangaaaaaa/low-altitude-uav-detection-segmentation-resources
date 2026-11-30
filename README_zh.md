# 低空无人机目标检测与分割研究综述：方法、数据集与评价指标开放资源
> 面向《低空无人机的目标检测与分割研究综述》的中文资源导航。主页直接列出综述中出现的方法、数据集、论文和评价指标入口，便于按任务快速查找。
本项目整理目标检测、目标分割、三维目标检测和多模态感知相关资源。方法名称按综述表格合并同一论文的配置后缀；数据集条目补充多个可访问入口和简要说明；评价指标提供常用实现或评测协议入口。项目只提供链接和索引，不打包第三方数据、代码、模型权重或论文全文。
如果资源页面对你的研究有帮助，欢迎在项目页面 Star，并通过 Issue 或 Pull Request 提交新的入口或纠正链接。
## 快速导航

- [资源概况](#资源概况)
- [精选入口](#精选入口)
- [方法与模型](#方法与模型)
- [数据集与基准](#数据集与基准)
- [评价指标与评测代码](#评价指标与评测代码)
- [论文索引](#论文索引)
- [文件说明](#文件说明)
## 资源概况

| 类别 | 条目数 | 内容 |
| :--- | ---: | :--- |
| 方法与模型 | 85 | 按手工特征、双阶段、单阶段、Transformer、轻量化、场景适配、分割和三维检测分类 |
| 数据集与基准 | 26 | 检测、跟踪、计数、分割、红外、多模态与灾害场景数据资源 |
| 评价指标 | 20 | 检测、分割、三维检测、跟踪、计数和部署效率指标 |
| 参考文献索引 | 213 | 综述文后参考文献及 DOI/论文入口 |

链接列中的“—”表示当前条目未提供直接入口；论文和数据集名称仍保留，便于按名称和论文线索继续检索。
## 精选入口

| 资源 | 类型 | 论文 | 项目/数据入口 |
| :--- | :--- | :--- | :--- |
| VisDrone | 数据集/基准 | [论文](https://doi.org/10.1109/ICCVW54120.2021.00319) | [项目/数据](https://github.com/VisDrone/VisDrone-Dataset) |
| UAVDT | 数据集/基准 | — | [项目/数据](https://sites.google.com/view/grli-uavdt/) |
| DroneVehicle | 数据集/基准 | [论文](https://doi.org/10.1109/TCSVT.2022.3168279) | [项目/数据](https://github.com/VisDrone/DroneVehicle) |
| UAV-DETR | 方法/模型 | [论文](https://doi.org/10.3390/s25154582) | [项目/数据](https://github.com/ValiantDiligent/UAV-DETR) |
| ZoomInNet | 方法/模型 | [论文](https://www.mdpi.com/2072-4292/13/6/1198) | [项目/数据](https://github.com/HATFormer/ZoomInNet-cross-scale-distillation) |
| FBRT-YOLO | 方法/模型 | [论文](https://doi.org/10.1609/aaai.v39i8.32937) | [项目/数据](https://github.com/CRONAlDO7531/FCM-FBRT-YOLO) |
| HIT-UAV | 数据集/基准 | [论文](https://doi.org/10.1038/s41597-023-02066-6) | [项目/数据](https://github.com/suojiashun/HIT-UAV-Infrared-Thermal-Dataset) |
| UAVid | 数据集/基准 | [论文](https://doi.org/10.1016/j.isprsjprs.2020.05.009) | [项目/数据](https://uavid.nl/) |

## 方法与模型

方法名称中的斜线表示同一论文或同一方法的常见写法/配置已合并。

### 手工特征与浅层检测

| 方法/模型 | 论文题名 | 关键词 | 论文入口 | 代码或项目入口 |
| :--- | :--- | :--- | :--- | :--- |
| VJ Det | Rapid object detection using a boosted cascade of simple features | 手工特征；级联分类器；目标检测 | [论文](https://doi.org/10.1109/CVPR.2001.990517) | — |
| HOG Det / HOG+SVM hybrid detector / HOG+SVM palm-tree detector | Histograms of oriented gradients for human detection | 手工特征；HOG；SVM；目标检测 | [论文](https://doi.org/10.1109/CVPR.2005.177) | — |
| DPM | A discriminatively trained, multiscale, deformable part model | 手工特征；可变形部件模型；目标检测 | [论文](https://doi.org/10.1109/CVPR.2008.4587597) | — |
| ORB | ORB: An efficient alternative to SIFT or SURF | 局部特征；关键点；目标检测 | [论文](https://doi.org/10.1109/ICCV.2011.6126544) | — |
| SSCBOW | Automatic target detection in high-resolution remote sensing images using spatial sparse coding bag-of-words model | 稀疏编码；词袋模型；遥感检测 | [论文](https://doi.org/10.1109/LGRS.2011.2161569) | — |
| COPD | Multiclass geospatial object detection and geographic image classification based on collection of part detectors | 手工特征；部件检测；遥感目标检测 | [论文 DOI](https://doi.org/10.1016/j.isprsjprs.2014.10.002) | — |
| Multi-Cue | Multi-Cue Vehicle Detection for Semantic Video Compression in Georegistered Aerial Videos | 多线索融合；航空视频；车辆检测 | [论文预印本](https://arxiv.org/abs/1907.01176) | — |
| 3D-Teacher | A 3D teacher for car detection in aerial images | 三维几何；车辆检测；航空图像 | [论文](https://doi.org/10.1109/ICCV.2007.4408834) | — |
| SIFT-SVM | A SIFT-SVM method for detecting cars in UAV images | SIFT；SVM；车辆检测；无人机 | [论文](https://doi.org/10.1109/IGARSS.2012.6352585) | — |
| Top-down HOG | — | HOG；俯视视角；目标检测 | — | — |
| GPR | — | 高斯过程回归；目标检测 | — | — |
### 双阶段检测

| 方法/模型 | 论文题名 | 关键词 | 论文入口 | 代码或项目入口 |
| :--- | :--- | :--- | :--- | :--- |
| Fast R-CNN | Fast R-CNN | 双阶段；区域检测；目标检测 | [论文](https://doi.org/10.1109/ICCV.2015.169) | — |
| SPP-Net | Spatial pyramid pooling in deep convolutional networks for visual recognition | 空间金字塔池化；双阶段检测 | [论文](https://doi.org/10.1109/TPAMI.2015.2389824) | — |
| Mask R-CNN | Mask R-CNN | 实例分割；双阶段检测 | [论文](https://doi.org/10.1109/ICCV.2017.322) | [代码/项目](https://github.com/facebookresearch/detectron2) |
| Cascade R-CNN | Cascade R-CNN: Delving into high quality object detection | 级联检测；双阶段 | [论文](https://doi.org/10.1109/CVPR.2018.00644) | [代码/项目](https://github.com/open-mmlab/mmdetection) |
| Libra R-CNN | Libra R-CNN: Towards balanced learning for object detection | 平衡学习；双阶段 | [论文](https://doi.org/10.1109/CVPR.2019.00091) | [代码/项目](https://github.com/open-mmlab/mmdetection) |
| Relation Net++ | — | 关系建模；目标检测 | — | — |
| AugFPN | — | 特征金字塔；双阶段检测 | — | — |
| HODet | HODet: A new detector for arbitrary-oriented rectangular object in optical remote sensing imagery | 任意方向；旋转目标；遥感 | [论文](https://doi.org/10.1109/JSTARS.2024.3349596) | — |
| HOFA-Net | HOFA-Net: A high-order feature association network for dense object detection in remote sensing | 高阶特征关联；密集目标；遥感 | [论文](https://doi.org/10.1109/JSTARS.2023.3335288) | — |
### 单阶段检测

| 方法/模型 | 论文题名 | 关键词 | 论文入口 | 代码或项目入口 |
| :--- | :--- | :--- | :--- | :--- |
| OverFeat | OverFeat: Integrated recognition, localization and detection using convolutional networks | 卷积网络；单阶段检测 | [论文](https://arxiv.org/abs/1312.6229) | — |
| YOLO | You only look once: Unified, real-time object detection | YOLO；实时检测；单阶段 | [论文](https://doi.org/10.1109/CVPR.2016.91) | [代码/项目](https://github.com/ultralytics/ultralytics) |
| Scaled-YOLOv4 | Scaled-YOLOv4: Scaling cross stage partial network | YOLO；网络缩放；实时检测 | [论文](https://doi.org/10.1109/CVPR46437.2021.01283) | [代码/项目](https://github.com/WongKinYiu/ScaledYOLOv4) |
| SSD | SSD: Single shot MultiBox detector | 单阶段；多尺度；锚框 | [论文](https://doi.org/10.1007/978-3-319-46448-0_2) | [代码/项目](https://github.com/weiliu89/caffe/tree/ss) |
| RetinaNet | Focal Loss for Dense Object Detection | 单阶段；Focal Loss；密集检测 | [论文](https://arxiv.org/abs/1708.02002) | [代码/项目](https://github.com/facebookresearch/detectron2) |
| CornerNet | CornerNet: Detecting objects as paired keypoints | 关键点；单阶段检测 | [论文](https://doi.org/10.1007/978-3-030-01264-9_45) | [代码/项目](https://github.com/princeton-vl/CornerNet) |
| EfficientDet | EfficientDet: Scalable and efficient object detection | 高效检测；BiFPN | [论文](https://doi.org/10.1109/CVPR42600.2020.01079) | [代码/项目](https://github.com/google/automl/tree/master/efficientdet) |
| MFCANet | MFCANet: Multiscale feature context aggregation network for oriented object detection in remote-sensing images | 多尺度；上下文聚合；旋转目标 | [论文](https://doi.org/10.1109/ACCESS.2024.3381539) | — |
| YOLO-SPD | YOLO-SPD: Tiny objects localization on remote sensing based on You Only Look Once and Space-to-Depth convolution | 微小目标；Space-to-Depth；YOLO | [论文](https://doi.org/10.1109/ICCE59016.2024.10444386) | — |
| STODNet | STODNet: Sparse convolution for super tiny object detection from remote sensing image | 超小目标；稀疏卷积 | [论文](https://doi.org/10.1109/IGARSS53475.2024.10641910) | — |
| CSD-E | — | 单阶段；无人机检测 | — | — |
### Transformer检测

| 方法/模型 | 论文题名 | 关键词 | 论文入口 | 代码或项目入口 |
| :--- | :--- | :--- | :--- | :--- |
| DETR | End-to-end object detection with transformers | Transformer；端到端检测 | [论文](https://doi.org/10.1007/978-3-030-58452-8_13) | [代码/项目](https://github.com/facebookresearch/detr) |
| Deformable DETR | Deformable DETR: Deformable Transformers for End-to-End Object Detection | Transformer；可变形注意力；小目标 | [论文](https://arxiv.org/abs/2010.04159) | [代码/项目](https://github.com/fundamentalvision/Deformable-DETR) |
| Swin Transformer | Swin Transformer: Hierarchical Vision Transformer using Shifted Windows | Transformer；层次化特征；窗口注意力 | [论文](https://arxiv.org/abs/2103.14030) | [代码/项目](https://github.com/microsoft/Swin-Transformer) |
| ADT-Det | ADT-Det: Adaptive dynamic refined single-stage transformer detector for arbitrary-oriented object detection in satellite optical imagery | Transformer；旋转目标；遥感 | [论文](https://doi.org/10.3390/rs13132623) | — |
| EMO2-DETR | EMO2-DETR: Efficient-matching oriented object detection with transformers | Transformer；高效匹配；旋转目标 | [论文](https://doi.org/10.1109/TGRS.2023.3300154) | — |
| OrientedFormer | OrientedFormer: An end-to-end transformer-based oriented object detector in remote sensing images | Transformer；旋转目标；遥感 | [论文](https://doi.org/10.1109/TGRS.2024.3456240) | — |
| Faster Transformer-DS | Faster Transformer-DS: Multiscale vehicle detection of remote sensing images based on Transformer and distance-scale loss | Transformer；多尺度；车辆检测 | [论文](https://doi.org/10.1109/JSTARS.2023.3335283) | — |
| UAV-DETR | UAV-DETR: An enhanced RT-DETR architecture for efficient small object detection in UAV imagery | 无人机；Transformer；小目标 | [论文](https://doi.org/10.3390/s25154582) | [代码/项目](https://github.com/ValiantDiligent/UAV-DETR) |
### 轻量化检测

| 方法/模型 | 论文题名 | 关键词 | 论文入口 | 代码或项目入口 |
| :--- | :--- | :--- | :--- | :--- |
| ZoomInNet | ZoomInNet: A novel small object detection network for remote sensing images | 轻量化；小目标；跨尺度蒸馏 | [论文](https://www.mdpi.com/2072-4292/13/6/1198) | [代码/项目](https://github.com/HATFormer/ZoomInNet-cross-scale-distillation) |
| KDRNet | — | 知识蒸馏；轻量化；无人机检测 | — | — |
| MJPNet-S | MJPNet-S*: Multistyle joint-perception network with knowledge distillation for drone RGB-thermal crowd density estimation in smart cities | 知识蒸馏；RGB-热红外；人群密度 | [论文](https://doi.org/10.1109/JIOT.2024.3369642) | — |
| FBRT-YOLO | FBRT-YOLO: Faster and better for real-time aerial image detection | 实时检测；航空影像；轻量化 | [论文](https://doi.org/10.1609/aaai.v39i8.32937) | [代码/项目](https://github.com/CRONAlDO7531/FCM-FBRT-YOLO) |
| LWUAVDet | LWUAVDet: A lightweight UAV object detection network on edge devices | 边缘部署；轻量化；无人机 | [论文](https://doi.org/10.1109/JIOT.2024.3388045) | — |
### 遮挡与密集场景

| 方法/模型 | 论文题名 | 关键词 | 论文入口 | 代码或项目入口 |
| :--- | :--- | :--- | :--- | :--- |
| MSOA-Net | Multi-scale and occlusion aware network for vehicle detection and segmentation on UAV aerial images | 遮挡；多尺度；检测与分割 | [论文](https://doi.org/10.3390/rs12111760) | — |
| D-A-Feature Fusion SSD | — | 遮挡；特征融合；SSD | — | — |
| GANet | — | 遮挡；关系建模；无人机检测 | — | — |
### 大视场与分布不均

| 方法/模型 | 论文题名 | 关键词 | 论文入口 | 代码或项目入口 |
| :--- | :--- | :--- | :--- | :--- |
| DMNet | Density map guided object detection in aerial images | 密度图；大视场；小目标 | [论文](https://doi.org/10.1109/CVPRW50498.2020.00103) | — |
| BSSD | — | 大视场；密集目标；单阶段 | — | — |
| PRDet | Pareto refocusing for drone-view object detection | 无人机视角；长尾分布；检测 | [论文](https://doi.org/10.1109/TCSVT.2022.3210207) | — |
| DSHNet | — | 密集目标；多尺度 | — | — |
| ClusDet | Clustered object detection in aerial images | 聚类；大视场；遥感检测 | [论文](https://doi.org/10.1109/ICCV.2019.00840) | — |
| CRENet | — | 密集目标；上下文 | — | — |
| GLSAN | A global-local self-adaptive network for drone-view object detection | 全局局部；自适应；无人机检测 | [论文](https://doi.org/10.1109/TIP.2020.3045636) | — |
| UCGNet | Unsupervised cluster guided object detection in aerial images | 无监督聚类；遥感检测 | [论文](https://doi.org/10.1109/JSTARS.2021.3122152) | — |
### 图像质量增强

| 方法/模型 | 论文题名 | 关键词 | 论文入口 | 代码或项目入口 |
| :--- | :--- | :--- | :--- | :--- |
| LightGAN / LighterGAN | LighterGAN: An illumination enhancement method for urban UAV imagery | 低照度增强；GAN；无人机 | [论文](https://doi.org/10.3390/rs13071371) | — |
| Drone-GAN | — | 图像增强；GAN；无人机 | — | — |
| FFA-Net | FFA-Net: Feature fusion attention network for single image dehazing | 去雾；注意力；图像增强 | [论文](https://doi.org/10.1609/aaai.v34i07.6865) | — |
| PAA | Probabilistic anchor assignment with IoU prediction for object detection | 概率锚框分配；IoU预测 | [论文](https://doi.org/10.1007/978-3-030-58595-2_22) | — |
### 任意方向目标

| 方法/模型 | 论文题名 | 关键词 | 论文入口 | 代码或项目入口 |
| :--- | :--- | :--- | :--- | :--- |
| AARN | Affinity-aware relation network for oriented object detection in aerial images | 旋转目标；关系建模；遥感 | [论文](https://doi.org/10.1007/978-3-031-26348-4_22) | — |
| Oriented R-CNN | Oriented R-CNN for object detection | 旋转目标；双阶段 | [论文](https://doi.org/10.1109/ICCV48922.2021.00350) | — |
| S2A-Net | — | 旋转目标；特征对齐 | — | — |
| R3Det | Refined single-stage detector with feature refinement for rotating object | 旋转目标；单阶段；特征细化 | [论文](https://doi.org/10.1609/aaai.v35i4.16426) | — |
| DCFL | Dynamic coarse-to-fine learning for oriented tiny object detection | 旋转小目标；粗到细学习 | [论文](https://doi.org/10.1109/CVPR52729.2023.00707) | — |
| DAL | Dynamic anchor learning for arbitrary-oriented object detection | 动态锚框；旋转目标 | [论文](https://doi.org/10.1609/aaai.v35i3.16336) | — |
| SASM | Shape-adaptive selection and measurement for oriented object detection | 形状自适应；旋转目标 | [论文](https://doi.org/10.1609/aaai.v36i1.19975) | — |
| CSL | Arbitrary-oriented object detection with circular smooth label | 旋转目标；角度编码 | [论文](https://doi.org/10.1007/978-3-030-58598-3_40) | — |
| GWD | Rethinking rotated object detection with Gaussian Wasserstein distance loss | 旋转目标；高斯 Wasserstein 距离 | [论文](https://proceedings.mlr.press/v139/yang21l.html) | — |
| KLD | Learning high-precision bounding box for rotated object detection via Kullback-Leibler divergence | 旋转目标；KL散度 | [论文](https://proceedings.neurips.cc/paper/2021/hash/7dd0240cd412f5f4c3c9b0f3f3b3e9f6-Abstract.html) | — |
| KRRD | — | 旋转目标；回归损失 | — | — |
### 多模态检测

| 方法/模型 | 论文题名 | 关键词 | 论文入口 | 代码或项目入口 |
| :--- | :--- | :--- | :--- | :--- |
| UA-CMDet | Drone-based RGB-infrared cross-modality vehicle detection via uncertainty-aware learning | RGB-红外；不确定性；车辆检测 | [论文](https://doi.org/10.1109/TCSVT.2022.3168279) | — |
| YOLO-SA | — | RGB-红外；YOLO；多模态 | — | — |
| RTM-UAVDet | RTM-UAVDet: A real-time multimodal UAV detector | 多模态；实时检测；无人机 | [论文](https://doi.org/10.1109/TAES.2024.3446460) | — |
| LPM | Local point matching for collaborative image registration and RGBT anti-UAV tracking | RGBT；配准；反无人机跟踪 | [论文](https://doi.org/10.1007/978-981-97-8858-3_29) | — |
| Deeplomatics | Deeplomatics: A deep-learning based multimodal approach for aerial drone detection and localization | 多模态；声学；无人机定位 | — | — |
| AV-FDTI | AV-FDTI: Audio-visual fusion for drone threat identification | 音视频融合；威胁识别 | [论文](https://doi.org/10.1016/j.jai.2024.06.002) | — |
| PHSI-RTDETR | PHSI-RTDETR: A lightweight infrared small target detection algorithm based on UAV aerial photography | 红外；小目标；轻量化 | [论文](https://doi.org/10.3390/drones8060240) | — |
### 目标分割

| 方法/模型 | 论文题名 | 关键词 | 论文入口 | 代码或项目入口 |
| :--- | :--- | :--- | :--- | :--- |
| SegNet | SegNet: A deep convolutional encoder-decoder architecture for image segmentation | 语义分割；编码器—解码器；无人机 | [论文](https://doi.org/10.1109/TPAMI.2016.2644615) | — |
| U-Net | U-Net: Convolutional networks for biomedical image segmentation | 语义分割；跳跃连接；编码器—解码器 | [论文](https://doi.org/10.1007/978-3-319-24574-4_28) | [代码/项目](https://github.com/milesial/Pytorch-UNet) |
### 三维目标检测

| 方法/模型 | 论文题名 | 关键词 | 论文入口 | 代码或项目入口 |
| :--- | :--- | :--- | :--- | :--- |
| PointNet++ | PointNet++: Deep Hierarchical Feature Learning on Point Sets in a Metric Space | 点云；三维检测；点集 | [论文](https://arxiv.org/abs/1706.02413) | [代码/项目](https://github.com/charlesq34/pointnet2) |
| PointRCNN | PointRCNN: 3D object proposal generation and detection from point cloud | 点云；三维检测；两阶段 | [论文](https://doi.org/10.1109/CVPR.2019.00086) | [代码/项目](https://github.com/sshaoshuai/PointRCNN) |
| VoxelNet | VoxelNet: End-to-end learning for point cloud based 3D object detection | 点云；体素；三维检测 | [论文](https://doi.org/10.1109/CVPR.2018.00472) | [代码/项目](https://github.com/ankitdhall/3dvnet) |
| SECOND | SECOND: Sparsely embedded convolutional detection | 稀疏卷积；体素；三维检测 | [论文](https://doi.org/10.3390/s18103337) | [代码/项目](https://github.com/traveller59/second.pytorch) |
| SA-SSD | Structure aware single-stage 3D object detection from point cloud | 点云；结构感知；三维检测 | [论文](https://doi.org/10.1109/CVPR42600.2020.01189) | [代码/项目](https://github.com/skyhehe123/SA-SSD) |
| PV-RCNN | PV-RCNN: Point-voxel feature set abstraction for 3D object detection | 点云；点体素融合；三维检测 | [论文](https://doi.org/10.1109/CVPR42600.2020.01054) | [代码/项目](https://github.com/open-mmlab/OpenPCDet) |

## 数据集与基准

表格将规模、类别、数据简介和关键词合并为“数据概况”，并将数据入口与代码等资源入口分开列出。数据入口的链接文字具体标注“数据集主页”“官方下载页”或“数据说明预印本”；代码等资源入口的链接文字具体标注“代码仓库”“数据镜像”“评测代码”或“说明页面”。

| 数据集或基准 | 任务方向 | 数据概况（规模、类别、简介与关键词） | 数据入口 | 代码等资源入口 | 论文入口 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| UAV123 | 目标检测与跟踪 | 规模与类别：110000帧；行人、自行车、汽车、船只等；视频跟踪基准<br>简介：UAV视角视频跟踪与检测；包含多种飞行和目标运动场景。<br>关键词：UAV跟踪；视频；目标检测 | [数据集主页](https://data.vision.ee.ethz.ch/cvl/aess/datasets/uav_123/) | [跟踪评测代码与基准配置](https://github.com/Johnsonirene/tracker_benchmark_v1.1) | [论文](https://doi.org/10.1007/978-3-319-46448-0_27) |
| CARPK | 车辆计数 | 规模与类别：1488张；车辆计数<br>简介：面向无人机视角车辆计数，常用于密集车辆计数和定位研究。<br>关键词：车辆计数；无人机；小目标 | [数据集主页](https://www.robots.ox.ac.uk/~vgg/data/carpk/) | [车辆计数基线代码](https://github.com/ekilic/Heatmap-Learner-CNN-for-Object-Counting) | [论文](https://doi.org/10.1109/ICCV.2017.446) |
| VisDrone | 目标检测与跟踪 | 规模与类别：8599张图像及视频序列；10类常见目标<br>简介：无人机视角检测、跟踪、计数和比赛基准，包含遮挡、尺度变化和复杂背景。<br>关键词：目标检测；多目标跟踪；无人机 | [官方数据集主页](https://visdrone.org/visdrone) | [官方数据集仓库、组织说明与相关工具](https://github.com/VisDrone/VisDrone-Dataset) | [论文](https://doi.org/10.1109/ICCVW54120.2021.00319) |
| UAVDT | 车辆检测与跟踪 | 规模与类别：约80000张；汽车、卡车和公共汽车<br>简介：面向无人机视频车辆检测与跟踪的公开基准。<br>关键词：车辆检测；跟踪；视频 | [数据集主页](https://sites.google.com/view/grli-uavdt/) | [数据集镜像与下载说明](https://github.com/dataset-ninja/uavdt) | — |
| DroneSURF | 无人机人脸识别 | 规模与类别：411451张；人脸<br>简介：无人机平台采集的人脸识别基准，论文页面提供数据集定义和实验信息。<br>关键词：人脸识别；无人机；SURF | — | — | [论文](https://doi.org/10.1109/FG.2019.8756593) |
| DroneDeploy | 目标检测、计数与分割 | 规模与类别：约10000张；地面、车辆等<br>简介：DroneDeploy平台及其公开数据说明可用于无人机测绘、检测、计数和分割任务。<br>关键词：测绘；目标检测；分割 | [数据集主页](https://www.dronedeploy.com/) | [无人机分割代码示例](https://github.com/s3nh/drone-deploy-seg) | — |
| DAC-SDC | 低功耗目标检测 | 规模与类别：约150000张；12个大类及95个子类<br>简介：面向无人机应用的低功耗目标检测挑战和基准。<br>关键词：低功耗；边缘部署；目标检测 | — | — | [论文](https://doi.org/10.1109/TPAMI.2019.2932429) |
| AU-Air | 低空交通监视 | 规模与类别：32823张；人、汽车、货车、卡车、摩托车等8类<br>简介：包含可见光、深度、红外和飞行状态信息的多模态低空交通数据集。<br>关键词：多模态；交通监视；无人机 | [数据集主页](https://bozcani.github.io/auair/) | [基于该数据集的检测器实现示例](https://github.com/turgay-yildiz/DETR_based_object_detector) | [论文](https://doi.org/10.1109/ICRA40945.2020.9196845) |
| UVSD4 | 车辆检测与分割 | 规模与类别：5874张；车辆<br>简介：面向低空无人机车辆检测和分割的公开数据资源，条目名称来自综述数据表。<br>关键词：车辆；检测；分割 | — | — | — |
| AeroScapes | 语义分割 | 规模与类别：3269张；建筑物、道路、车辆、行人、树木等<br>简介：无人机航拍语义分割数据集，适合城市道路、建筑和植被场景。<br>关键词：语义分割；城市；无人机 | [数据集仓库](https://github.com/ishann/aeroscapes) | [语义分割训练代码与数据说明](https://github.com/QQ767172261/How-to-train-Deeplabv3-UAV-image-semantic-segmentation-data-set-aeroscapes-data-set-3269-images) | — |
| DroneSeg | 语义分割 | 规模与类别：400张；树木、草等20类<br>简介：面向自然场景无人机图像分割的公开数据资源。<br>关键词：语义分割；植被；无人机 | — | [分割数据处理与训练代码](https://github.com/miquelmarti/DroneSegmentation) | — |
| UAVid | 语义分割 | 规模与类别：300个视频序列；8类城市目标<br>简介：无人机视频语义分割基准，提供高分辨率序列和像素级标注。<br>关键词：视频分割；语义分割；城市 | [官方数据集主页](https://uavid.nl/) | — | [论文](https://doi.org/10.1016/j.isprsjprs.2020.05.009) |
| NITRDrone | 语义分割 | 规模与类别：2000+张；道路、行人和背景等<br>简介：航空图像语义场景理解数据集，包含道路、行人和背景类别。<br>关键词：语义分割；场景理解；无人机 | — | [数据集仓库与使用说明](https://github.com/drone-vision/NITRDrone-Dataset) | — |
| MOHR | 多尺度目标检测 | 规模与类别：10631张；建筑、汽车、卡车、塌陷和洪灾等<br>简介：面向高分辨率无人机影像的多尺度目标检测数据资源，可用于建筑、车辆和灾害场景分析。<br>关键词：多尺度；目标检测；高分辨率无人机影像 | [数据集论文 DOI](https://doi.org/10.1016/j.neucom.2020.08.074) | — | [数据集论文 DOI](https://doi.org/10.1016/j.neucom.2020.08.074) |
| FLAME | 火灾检测 | 规模与类别：47992张；火焰/烟雾<br>简介：无人机航拍林火和火焰检测数据集，论文及代码仓库提供数据说明和基线。<br>关键词：火灾检测；烟雾；无人机 | — | [火灾检测基线代码与数据说明](https://github.com/Benali96/flame-) | [论文](https://doi.org/10.1016/j.comnet.2021.108001) |
| DroneCrowd | 人群检测、跟踪与计数 | 规模与类别：33600张；人群<br>简介：无人机视角人群检测、密度估计、定位和跟踪基准。<br>关键词：人群；计数；跟踪 | — | [人群检测、计数和跟踪代码与数据说明](https://github.com/VisDrone/DroneCrowd) | [论文](https://doi.org/10.1109/CVPR46437.2021.00772) |
| VisDrone2021 | 目标检测 | 规模与类别：10209张；行人、自行车、三轮车等<br>简介：VisDrone 2021目标检测挑战数据和结果。<br>关键词：目标检测；挑战赛；无人机 | [官方数据集主页](https://visdrone.org/visdrone) | [官方数据集仓库、组织说明与相关工具](https://github.com/VisDrone/VisDrone-Dataset) | [论文](https://doi.org/10.1109/ICCVW54120.2021.00319) |
| SeaDronesSee | 海上人员检测 | 规模与类别：约54000张；船、救生衣、游泳者等6类<br>简介：面向海上开放水域人员检测的无人机/海事视觉基准。<br>关键词：海上救援；人员检测；无人机 | [数据集主页](https://seadronessee.cs.uni-tuebingen.de/) | — | [论文](https://doi.org/10.1109/WACV51458.2022.00374) |
| DroneVehicle | RGB—红外车辆检测 | 规模与类别：56878张；汽车、公共汽车、面包车、货车和卡车<br>简介：配对可见光和红外航拍车辆检测数据集，用于跨模态融合和车辆检测。<br>关键词：RGB-红外；车辆检测；多模态 | — | [RGB—红外车辆检测代码与数据说明](https://github.com/VisDrone/DroneVehicle) | [论文](https://doi.org/10.1109/TCSVT.2022.3168279) |
| Manipal-UAV | 小目标人员检测 | 规模与类别：13462张；人员<br>简介：大规模无人机人员检测数据集，重点关注小目标和基准评测。<br>关键词：人员检测；小目标；无人机 | — | [人员检测数据集仓库与下载说明](https://github.com/Akshathakrbhat/Manipal-UAV-Person-Dataset) | [论文](https://doi.org/10.1016/j.isprsjprs.2022.11.008) |
| HIT-UAV | 红外目标检测 | 规模与类别：2898张；行人、自行车、汽车等<br>简介：高空无人机红外热成像检测数据集，包含多类目标和热成像场景。<br>关键词：红外；热成像；目标检测 | — | [红外热成像数据集仓库与下载说明](https://github.com/suojiashun/HIT-UAV-Infrared-Thermal-Dataset) | [论文](https://doi.org/10.1038/s41597-023-02066-6) |
| WAID | 野生动物监测 | 规模与类别：14375张；羊、牛等6类<br>简介：面向无人机野生动物监测与计数的数据集。<br>关键词：野生动物；目标检测；无人机 | [数据集仓库](https://github.com/Xiaohuicui/WAID) | — | [论文 DOI](https://doi.org/10.3390/app131810397) |
| NVD | 车辆检测 | 规模与类别：8450张；车辆；不同雪景天气<br>简介：Nordic Vehicle Dataset，关注雪天和低照度条件下的车辆检测。<br>关键词：车辆检测；雪景；天气变化 | [数据集主页](https://nvd.ltu-ai.dev/Home.html) | — | [论文 DOI](https://doi.org/10.1109/CVPRW59228.2023.00560) |
| DroneSwarms | 反无人机目标检测 | 规模与类别：9109张；无人机<br>简介：面向无人机集群与反无人机识别的数据资源，项目页提供数据集与研究说明。<br>关键词：反无人机；无人机检测；集群 | [项目主页](https://hiyuur.github.io/) | — | [论文预印本](https://arxiv.org/abs/2405.11276) |
| UEMM-Air | 多模态车辆检测 | 规模与类别：约20000张；多场景、多车型<br>简介：面向无人机多模态任务的综合数据资源，涵盖城市、公园等场景和多种车辆。<br>关键词：多模态；车辆检测；无人机 | [数据说明预印本](https://arxiv.org/abs/2406.06230) | — | [论文](https://doi.org/10.48550/arXiv.2406.06230) |
| Boreal Forest Fire | 野火检测与烟雾分割 | 规模与类别：4954张；火灾/烟雾<br>简介：综述表中列出的北方森林火灾检测与烟雾分割数据资源。<br>关键词：野火；烟雾分割；无人机 | — | — | — |

## 评价指标与评测代码

| 指标 | 任务类别 | 中文说明 | 代码或协议入口 | 本包代码 |
| :--- | :--- | :--- | :--- | :--- |
| Precision | 目标检测、跟踪与分类 | 预测为正的样本中真正例所占比例。 | [评测协议/实现](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.precision_score.html) | `evaluation/metrics_utils.py` |
| Recall | 目标检测、跟踪与分类 | 真实正样本中被正确检出的比例。 | [评测协议/实现](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.recall_score.html) | `evaluation/metrics_utils.py` |
| AP | 目标检测 | Precision—Recall曲线下的面积。 | [评测协议/实现](https://cocodataset.org/#detection-eval) | `evaluation/metrics_utils.py` |
| mAP | 目标检测 | 各类别AP的平均值。 | [评测协议/实现](https://cocodataset.org/#detection-eval) | `evaluation/metrics_utils.py` |
| AP50 / AP75 | 目标检测 | 在IoU阈值0.50或0.75下计算的AP。 | [评测协议/实现](https://cocodataset.org/#detection-eval) | `evaluation/metrics_utils.py` |
| AR1 / AR10 | 目标检测 | 每张图像最多保留1个或10个检测结果时的平均召回率。 | [评测协议/实现](https://cocodataset.org/#detection-eval) | `evaluation/metrics_utils.py` |
| IoU | 二维检测与分割 | 预测区域或检测框与真值的交集除以并集。 | [评测协议/实现](https://torchmetrics.readthedocs.io/en/stable/classification/jaccard_index.html) | `evaluation/metrics_utils.py` |
| DSC | 语义/实例分割 | 预测区域与真实区域的Dice相似性系数。 | [评测协议/实现](https://lightning.ai/docs/torchmetrics/stable/segmentation/dice.html) | `evaluation/metrics_utils.py` |
| mIoU | 多类别分割 | 各类别IoU的平均值。 | [评测协议/实现](https://torchmetrics.readthedocs.io/en/stable/classification/jaccard_index.html) | `evaluation/metrics_utils.py` |
| OA / Acc | 分割 | 像素分类正确率。 | [评测协议/实现](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.accuracy_score.html) | `evaluation/metrics_utils.py` |
| AP3D | 三维目标检测 | 在三维空间检测框与真值框上计算IoU并得到的AP。 | [评测协议/实现](https://github.com/open-mmlab/mmdetection3d) | `evaluation/metrics_utils.py` |
| APBEV | 三维目标检测 | 将三维框投影到鸟瞰图后计算IoU并得到的AP。 | [评测协议/实现](https://github.com/open-mmlab/mmdetection3d) | `evaluation/metrics_utils.py` |
| 3D IoU | 三维目标检测 | 三维检测框与真值框的体积交并比。 | [评测协议/实现](https://github.com/open-mmlab/mmdetection3d) | `evaluation/metrics_utils.py` |
| MAE | 计数与回归 | 预测值与真实值绝对误差的平均值。 | [评测协议/实现](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.mean_absolute_error.html) | `evaluation/metrics_utils.py` |
| Success | 目标跟踪 | 基于预测框与真值框重叠率的跟踪成功率/曲线指标。 | [评测协议/实现](https://github.com/visionml/pytracking) | `evaluation/metrics_utils.py` |
| MOTA | 多目标跟踪 | 综合漏检、误检和身份切换的多目标跟踪精度。 | [评测协议/实现](https://motchallenge.net/results/MOT17/) | `evaluation/metrics_utils.py` |
| IDF1 | 多目标跟踪 | 身份一致性F1指标。 | [评测协议/实现](https://motchallenge.net/results/MOT17/) | `evaluation/metrics_utils.py` |
| FPS / 延迟 | 部署效率 | 单位时间处理帧数及单帧推理耗时，应结合硬件和推理协议报告。 | [评测协议/实现](https://github.com/ultralytics/ultralytics) | `evaluation/metrics_utils.py` |
| 参数量 / FLOPs | 部署效率 | 模型参数数量与浮点运算量，用于描述计算规模。 | [评测协议/实现](https://github.com/open-mmlab/mmdetection) | `evaluation/metrics_utils.py` |
| SPL | 导航/具身任务 | 结合路径长度和成功率的导航效率指标。 | [评测协议/实现](https://aihabitat.org/challenge/) | `evaluation/metrics_utils.py` |

本包示例代码位于 `evaluation/metrics_utils.py`，可用 Python 直接运行。目标检测、跟踪和三维检测的正式结果应使用相应数据集或论文规定的评测脚本。

## 论文索引

综述的213条参考文献已整理为 [`papers_index.csv`](papers_index.csv)，包含原始著录文本、DOI和可打开的论文入口。方法和数据集表格优先列出与条目直接相关的论文；完整著录信息请查阅该文件。

## 近期补充入口

本节列出本轮补查后保留下来的入口。论文入口、作者页面和数据集主页分别按其实际用途标注。

| 资源 | 入口用途 | 链接 |
| :--- | :--- | :--- |
| AugFPN | 论文与作者代码 | [论文 DOI](https://doi.org/10.1109/CVPR42600.2020.01261)；[作者代码仓库](https://github.com/Gus-Guo/AugFPN) |
| D-A-Feature Fusion SSD | 论文入口 | [论文 DOI](https://doi.org/10.1145/3446999.3447023) |
| DSHNet | 代码仓库 | [代码仓库](https://github.com/we1pingyu/DSHNet) |
| S²A-Net | 代码仓库 | [代码仓库](https://github.com/csuhan/s2anet) |
| Deeplomatics | 作者发表页面 | [作者发表页面](https://acoustique.cnam.fr/contacts/bavu/en/publication/hengy-hal-03831918/) |
| DroneSURF | 数据集说明页面 | [数据集页面](https://iab-rubric.org/resources/dronesurf) |
| AeroScapes | 语义分割 | 规模与类别：3269张；建筑物、道路、车辆、行人、树木等<br>简介：无人机航拍语义分割数据集，适合城市道路、建筑和植被场景。<br>关键词：语义分割；城市；无人机 | [数据集仓库](https://github.com/ishann/aeroscapes) | [语义分割训练代码与数据说明](https://github.com/QQ767172261/How-to-train-Deeplabv3-UAV-image-semantic-segmentation-data-set-aeroscapes-data-set-3269-images) | — |
| NITRDrone | 数据集仓库 | [数据集仓库](https://github.com/drone-vision/NITRDrone-Dataset) |
| MOHR | 多尺度目标检测 | 规模与类别：10631张；建筑、汽车、卡车、塌陷和洪灾等<br>简介：面向高分辨率无人机影像的多尺度目标检测数据资源，可用于建筑、车辆和灾害场景分析。<br>关键词：多尺度；目标检测；高分辨率无人机影像 | [数据集论文 DOI](https://doi.org/10.1016/j.neucom.2020.08.074) | — | [数据集论文 DOI](https://doi.org/10.1016/j.neucom.2020.08.074) |
| DroneCrowd | 数据集仓库 | [数据集仓库](https://github.com/VisDrone/DroneCrowd) |
| DroneVehicle | 数据集仓库 | [数据集仓库](https://github.com/VisDrone/DroneVehicle) |
| Manipal-UAV | 数据集仓库 | [数据集仓库](https://github.com/Akshathakrbhat/Manipal-UAV-Person-Dataset) |
| HIT-UAV | 红外数据集仓库 | [数据集仓库](https://github.com/suojiashun/HIT-UAV-Infrared-Thermal-Dataset) |
| DroneSwarms | 反无人机目标检测 | 规模与类别：9109张；无人机<br>简介：面向无人机集群与反无人机识别的数据资源，项目页提供数据集与研究说明。<br>关键词：反无人机；无人机检测；集群 | [项目主页](https://hiyuur.github.io/) | — | [论文预印本](https://arxiv.org/abs/2405.11276) |
## 文件说明

| 文件 | 用途 |
| :--- | :--- |
| `README.md` | 中文项目主页，直接展示方法、数据集和指标入口 |
| `methods_open_resources.csv` | 方法与模型机器可读清单 |
| `datasets_open_resources.csv` | 数据集与基准机器可读清单 |
| `metrics_open_resources.csv` | 评价指标与评测入口清单 |
| `papers_index.csv` | 综述213条参考文献及论文入口 |
| `evaluation/metrics_utils.py` | 轻量指标示例代码 |
| `checksums_sha256.csv` | 包内文件SHA-256校验值 |
| `manifest.json` | 包信息和统计 |





## 本轮补充入口（2026-11-30）

| 资源 | 入口用途 | 链接 |
| :--- | :--- | :--- |
| GANet | 论文与作者代码 | [论文 DOI](https://doi.org/10.1145/3394171.3413816)；[作者代码仓库](https://isrc.iscas.ac.cn/gitlab/research/ganet) |
| BSSD | 论文入口 | [论文 DOI](https://doi.org/10.1109/TAI.2021.3081057) |
| CRENet | 论文入口 | [论文 DOI](https://doi.org/10.1007/978-3-030-66823-5_39) |
| Drone-GAN | 论文入口 | [论文 DOI](https://doi.org/10.3390/e23101358) |
