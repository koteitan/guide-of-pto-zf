# ZF の証明論的順序数と Dots ゲームの解説

このリポジトリは、[wxkj99/PTO-ZF](https://github.com/wxkj99/PTO-ZF)（コミット [c940728](https://github.com/wxkj99/PTO-ZF/tree/c9407281940570d07d9691de4b83eb303123ec5e)）の証明の数学を、日本語で説明する。

## 主定理

```math
\Vert\mathrm{ZF}\Vert = \rho = \Vert\mathrm{Dots}\Vert
```

- $`\Vert\mathrm{ZF}\Vert`$ は ZF の証明論的順序数である。ZF が「最小元の原理」を証明する、算術で書かれた順序の順序型の上限として定める（[証明 1](proof/01-pto.md)）。
- $`\rho`$ は Dots ゲームの順位である。水準 $`n`$ のゲームの初めの局面の順位 $`\rho_n`$ の上限である（[ゲーム 5](dots-game/05-rank.md)）。
- $`\Vert\mathrm{Dots}\Vert`$ は、ゲームの合法な履歴に Kleene–Brouwer 順序を入れ、水準の順に並べた順序の順序型である。この順序は原始再帰的である（[ゲーム 5](dots-game/05-rank.md)）。

Dots ゲームは、点とその間の関係を書き足し、保存したページを呼び戻すゲームである。主定理は、ZF の証明の強さが、このゲームの局面の順位で正確に測れることを述べる。

下の図は、2 つの順序数と、それぞれの不等式を示す章の関係である。

```mermaid
graph LR
  G[Dots ゲーム] -->|"順位 ρ = sup ρₙ"| R[ρ]
  Z[ZF] -->|"証明論的順序数"| P[‖ZF‖]
  R -->|"下界 ρ ≤ ‖ZF‖ 証明 3〜5 章"| P
  P -->|"上界 ‖ZF‖ ≤ ρ 証明 6〜9 章"| R
```

## 構成

| 部 | 章 | 内容 |
|---|---|---|
| Dots ゲーム | [1. 盤面](dots-game/01-board.md) | 点、ページ、飽和、局面 |
| | [2. 手](dots-game/02-moves.md) | 降りる、書く、畳む。手の番号と履歴 |
| | [3. 例](dots-game/03-examples.md) | 短い履歴の局面 |
| | [4. 不変量](dots-game/04-invariants.md) | 健全なページ、ページの写像、範囲と名前、別名 |
| | [5. 順位と順序型](dots-game/05-rank.md) | 順位 $`\rho_n`$、KB 順序、$`\Vert\mathrm{Dots}\Vert`$、主定理の主張 |
| 証明 | [1. ZF の証明論的順序数](proof/01-pto.md) | 文字どおりの組、翻訳、最小元の原理、提示、$`\Vert\mathrm{ZF}\Vert`$ |
| | [2. 主定理と証明の形](proof/02-main.md) | 主定理を定理 A、定理 B、補題 C に分ける |
| | [3. 下界 1](proof/03-lower-presentation.md) | 水準を提示に埋め込む。根の安全性、見張り、コンパクト性、扇の木 |
| | [4. 下界 2](proof/04-lower-safety.md) | ZF のモデルの中で、点に集合の値を割り当て、種が整礎であることを示す |
| | [5. 下界 3](proof/05-lower-transfer.md) | 手の性質を数の証明書として書き、自然数からモデルへ移す |
| | [6. 上界 1](proof/06-upper-reply.md) | 応答ゲーム。勝ちと順位の同値。定理 B の帰着 |
| | [7. 上界 2](proof/07-upper-sites.md) | 負けの局面から作る場と移動。集合の操作を表す手 |
| | [8. 上界 3](proof/08-upper-generic.md) | 場の極限、強制関係、真理の補題、正則性、極限の算術 |
| | [9. 上界 4](proof/09-upper-model.md) | ZF のモデルと、相手の応答の集合による矛盾 |

この解説では、$`\rho \le \Vert\mathrm{ZF}\Vert`$ を **下界**、$`\Vert\mathrm{ZF}\Vert \le \rho`$ を **上界** と呼ぶ。

## 読み方

- 章は上から順に読めるように並べた。各章の初めの「前提」の表は、その章で使う、前の章の言葉を挙げる。各章の終わりの「このリポジトリでの使われ方」の表は、その章の言葉を使う、後の章を挙げる。
- 定義のあとに小さな例を置いた。例は、手で計算したか計算機で計算したかを書いた。
- 定理には証明か証明の概略を付けた。概略のときは、そう書いた。
- 数式は GitHub の MathJax で表示する。
- Dots ゲームの盤面の図は、[tools/](tools/) のプログラムで局面を計算して描いた。`python3 tools/dots.py` は第 3 章の例を計算し、`python3 tools/figs_game.py` はゲームの部の図を作り直す。
