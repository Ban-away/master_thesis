# -*- coding: utf-8 -*-
# 版式修正第2批：按2025版指南修正页码字号、标题字体行距段距、关键词标签、
# 奇数页起章、附录编号A/B，并切换GB/T 7714标准bst、更新Moirai引用键。
import io
import shutil
import sys

TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"

FORMAT_BLOCK = r"""%%=============================================================================%
%% 按《西北工业大学研究生学位论文写作指南（2025版）》修正版式（经学院确认）
%%-----------------------------------------------------------------------------%
\makeatletter
\@openrighttrue                                   % 正文各部分首页为另页奇数页（指南3.5）
\fancyfoot[C,C]{\sXiaowu{\thepage}}               % 页脚页码：Times New Roman 小五居中（指南3.2）
% 标题：黑体，一级三号/二级四号/三级小四，固定行距20pt（指南3.5.1）
\titleformat{\chapter}[hang]{\normalfont\fontsize{16pt}{20pt}\selectfont\filcenter
    \sffamily\fHei}{\sffamily\fHei\fontsize{16pt}{20pt}\selectfont{\chaptertitlename}}{20pt}{\fontsize{16pt}{20pt}\selectfont}
\titlespacing{\chapter}{0pt}{26pt}{16pt}          % 段前0.5行，前后各留一空行
\titleformat{\section}[hang]{\sffamily\fHei\fontsize{14pt}{20pt}\selectfont}{%
    \sffamily\fHei\fontsize{14pt}{20pt}\selectfont\thesection}{0.5em}{}{}
\titlespacing{\section}{0pt}{10pt}{0pt}           % 段前0.5行，段后0行
\titleformat{\subsection}[hang]{\sffamily\fHei\fontsize{12pt}{20pt}\selectfont}{%
    \sffamily\fHei\fontsize{12pt}{20pt}\selectfont\thesubsection}{0.5em}{}{}
\titlespacing{\subsection}{0pt}{10pt}{0pt}        % 段前0.5行，段后0行
% 中文关键词标签：黑体小四（指南3.3）
\renewenvironment{keywords}{%
    \vspace{1\baselineskip}\par
    \noindent{\fHei\fontsize{12pt}{20pt}\selectfont 关键词：}}{}
% 英文摘要：目录条目Abstract，标签Key words:（指南3.3及附件4）
\renewenvironment{engabstract}{%
    \newcommand{\ensep}{\!; }%
    \sDefault
    \chapter[Abstract]{\selectfont\rmfamily\fEng\textbf{Abstract}}%
    \markboth{Abstract}{Abstract}%
}{\vfill\sWuhao\noindent\nwpu@eng@funding\par\cleardoublepage}
\renewenvironment{engkeywords}{%
    \vspace{1\baselineskip}\par
    \noindent\textbf{Key words:}}{}
% 附录按编号章编排为附录A/附录B（指南3.8）
\setglossarysection{chapter}
\renewcommand{\glossarymark}[1]{}
\def\thenomenclature{%
    \chapter{\nomname}%
    \nompreamble
    \list{}{\labelsep=15pt\labelwidth\nom@tempdim\leftmargin\labelwidth\advance
        \leftmargin\labelsep\itemsep\nomitemsep\let\makelabel\nomlabel}%
}
\makeatother
"""

PAIRS = [
    # 1. 在 \begin{document} 前插入版式修正块
    ("\\begin{document}", FORMAT_BLOCK + "\\begin{document}"),
    # 2. 去掉参考文献后多余的 \cleardoublepage（cls 的 \bibliography 已含）
    ("\\bibliography{reference}                                    % 参考文献\n\\cleardoublepage",
     "\\bibliography{reference}                                    % 参考文献"),
    # 3. 附录：去掉手工目录条目/页眉/分页，改由编号章自动处理
    ("\\glsaddall                                          % 将全部缩写条目加入索引\n"
     "\\printglossary[type=\\acronymtype,title=缩写表,nonumberlist]\n"
     "\\phantomsection\\addcontentsline{toc}{chapter}{缩写表}\n"
     "\\cleardoublepage\n"
     "\\phantomsection\\addcontentsline{toc}{chapter}{符号表}\n"
     "\\markboth{符号表}{符号表}\n"
     "\\printnomenclature",
     "\\glsaddall                                          % 将全部缩写条目加入索引\n"
     "\\printglossary[type=\\acronymtype,title=缩写表,nonumberlist]\n"
     "\\printnomenclature"),
    # 4. 切换标准GB/T 7714 bst（含//析出符与/OL载体标识）
    ("%% \\bibliographystyle{nputhesis}                               % GB/T 7714-2015 格式\n"
     "\\bibliographystyle{nputhesis-noslash}                       % 参考文献改进格式",
     "\\bibliographystyle{nputhesis}                               % GB/T 7714 格式（含//析出符与/OL载体标识）"),
]

with io.open(TEX, encoding="utf-8", newline="") as f:
    s = f.read()
bad = [(i, s.count(o)) for i, (o, n) in enumerate(PAIRS, 1) if s.count(o) != 1]
if bad:
    print("锚点异常，终止:", bad)
    sys.exit(1)
# 5. Moirai引用键更名（条目著录更正为Woo等，见bib补丁），先校验出现次数
n_cite = s.count("rasul2024moirai")
if n_cite != 4:
    print("引用键次数异常，终止: rasul2024moirai =", n_cite)
    sys.exit(1)
shutil.copyfile(TEX, TEX + ".bak_format_b2")
for o, n in PAIRS:
    s = s.replace(o, n)
s = s.replace("rasul2024moirai", "woo2024moirai")
with io.open(TEX, "w", encoding="utf-8", newline="") as f:
    f.write(s)
print("OK：tex版式 %d 处 + 引用键更名 %d 处完成" % (len(PAIRS), n_cite))
