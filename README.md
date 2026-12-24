# 欧拉《代数学完整教程》（附拉格朗日《不定分析增补》）中文全译本

> **[翻译路线](ROADMAP.md)**　只据原著逐句直译为现代书面汉语，按原有数学概念转写现代符号。起草、定词和校对都不得查阅或沿用已有中译本及其衍生资料。下文记载现有成书与文件结构。

[![License: MITNC-1.0](https://img.shields.io/badge/License-MITNC--1.0-red.svg)](LICENSE)

> **Vollständige Anleitung zur Algebra** (Leonhard Euler, 1770) & **Additions à l'Analyse indéterminée** (Joseph-Louis Lagrange, 1774)

## 当前版本说明（已完成全书德/法原著直译与校对）

本项目已从早期英译本转译升级为**据《欧拉全集》德文、法文原著直接翻译并全书终校**的完整公有领域中文版，现已编译生成成书 PDF：

- **成书 PDF**：[`algebra.pdf`](./algebra.pdf)（共 **362 页**，XeLaTeX 零报错、零告警编译）
- **法理底本（100% 公有领域）**：
  - 主底本：《欧拉全集》（*Leonhardi Euleri Opera Omnia*，Series I, Vol. 1，Heinrich Weber 校勘，B. G. Teubner，1911）所收 1770 年德文原著与 1774 年拉格朗日法文《不定分析增补》；
  - 参校本：1771 年圣彼得堡德文原版影印本、1898 年韦伯编奥廷根译拉格朗日《增补》德译本（*Ostwalds Klassiker* Nr. 103）。
- **收录范围（全书 1,146 条编号条目）**：
  - 原著序言与译校凡例（`frontmatter/vorbericht.tex`）
  - 第一部（`part1/`）：第一篇 23 章（§§ 1–255）、第二篇 13 章（§§ 256–377）、第三篇 13 章（§§ 378–562）
  - 第二部（`part2/`）：第一篇《代数方程及其求解》16 章（§§ 1–240）、第二篇《不定分析》15 章（§§ 1–250）
  - 附录（`lagrange/`）：拉格朗日《不定分析增补》（序言 + 第 I–IX 节，Art. 1–94）
- **本地编译方式**：需要 TeX Live（含 `ctex` 宏包与常见中文字体），在仓库根目录执行两轮以上 `xelatex -interaction=nonstopmode algebra.tex`。

---

## 英文字母点标版

[阅读补丁版 PDF](algebra_LatinLabels.pdf)　·　[生成脚本](latin_labels.py)

三幅图原有的标记已经使用英文字母。正文和拉格朗日《增补》的数学记号不变，补丁版只在扉页和 PDF 标题上标明版次。

在本书仓库根目录运行 `python latin_labels.py`，使用 XeLaTeX 生成独立的补丁版。原稿和原版 PDF 保持不变。`--check` 可单独检查改写，`--source 新目录` 可导出排版用的 TeX 文件。

## 译者初心（原版 README）

### 中文版

在数学学习过程中，发现教科书体系有许多环节是缺失的。

初中几何-代数到解析几何的飞跃太快了，到了高中大量的解析几何内容中，许多代数技巧是闻所未闻、见所未见的。导致在高中想要靠自学跟上应试进度几乎不可能。

在大学阶段，起手就是高等数学，而其中的数列或者说无穷级数问题的引入是缺失的，高等学府如清华等已经认识到无穷级数在历史上是在微积分之前的，并且认识论上也是如此。

而中国常用的大学教材会把无穷级数放到第二册的最后才讲，对认识发展的影响很大。可以说是实在论的直接结果。

鉴于此，通过探索笛卡尔在近代思想史上的工作，抓住了两个关键点“几何”和“代数”，以及它们的结果“解析几何”。同时代笛卡尔和费马分别从几何和代数方向前进，象征两个阶级达到了“解析几何”。

历史上如此，现实中我国的数学教育中几何基础也是扎实的。但是代数体系上没有一本像“几何原本”一样大全一体的成果总结型书籍来帮助人学习。

通过寻找，最终定位到欧拉晚年的这本流行于欧洲的代数学教材，应该可以作为小学高年级到初中的过渡教材，于是自己开始翻译，希望尽快将欧拉的原文翻译完。

翻译用分章分节的形式，有利于多人合作与校对，欢迎交流与指正 ^\_^

### English Version

In the process of learning mathematics, I discovered that many parts of the textbook system are incomplete.

The leap from middle school geometry-algebra to analytic geometry is too fast. In high school, when analytic geometry is introduced extensively, many algebraic techniques are completely unfamiliar. This makes it almost impossible to catch up with exam preparation progress through self-study in high school.

At the university level, studies begin with advanced mathematics. However, the introduction to series or infinite series is missing. Top universities like Tsinghua have recognized that infinite series historically preceded calculus and are epistemologically prior as well.

However, commonly used university textbooks in China only introduce infinite series at the end of the second volume, which significantly impacts the development of understanding. This is a direct result of realism in educational philosophy.

In light of this, by exploring Descartes’ work in the history of modern thought, I identified two key points: “geometry” and “algebra,” as well as their result: “analytic geometry.” In the same era, Descartes and Fermat advanced from geometry and algebra respectively, symbolizing the two classes reaching “analytic geometry.”

Historically, this was the case, and in reality, the foundation of geometry in Chinese mathematics education is also solid. However, there is no comprehensive book summarizing algebraic systems, akin to “The Elements” for geometry, to assist learners.

After searching, I finally pinpointed Euler’s late work, a popular algebra textbook in Europe, which should serve as a transition textbook for late primary school to junior high school. The complete Chinese translation (directly translated from the German and French originals in *Leonhardi Euleri Opera Omnia*, Series I, Vol. 1, including Lagrange's *Additions*) and compiled PDF (`algebra.pdf`) are now available in this repository.

## 许可证

本仓库中的中文译注、LaTeX 源码、TikZ 矢量图及脚本等原创内容采用 [MIT + NO CLAUDE License (MITNC-1.0)](LICENSE)（`LicenseRef-MITNC-1.0`）许可协议（历史原典底本仍属公有领域）。
