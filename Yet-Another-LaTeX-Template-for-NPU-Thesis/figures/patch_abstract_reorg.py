# -*- coding: utf-8 -*-
import io, shutil, sys
TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
BAK = TEX + ".bak_abstract_reorg"
with io.open(TEX, encoding="utf-8", newline="") as f:
    s = f.read()

ZH_START = "燃气轮机关键部件随运行时间累积而缓慢退化"
ZH_END = "其中输入侧改造可迁移至其他采用实例归一化的预训练骨干。"
EN_START = "Gas turbine components degrade gradually as operating time accumulates."
EN_END = "the input-side modification transfers to other pretrained backbones with instance normalization."

ZH_NEW = """燃气轮机关键部件随运行累积而缓慢退化，早期征兆微弱、健康基准随工况显著变化，且工程现场通常只有健康数据、异常标注稀缺，三者叠加使早期退化检测尤为困难。预训练时序基础模型在海量跨域序列上习得了通用动态先验，为这一问题提供了新的突破口；但先验能否转化为检测能力、重构基准如何随工况调整，尚不明确。本文围绕这两个问题提出 Chronos-FRD 检测框架。

    框架设计源于对失效机理的定位。微调、冻结与随机初始化三态对照表明，预训练先验直接迁移时检测接近随机，其根源在于编码器入口的逐窗实例归一化在编码前抹除了承载退化的水平漂移。针对这一机理，本文以训练集全局标准化与恒等映射改造输入表示，使水平信息贯穿输入、表征与判据；进而以变分隐空间重构约束确定性重构的过拟合倾向，并以工况向量经线性映射生成缩放与平移参数、对隐空间实施特征线性调制，使各工况共享编码器而各具重构基准。三项改造分别对应水平信息保留、重构判据约束与多工况基准对齐，调制参数仅约 640 个、与主模型联合优化，整个过程不依赖异常标注。

    在 N-CMAPSS 上，框架综合得分为 0.9221，晚段 AUC 为 0.983，PR-AUC 为 0.941，显著高于同协议十二种基线中最强的 CNN-AE，后者综合得分为 0.8420，本文方法高出 0.0801。组件归因表明，工况条件化贡献最大增益 0.0445，配对检验 p 值为 0.001；变分正则另带来 0.0092 的小而显著增益，p 值为 0.041；而保留逐窗实例归一化时检测退回 0.47 至 0.51 的近随机区间，印证了输入改造的必要性。预测式预训练优于掩码重构，全解冻微调优于冻结与随机初始化，说明先验须经任务适配方能转化为能力。

    跨机组迁移平均得分为 0.872，且未出现失效子集。工况条件化增益在 N-CMAPSS 的 DS04 与 DS07 两个退化子集上均可复现，并随工况向量信息充分性递增。检测时效方面，跨机组共用绝对阈值会使告警落入健康段，不构成有效提前量。改用机组健康段自标定后，告警时点收敛到退化起点前后 10 小时量级，单台最高提前约 20 小时，相对机组百余小时的退化全程而言属于起点附近的早期确认。这表明框架能在退化起点附近可靠确认退化，但早期识别仍属概率性能力，且阈值须随机组标定。

    方法适用需满足三项条件：健康段样本达千窗量级、工况维度覆盖实际运行区间、退化信号在分数尺度上高于域偏移与噪声之和。控制响应与配对一致性实验以 ARX 等简单模型为参照，以配对真值残差为故障可检性参考上界，进一步界定能力边界。综上，预训练时序模型经输入保留、变分重构与工况条件化三项改造后，能在仅用健康数据下稳定检测燃机退化，其中输入侧改造可迁移至其他采用实例归一化的预训练骨干。"""

EN_NEW = """Gas turbine components degrade gradually as operating time accumulates. Early signatures are weak, the healthy baseline varies with operating conditions, and field data usually contain only healthy samples with scarce anomaly labels; together these make early degradation detection particularly difficult. Pretrained time-series foundation models acquire general dynamic priors from massive cross-domain sequences, offering a new avenue for this problem. Yet whether such priors can be turned into detection capability, and how the reconstruction baseline can follow operating conditions, remain unclear. This thesis proposes the Chronos-FRD framework around these two questions.

    The framework design follows from locating the failure mechanism. Comparisons among fine-tuning, freezing and random initialization show that directly transferring the pretrained prior leaves detection close to random, because the per-window instance normalization at the encoder entry removes the level drift that carries degradation before encoding. To address this mechanism, global standardization and an identity mapping reshape the input so that level information persists throughout the input, representation and decision. A variational latent-space reconstruction then constrains the overfitting tendency of deterministic reconstruction, and a linear map generates scaling and shifting parameters from the condition vector to apply feature-wise linear modulation to the latent space, so that all conditions share one encoder while retaining separate baselines. The three modifications correspond to level-information preservation, reconstruction-criterion constraint and multi-condition baseline alignment; the modulation branch adds about 640 parameters optimized jointly with the main model, and the whole procedure requires no anomaly labels.

    On N-CMAPSS, the framework reaches a composite score of 0.9221, a late-stage AUC of 0.983 and a PR-AUC of 0.941, significantly above CNN-AE, the strongest of twelve baselines under the same protocol, whose composite score is 0.8420; the proposed method is 0.0801 higher. Component attribution shows that condition modulation contributes the largest gain of 0.0445 with a paired-test p-value of 0.001, variational regularization adds a small but significant gain of 0.0092 with a p-value of 0.041, and retaining per-window instance normalization returns detection to the near-random range of 0.47 to 0.51, confirming the necessity of the input modification. Predictive pretraining outperforms masked reconstruction, and full fine-tuning outperforms freezing and random initialization, indicating that the prior must be adapted to yield detection capability.

    Cross-unit migration averages 0.872 with no failing subset. The condition-modulation gain is reproduced on the DS04 and DS07 degradation subsets of N-CMAPSS and grows with the information sufficiency of the condition vector. Regarding detection timeliness, a shared absolute threshold across units places alarms in the healthy segment and yields no valid lead time. After per-unit calibration on each unit's healthy windows, the alarm time converges to the order of 10 hours around the degradation onset, with a largest lead of about 20 hours on a single unit; relative to the roughly hundred-hour degradation course of a unit, this is an early confirmation near the onset. The framework can therefore reliably confirm degradation near the onset, but early identification remains a probabilistic capability and the threshold must be calibrated per unit.

    Application requires three conditions: healthy samples on the order of a thousand windows, condition coverage of the deployment range, and degradation exceeding domain shift plus noise in the score scale. Control-response and paired-consistency experiments use simple models such as ARX as references and the paired truth residual as a reference upper bound for fault detectability, further delineating the capability boundary. In summary, after input preservation, variational reconstruction and condition modulation, a pretrained time-series model can stably detect gas-turbine degradation using healthy data only, and the input-side modification transfers to other pretrained backbones with instance normalization."""

def replace_span(s, start, end, new, label):
    i = s.find(start); j = s.find(end)
    if i < 0 or j < 0 or j < i:
        print(label, "锚点异常", i, j); sys.exit(1)
    j += len(end)
    if s.count(start) != 1 or s.count(end) != 1:
        print(label, "锚点不唯一", s.count(start), s.count(end)); sys.exit(1)
    return s[:i] + new + s[j:]

shutil.copyfile(TEX, BAK)
s = replace_span(s, ZH_START, ZH_END, ZH_NEW, "ZH")
s = replace_span(s, EN_START, EN_END, EN_NEW, "EN")
with io.open(TEX, "w", encoding="utf-8", newline="") as f:
    f.write(s)
print("OK：中英文摘要重组完成")
