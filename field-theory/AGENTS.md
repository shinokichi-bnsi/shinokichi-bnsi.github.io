# 場の理論教科書の制作手順

場の理論を初めて学ぶ読者が、式の意味と導出を自力で追える教科書を作る。親ディレクトリの AGENTS.md と以下の手順を併用する。

1. planning/curriculum.md と learning-objectives.md で対象章の前提と到達点を確認する。
2. sources/ の対話・読者の疑問・出典を照合する。対話中の主張も検証する。
3. guidelines/ の writing-guidelines.md、notation-rules.md、figure-guidelines.md に沿い、manuscripts/chapter-00.md の形式で章番号を付けて執筆する。本文の正本はこの原稿とする。
4. review-checklist.md に沿って点検し、reviews/chapter-00-review.md の形式で、該当箇所・指摘・修正方針・対応状況を記録する。
5. 原稿を修正し、再確認した結果をレビュー記録と planning/progress.md に反映する。章をまたぐ問題は共通ルールにも反映する。
6. 公開用の章は原稿から生成し、目次・前後リンク・数式・図を確認する。公開対象は docs/ の成果物に限定する。push と公開は明示的な依頼を受けて行う。
