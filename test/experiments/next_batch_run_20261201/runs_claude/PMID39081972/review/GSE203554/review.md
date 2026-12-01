# 复核：GSE203554（PMID39081972 / PMC11285632）

**总体结论：fix（需修正）**

分组、对比方向、配对（无重复测量）、联合模型（SVA 5 个替代变量 + DESeq2，24 个样本一个模型）、矩阵类型和阈值（BH FDR < 0.05，无倍数变化阈值）都与论文一致。

## 不同意的项目

### paper_match — 重大（major）
- **证据：** HANDBACK 第 25 行写“论文的两个运动结论在此成立”，但：
  - PE vs APP 对照：我们 1 个 DEG，论文 7 个；
  - COMBO vs APP 对照：我们 0 个，论文 17 个；
  - 不加 SV 的敏感性分析给出 62 个和 88 个。

  因此运动效应的 DEG 数几乎完全取决于 SV 的估计方式。HANDBACK 第 31 行称“论文未给出确切的 sva 调用和随机种子”，但论文 S2.15.p1 公开了作者的分析代码（GitHub：MesudeBicak/AlzheimersDiseaseResearch/BCI838vsExerciseAPPPS1Mice），本次分析没有查阅。BCI vs APP（56 vs 319）和 APP vs WT（3 vs 60）的较大差距也还没有解释。
- **修正：**
  1. 查阅作者代码中的 svaseq 设置（null/full 模型、基因过滤、n.sv、种子）和 DESeq2 设计，在 R 执行器中照此设置后重新 `execute`，剩余差异记为偏离。
  2. 修改 HANDBACK 的表述：运动效应“很小、方向一致，但 DEG 数未能复现（1 vs 7；COMBO vs APP 0 vs 17），且对 SV 估计敏感（不加 SV 时为 62）”，而不是“成立”。

## 需人工确认
- GEO 标注 BCI-838 为 4 个样本、PE 为 5 个，论文写的是 5 和 4。COMBO vs PE（770 vs 772）和 COMBO vs BCI（0 vs 0）几乎一致，支持 GEO 的标注；哪一组少了一个样本，可向作者确认。
