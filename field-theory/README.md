# 場の理論入門

場の理論を初めて学ぶ人のための日本語Web教科書。学部の力学や線形代数に触れた読者を想定し、各章で必要な予備知識を明示する。

| 場所 | 管理する内容 |
| --- | --- |
| AGENTS.md | 執筆からレビュー、修正までの手順 |
| guidelines/ | 文章・記号・レビュー・図版の共通規約 |
| sources/ | 対話原文、読者の疑問、出典 |
| planning/ | 章・節の設計、到達目標、進捗 |
| manuscripts/ | 章本文の正本となる Markdown |
| reviews/ | 章別の指摘と対応履歴 |
| scripts/ | 原稿から章HTMLを生成するスクリプト |
| docs/ | 静的なトップページ、生成した章、表示用資産 |

## 制作と公開

章構成と到達目標を決めてから原稿を執筆する。レビュー後の修正は原稿に集約し、公開用HTMLを再生成する。ローカルの入口は [教科書の目次](docs/index.html)。

第1章はリポジトリのルートで `python3 field-theory/scripts/build-chapter.py` を実行して再生成する。Jekyll の入口 `field-theory/index.html` は公開用目次を読み込み、章と資産を `docs/` から表示する。

## 設計の承認対象

微積分と線形代数の初歩を起点に、自由ディラック場のラグランジアンの動機・構造・意味を自分の言葉で説明することを目標とする。[対話の分析](sources/reader-questions.md)、[15章の設計案](planning/curriculum.md)、[章別の到達課題](planning/learning-objectives.md)を照合して読む。

既存の第1章は作用から質量次元までを一望する総覧で、原稿・生成HTML・レビュー記録がある。新課程ではその具体例と導出を該当章の素材に使う。旧版は親ディレクトリの old/field-theory/ にある。総覧の公開上の位置づけは新課程への移行時に決める。

新課程第1章の試作は [chapter-01.md](manuscripts/chapter-01.md) を編集し、リポジトリのルートで `python3 field-theory/scripts/build-chapter.py --chapter 01` を実行して生成する。[試作ページ](docs/chapter-01.html)は既存の総覧と同じ目次から開ける。

第2章は manuscripts/chapter-02.md から `python3 field-theory/scripts/build-chapter.py --chapter 02` で生成する。

総覧（pilot-01.html）は `python3 field-theory/scripts/build-chapter.py --pilot` で再生成する。
