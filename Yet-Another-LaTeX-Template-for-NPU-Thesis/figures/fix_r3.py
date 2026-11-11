# -*- coding: utf-8 -*-
"""第三轮修正：符号统一、公式与口径、小结位置（依据全局审查报告逐条裁决）。"""
import io

TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
LOG = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\figures\fix_r3.log"

P = []


def add(old, new):
    P.append((old, new))


# ---------- A 符号统一 ----------
add(r"\nomenclature{$s_{t,c}$}{时刻 $t$ 通道 $c$ 的重构误差}",
    r"\nomenclature{$s_{t,i}$}{时刻 $t$ 通道 $i$ 的重构误差}")
add(r"\nomenclature{$K$}{传感通道数，本文取 14}",
    r"\nomenclature{$D$}{传感通道数，本文取 14}")
add(r"\nomenclature{$S$}{窗口异常分数}",
    "\\nomenclature{$S$}{窗口滑移步长}\n\\nomenclature{$s_w$}{窗口异常分数}")
add(r"综合得分 & $S$ & 五项指标的等权平均",
    r"综合得分 & $\mathrm{Score}$ & 五项指标的等权平均")
add(r"对第 $c$ 个传感通道，记 $x_{t,c}$ 为窗口内第 $t$ 个时刻的量测，$\mu_c$ 与 $\sigma_c$ 分别为该通道",
    r"对第 $i$ 个传感通道，记 $x_{t,i}$ 为窗口内第 $t$ 个时刻的量测，$\mu_i$ 与 $\sigma_i$ 分别为该通道")
add(r"\hat{x}_{t,c} = \frac{x_{t,c} - \mu_c}{\sigma_c}",
    r"\hat{x}_{t,i} = \frac{x_{t,i} - \mu_i}{\sigma_i}")
add(r"这一标准化与窗口内容无关：$\mu_c$、$\sigma_c$ 在训练阶段",
    r"这一标准化与窗口内容无关：$\mu_i$、$\sigma_i$ 在训练阶段")
add(r"$h \in \mathbb{R}^{N_S \times D_M}$，其中 $N_S$ 为传感通道数",
    r"$h \in \mathbb{R}^{D \times D_M}$，其中 $D$ 为传感通道数")
add(r"相比表征维度 $N_S \times D_M$ 是一个强压缩",
    r"相比表征维度 $D \times D_M$ 是一个强压缩")
add(r"s_{t,c} = (x_{t,c} - \hat{x}_{t,c})^2",
    r"s_{t,i} = (x_{t,i} - \hat{x}_{t,i})^2")
add(r"其中 $t$ 遍历窗口内时刻、$c$ 遍历传感通道",
    r"其中 $t$ 遍历窗口内时刻、$i$ 遍历传感通道")
add(r"s_{\mathrm{max}} = \max_{c} \left( \frac{1}{W} \sum_{t} s_{t,c} \right)",
    r"s_{\mathrm{max}} = \max_{i} \left( \frac{1}{W} \sum_{t} s_{t,i} \right)")
add(r"设工况向量为 $u \in \mathbb{R}^{4}$",
    r"设工况向量为 $c \in \mathbb{R}^{4}$")
add(r"\gamma = W_\gamma u + b_\gamma, \quad \delta = W_\delta u + b_\delta",
    r"\gamma = W_\gamma c + b_\gamma, \quad \delta = W_\delta c + b_\delta")

# ---------- B 公式与表格 ----------
add(r"窗口分数 & $(B)$ & 通道维与时间维最大聚合",
    r"窗口分数 & $(B)$ & 通道维最大、时间维平均")
add(r"调制网络新增的参数规模为 $2L+2L$，与隐空间维度同阶",
    r"调制网络新增的参数规模为 $10L$（$W_\gamma$ 与 $W_\delta$ 各 $4L$，两个偏置各 $L$，$L=64$ 时为 640），与隐空间维度同阶")
add(r"这也是 MAE 在本框架中更合适的一层原因。",
    r"这也是 MAE 在本框架中更合适的一层原因。需要指出，训练损失与评分判据的幂次并不必须一致：训练侧要求误差对参数的梯度均匀，故取线性惩罚；评分侧要求把偏差在聚合之前放大以便与阈值比较，故取平方误差（第~3.5~节），两者服务于不同目的，并不构成对被否定判据的复用。")

# ---------- C 摘要口径 ----------
add(r"在涵盖统计方法、传统机器学习与深度自编码的十一种方法对比中全面领先，最强基线仅 0.696",
    r"在涵盖统计方法、传统机器学习与深度自编码的十种非基座基线对比中全面领先，最强基线仅 0.696")
add(r"六类决策层后处理改进经系统验证均不成立",
    r"六类决策层后处理改进经系统验证均未显著超越基准")
add(r"性能下降可归因于健康段仅 29 个窗口",
    r"性能下降可归因于健康段样本量与子集复杂度")
add(r"All eleven compared methods are outperformed, the best scoring 0.696.",
    r"All ten non-foundation baselines are outperformed, the best scoring 0.696.")
add(r"Six decision-layer improvements prove ineffective",
    r"Six decision-layer improvements fail to significantly outperform the baseline")
add(r"the drop attributable to the 29 healthy training windows",
    r"the drop attributable to healthy-sample scarcity and subset complexity")

# ---------- D 第 1 章 ----------
add(r"以及重构式深度学习类共十一种方法的统一对比",
    r"以及重构式深度学习类共十种基线的统一对比（连同本文共十一种方法）")
add(r"以预测目标替代重构目标五组配置的消融与显著性检验",
    r"以预测目标替代重构目标五组配置的消融，其中三组作显著性检验")
add(r"完成与十一种典型方法的对比、五组配置的消融与显著性检验",
    r"完成与十种典型基线的对比、五组配置的消融（其中三组作显著性检验）")

# ---------- E 第 5 章 C-MAPSS ----------
add(r"同样配置下，数据量更充足的 FD004 综合得分高于 FD001，符合数据量约束的解释。",
    r"FD004 的综合得分为 0.539，略低于 FD001：该子集包含多工况与多类故障，在同样有限的训练样本下更难标定稳定阈值。两者的下降都指向健康段样本量与子集复杂度的共同约束，而非模型结构的迁移失效。")
add(r"性能下降可归因于训练数据规模而非模型结构失效",
    r"性能下降主要受健康段样本量约束，未见模型结构失效")
add(r"性能下降可归因于训练健康段样本量不足而非结构失配",
    r"性能下降可归因于健康段样本量与子集复杂度，而非结构失配")

# ---------- F 第 6 章 ----------
add(r"引入变分自编码器对潜变量进行分布建模",
    r"引入变分自编码器对隐变量进行分布建模")
add(r"对潜变量进行通道级仿射调制",
    r"对隐变量进行通道级仿射调制")
add(r"经系统验证全部失效", r"经系统验证均未显著超越基准")
add(r"在包含统计方法、传统机器学习方法与深度学习方法在内的十一方法对比中全面领先",
    r"在包含统计方法、传统机器学习方法与深度学习方法的十种基线对比中全面领先")
add(r"完成十一种方法对比、四项消融", r"完成十种基线参与的方法对比、四项消融")

with io.open(TEX, "r", encoding="utf-8") as f:
    src = f.read()

log = []
for old, new in P:
    n = src.count(old)
    if n == 1:
        src = src.replace(old, new, 1)
        log.append("OK      | %s" % old[:48])
    else:
        log.append("MISS(%d) | %s" % (n, old[:48]))

# ---------- G 3.3.4 小结前置 ----------
old2 = r"其总体效果在第~5~章统一验证。" + "\n\n" + \
    r"改造的代价同样需要说明：全局统计量只需在训练集上计算一次并固化为常数，训练与推理流程均不改变，模型结构也不增加参数。这种低成本特性意味着该改造可以独立迁移到其他带实例归一化的预训练骨干，而不必重新设计网络。"
if src.count(old2) == 1:
    src = src.replace(old2, r"其总体效果在第~5~章统一验证。", 1)
    log.append("OK      | [G1] 删 3.3.4 小结后附加段")
else:
    log.append("MISS(%d) | [G1]" % src.count(old2))

old3 = "\n\n\\subsection{本节小结}\n\n两项改造的组合效应可以归纳为三点"
new3 = "\n\n" + r"改造的代价同样需要说明：全局统计量只需在训练集上计算一次并固化为常数，训练与推理流程均不改变，模型结构也不增加参数。这种低成本特性意味着该改造可以独立迁移到其他带实例归一化的预训练骨干，而不必重新设计网络。" + "\n\n\\subsection{本节小结}\n\n两项改造的组合效应可以归纳为三点"
if src.count(old3) == 1:
    src = src.replace(old3, new3, 1)
    log.append("OK      | [G2] 段移到小结标题前")
else:
    log.append("MISS(%d) | [G2]" % src.count(old3))

with io.open(TEX, "w", encoding="utf-8") as f:
    f.write(src)
with io.open(LOG, "w", encoding="utf-8") as f:
    f.write("\n".join(log))
print("\n".join(log))
