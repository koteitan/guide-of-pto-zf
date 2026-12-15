[←← Root](../README.md) | [← Previous](03-lower-presentation.md) | [Next →](05-lower-transfer.md)

# 4. 下界 2：モデルの中で種が整礎であること

前提

| 章 | ここで使う言葉 |
|---|---|
| [ゲーム 1. 盤面](../dots-game/01-board.md) | 点、黒/白、$`\tau`$、$`o`$、$`\kappa`$、ページ、別名 $`\equiv`$、下にある $`\prec`$、飽和、残高、ピン、しおり、種、性質 2 |
| [ゲーム 2. 手](../dots-game/02-moves.md) | 降りる、誕生、書く、貼り付け、支え、イデアル、橋、畳む、鍵、印、畳む手の残高 |
| [ゲーム 4. 不変量](../dots-game/04-invariants.md) | 範囲、名前、性質 4、性質 6 |
| [3. 下界 1](03-lower-presentation.md) | $`\omega^V`$、真の算術を満たす、内部の整礎部分 $`\mathrm{Acc}^V`$、性質 4、私的に到達できる、切り詰め、種の安全性 |

この章では、水準 $`n`$ を固定し、真の算術を満たす ZF のモデル $`V`$ を 1 つ固定する。目標は次の定理である。

**定理 1（種の安全性）.** 種の符号は、$`V`$ の中で整礎である（第 3 章の定義 7）。

証明は 2 段に分かれる。この章では、$`V`$ の中の局面が満たす「法則」（§4.2）を仮定して定理 1 を示す。法則が $`V`$ で成り立つことは第 5 章で示す。

証明の考え方は次のとおりである。

- 局面の各点に、$`V`$ の集合を「値」として割り当てる（§4.3、§4.4）。$`i \prec j`$ なら、$`i`$ の値は $`j`$ の値の推移閉包に入る。
- 降りる手は、ピンの点の値を推移閉包の中へ下げる。書く手は残高を 1 下げる。この 2 つは、値についての $`V`$ の中の $`\in`$ の帰納法と、残高についての外の帰納法で扱える（§4.6）。
- 畳む手は、残高もピンの値も下げないことがある。そこで、点が生まれるときに、その点の値に「約束」を書き込んでおく（§4.5）。畳む手は、鍵の点の値から約束を読み出して使う（§4.7）。

## 4.1 モデルの中の局面

**定義 1（モデルの中の局面）.** $`\mathcal A`$ を、水準 $`n`$ で私的に到達できる局面の符号の集合の翻訳とする（第 3 章の定義 6）。$`\mathcal A \subseteq \omega^V`$ である。$`\mathcal A`$ の要素を **$`V`$ の局面** と呼ぶ。

$`a \in \mathcal A`$ から 1 手で $`b \in \mathcal A`$ に着くことを $`a \to b`$ と書く。これは、$`\mathbb N`$ で「1 手で着く」を定義する算術の論理式の翻訳である。

```math
\mathcal G := \mathrm{Acc}^V(\mathcal A, \leftarrow)
```

とする。$`b`$ が $`a`$ の子であるとは、$`a \to b`$ のことである。$`\mathcal G`$ の要素を **整礎な局面** と呼ぶ。定理 1 は、種の符号が $`\mathcal G`$ に入るという主張である。

$`\omega^V`$ が標準的でないとき、$`V`$ の局面の幅や点の位置は、標準的でない数でありうる。$`V`$ の局面を、外から本物の局面に復号することはできない。この章の議論は、$`V`$ の中の集合と、$`V`$ の中で定義できる関係だけを使う。

**定義 2（局面の欄）.** $`a \in \mathcal A`$、$`i, x \in \omega^V`$ について、ゲームの局面の欄を $`V`$ の中で読んだものを次のように書く。各欄は、原始再帰的な関数や関係の定義を翻訳したものである（第 5 章）。

| 記号 | 意味 |
|---|---|
| $`\lvert a \rvert`$ | 現在のページの点の個数（幅） |
| $`q(a)`$ | 残高 |
| $`\pi(a)`$ | ピンの位置（無いこともある） |
| $`o_a(i)`$ | 位置 $`i`$ の点の範囲の始点 |
| $`\kappa_a(i)`$ | 位置 $`i`$ の点の上限 |
| $`\mathrm{bk}_a(i)`$ | 位置 $`i`$ の点の名前が生まれる直前の局面の符号 |
| $`j_a(i)`$ | $`i - o_a(i)`$。範囲の中での位置 |
| $`x \equiv_a i`$、$`x \prec_a i`$ | 現在のページの別名、下にある |
| $`\mathrm{br}_a(i)`$ | 位置 $`i+1`$ に黒い点があり、その範囲の始点が $`o_a(i)`$ である |

$`\mathrm{bk}_a(i)`$ を、位置 $`i`$ の点の **しおりの局面** と呼ぶ。ゲームの第 4 章の性質 4 により、到達できる局面では $`j_a(i) = \lvert \mathrm{bk}_a(i) \rvert`$ であり、位置 $`o_a(i), \ldots, i-1`$ の点は $`\mathrm{bk}_a(i)`$ の現在のページのコピーである。$`\mathrm{br}_a(i)`$ が成り立つとき、位置 $`i`$ は **橋を持つ** という。

$`o_a(i) = 0`$ の点を **表面の点**、$`o_a(i) \ne 0`$ の点を **隠れた点** と呼ぶ。隠れた点は、畳む手で右に貼られた点のコピーである。

第 5 章で次を示す。$`\mathcal A`$ のすべての局面 $`a`$ について、$`q(a)`$ は標準的な数 $`0, 1, \ldots, n`$ のどれかである。よって $`q(a)`$ は外の自然数として扱える。$`\{a \in \mathcal A : q(a) = k\}`$ は、各 $`k \le n`$ について $`V`$ で定義できる。

## 4.2 法則

以下の法則は、ゲームの手の性質を $`V`$ の局面について述べたものである。新しいページの関係は、「生の辺」の閉包に **含まれる** という形でだけ述べる。

**定義 3（切り詰め）.** $`a, b \in \mathcal A`$ とする。次が成り立つとき、$`b`$ を $`a`$ の **切り詰め** と呼ぶ：$`\lvert b \rvert = \lvert a \rvert`$ であり、各点の色、$`o`$、$`\kappa`$、$`\mathrm{bk}`$ が同じであり、$`\equiv_b \subseteq \equiv_a`$、$`\prec_b \subseteq \prec_a`$、$`\mathrm{br}_b \subseteq \mathrm{br}_a`$ である。残高とピンは自由である。

**定義 4（モデルの中の誕生）.** $`a, b \in \mathcal A`$ とする。次が成り立つとき、$`b`$ は $`a`$ からの **誕生** であるという。

- $`\lvert b \rvert = \lvert a \rvert + 1`$ である。位置 $`i \lt \lvert a \rvert`$ の点の色、$`o`$、$`\kappa`$、$`\mathrm{bk}`$ は $`a`$ と同じである。
- 新しい点（位置 $`\lvert a \rvert`$）について、$`\mathrm{bk}_b(\lvert a \rvert) = a`$、$`o_b(\lvert a \rvert) = 0`$ であり、新しい点は橋を持たない。
- 古い点で新しく橋を持つのは、最後の点 $`\lvert a \rvert - 1`$ だけである。それは、その点が表面の点で、新しい点が黒いときに限る。
- $`q(b) = q(a)`$、$`\pi(b) = \pi(a)`$ である。
- $`\equiv_b`$ は $`\equiv_a`$ の閉包に含まれる。$`\prec_b`$ は、$`\prec_a`$ と新しい矢の和の閉包に含まれる。新しい矢は次のとおりである。
  - 黒い点なら、すべての $`x \lt \lvert a \rvert`$ について $`x \to \lvert a \rvert`$。
  - 白い点なら、ある **親** $`x \lt \lvert a \rvert`$ について、$`x \to \lvert a \rvert`$ と、$`x \prec_a y`$ を満たす黒い $`y`$ についての $`\lvert a \rvert \to y`$。

**定義 5（モデルの中の貼り付け）.** $`r, u, w \in \mathcal A`$ とする。次が成り立つとき、$`w`$ は $`r`$ を左、$`u`$ を右とする **貼り付け** であるという。

- $`\lvert w \rvert = \lvert r \rvert + \lvert u \rvert`$ である。左の点（位置 $`x \lt \lvert r \rvert`$）の色、$`o`$、$`\kappa`$、$`\mathrm{bk}`$ は $`r`$ と同じである。左の点の橋は $`r`$ の橋に含まれる。
- 右の点（位置 $`\lvert r \rvert + y`$）の色と $`\mathrm{bk}`$ は $`u`$ の位置 $`y`$ と同じである。$`o_w(\lvert r \rvert + y) = \lvert r \rvert + o_u(y) \ne 0`$ である。右の点の橋は $`u`$ の橋から来る。
- （切り詰めの条件）$`\kappa_w(\lvert r \rvert + y) \le \min(q(u), \kappa_u(y))`$ である。
- $`q(w) = q(r)`$、$`\pi(w) = \pi(r)`$ である。

下の図は、ゲームの第 3 章の例 7 の畳む手での貼り付けを、点の欄だけで描く（関係は省く）。$`r`$ は点 2 個のしおりの局面、$`u`$ は畳む直前の局面を残高 1 に切り詰めたものである。右の点の上限は、切り詰めの条件で 1 に下がる。

![例 7 の貼り付けでの各点の o と κ](04-paste.svg)

**法則.** $`V`$ で次が成り立つ。

1. （形）$`\lvert a \rvert \in \omega^V`$ である。$`q(a) \le n`$ である。ピンは高々 1 つで、幅の中にある。表面の点 $`i`$ では $`j_a(i) = i`$ である。$`\mathrm{br}_a(i)`$ なら $`i + 1 \lt \lvert a \rvert`$ である。関係の両端は幅の中にある。しおりの局面は $`\mathcal A`$ に入り、範囲はしおりの局面のコピーである。
2. （進行）$`a \in \mathcal A`$ のすべての子が $`\mathcal G`$ に入るなら、$`a \in \mathcal G`$ である。
3. （場合分け）$`a \to b`$ なら、次のどれかが成り立つ。
   - （降りる）$`b`$ は $`a`$ の切り詰めである。$`b`$ のピン $`i`$ は、$`a`$ のピン $`i'`$ について $`i \prec_a i'`$ を満たす（$`a`$ にピンが無いときは、この条件は無い）。
   - （書く）$`V`$ の中の列 $`a_0, a_1, \ldots, a_e`$（$`e \in \omega^V`$）がある。$`a_0`$ は $`a`$ の切り詰めで、$`q(a_0) \lt q(a)`$ であり、ピンは $`a`$ と同じである。各 $`x \lt e`$ で $`a_{x+1}`$ は $`a_x`$ からの誕生である。$`a_e = b`$ である。
   - （畳む）位置 $`i, t \lt \lvert a \rvert`$ と $`a`$ の切り詰め $`u`$ がある。$`r = \mathrm{bk}_a(t)`$、$`j = j_a(i)`$ とする。$`r`$ の位置 $`j`$ は表面の点であり、$`i \equiv_a o_a(t) + j`$ である。$`q(u) \lt q(a)`$、$`q(u) \lt \kappa_a(i)`$、$`q(u) \lt q(r)`$ である。$`b`$ は $`r`$ を左、$`u`$ を右とする貼り付けであり、$`\equiv_b`$ と $`\prec_b`$ は次の生の辺の閉包に含まれる：$`r`$ と $`u`$ の辺（$`u`$ の辺は $`\lvert r \rvert`$ ずらす）、支え $`x \equiv \lvert r \rvert + o_a(i) + x`$（$`x \lt j`$）、イデアル $`x \equiv \lvert r \rvert + o_a(t) + x`$（$`x \prec_r j`$）、そして $`\mathrm{br}_a(i)`$ のときの橋 $`x \to \lvert r \rvert + i + 1`$（$`x \lt \lvert r \rvert`$）。
4. （種）種の符号は $`\mathcal A`$ に入り、幅は 0 である。

書く手の列の長さ $`e`$ は、標準的でない数でありうる。列は $`V`$ の集合として与えられる。

畳む手の $`u`$ は、ゲームでは、現在の局面の残高を「畳む手の残高 $`-1`$」に切り詰めたものである。3 つの不等式は、畳む手の残高 $`\min(q_p, \kappa(y), q_r)`$ が正であることから出る。

## 4.3 値

**定義 6（値）.** $`V`$ の集合 $`v = \langle \mathrm{dom}(v), \mathrm{tok}(v) \rangle`$（順序対）を **値** と呼ぶ。$`\mathrm{dom}(v)`$ を値の **領域**、$`\mathrm{tok}(v)`$ を値の **札の集合** と呼ぶ。

- 値 $`v`$ が **正則** であるとは、$`\mathrm{dom}(v)`$ が推移的で、$`\omega^V \in \mathrm{dom}(v)`$ であることである。
- 値 $`v`$ が **暗い** とは、$`\omega^V \lt \lambda`$ を満たす $`V`$ の極限順序数 $`\lambda`$ について $`\mathrm{dom}(v) = V_\lambda`$ であることである。$`V_\lambda`$ は $`V`$ の中で計算した累積階層である。
- $`v \sqsubset w`$ を $`v \in \mathrm{dom}(w)`$ で定める。

**性質 2.** 正則な値について、次が成り立つ。

1. $`v \sqsubset w`$、$`w \sqsubset w'`$ なら $`v \sqsubset w'`$ である。
2. $`v \sqsubset w`$ なら、$`v`$ は $`w`$ の推移閉包 $`\mathrm{TC}(w)`$ に入る。

*証明.* 1：$`w \in \mathrm{dom}(w')`$ で $`\mathrm{dom}(w')`$ は推移的なので、$`\mathrm{dom}(w) \in w`$ から $`\mathrm{dom}(w) \in \mathrm{dom}(w')`$ であり、さらに $`v \in \mathrm{dom}(w')`$ である。2：$`v \in \mathrm{dom}(w) \in \{\mathrm{dom}(w)\} \in w`$ である。$`\square`$

**補題 3（白い領域と黒い領域）.**

1. 任意の集合 $`X`$ と $`H \subseteq \omega^V \times \mathrm{Tup}(\mathrm{TC}(\{\omega^V, X\}))`$ について、$`v = \langle \mathrm{TC}(\{\omega^V, X\}), H \rangle`$ は正則であり、$`X \sqsubset v`$ である。さらに、$`X \sqsubset w`$ を満たすすべての暗い値 $`w`$ について $`v \sqsubset w`$ である。
2. 任意の集合 $`Y`$ について、$`Y \subseteq V_\lambda`$ を満たす極限順序数 $`\lambda \gt \omega^V`$ がある。

ここで $`\mathrm{Tup}(D)`$ は、ある $`m \in \omega^V`$ から $`D`$ への関数の全体である。

*証明.* 1：$`\mathrm{dom}(w) = V_\lambda`$ とする。$`X, \omega^V \in V_\lambda`$ なので $`\{\omega^V, X\}`$ も $`\mathrm{TC}(\{\omega^V, X\})`$ も $`V_\lambda`$ に入る。$`\omega^V \times \mathrm{Tup}(\cdot)`$ も $`V_\lambda`$ で閉じている。よって $`H`$ も $`v`$ も $`V_\lambda`$ に入る。2：$`Y`$ の要素の階数の上限より大きい順序数から、後者をとる操作を $`V`$ の $`\omega^V`$ の全体にわたって繰り返す。その上限が求める $`\lambda`$ である。$`\square`$

補題 3 の 1 の領域を **白い領域**、2 の $`V_\lambda`$ を **黒い領域** と呼ぶ。白い領域は札の集合を決める前に決まる。札の集合が白い領域の部分集合であれば、どのように選んでも 1 が成り立つ。

2 の証明では、後者の繰り返しを $`\omega^V`$ のすべての要素にわたって行う。標準的な有限回の繰り返しでは足りない。

## 4.4 評価

**定義 7（評価）.** $`a \in \mathcal A`$ とする。定義域が $`\lvert a \rvert`$ である $`V`$ の関数 $`\alpha`$ が次を満たすとき、$`\alpha`$ を $`a`$ の **評価** と呼び、$`\mathrm{Val}(a, \alpha)`$ と書く。

- 各 $`\alpha(i)`$ は正則な値である。黒い点の値は暗い。
- $`x \equiv_a i`$ なら $`\alpha(x) = \alpha(i)`$ である。
- $`x \prec_a i`$ なら $`\alpha(x) \sqsubset \alpha(i)`$ である。

**例 1（手計算）.** ゲームの第 3 章の例 3 の局面（水準 3、履歴 $`(4, 3, 10)`$）を考える。点 0、1 は黒、点 2、3 は白であり、$`0 \prec 1`$、$`0 \prec 2 \prec 1`$、$`2 \prec 3 \prec 1`$ である。次の領域を持つ値は評価になる。

- $`\mathrm{dom}(\alpha(0)) = V_{\lambda_0}`$
- $`\mathrm{dom}(\alpha(1)) = V_{\lambda_1}`$。ただし $`\alpha(0) \in V_{\lambda_1}`$ となるように $`\lambda_1`$ を選ぶ。
- $`\mathrm{dom}(\alpha(2)) = \mathrm{TC}(\{\omega^V, \alpha(0)\})`$
- $`\mathrm{dom}(\alpha(3)) = \mathrm{TC}(\{\omega^V, \alpha(2)\})`$

$`\alpha(2) \sqsubset \alpha(1)`$ と $`\alpha(3) \sqsubset \alpha(1)`$ は補題 3 の 1 から出る。札の集合は §4.5 で決める。

下の図は、例 1 の局面と、各点の値の領域を描く。

![例 1 の局面の各点の値の領域](04-example1.svg)

**補題 4（生の辺で足りる）.** $`b \in \mathcal A`$ とし、$`\equiv_b`$ と $`\prec_b`$ が、生の辺 $`E^{\equiv}`$、$`E^{\prec}`$ の閉包に含まれるとする。$`\alpha`$ の値がすべて正則であり、$`(x, i) \in E^{\equiv}`$ なら $`\alpha(x) = \alpha(i)`$、$`(x, i) \in E^{\prec}`$ なら $`\alpha(x) \sqsubset \alpha(i)`$ とする。黒い点の値が暗いとする。このとき $`\mathrm{Val}(b, \alpha)`$ である。

*証明.* 閉包は、ゲームの第 1 章の性質 2 の Warshall の方法の段階で与えられる。段階の番号 $`k \le \lvert b \rvert`$ についての $`V`$ の中の帰納法で、各段階の関係で結ばれた 2 点の値が、等しいか $`\sqsubset`$ で結ばれることを示す。$`=`$ と $`\sqsubset`$ はどちらも推移的である（性質 2）。$`\square`$

$`\lvert b \rvert`$ は標準的でない数でありうる。そのため、外の帰納法ではなく、$`V`$ の中の帰納法を使う。帰納法の性質は、段階の関係が $`V`$ で定義できるので定義可能である。

## 4.5 札と約束

**定義 8（札）.** $`D`$ を集合とする。$`I(D) := \omega^V \times \mathrm{Tup}(D)`$ の要素を **札** と呼ぶ。札 $`\langle r, f \rangle`$ の $`r`$ は局面の符号であり、$`f`$ は値の有限列である。

$`r \in \mathcal A`$、$`\beta`$ を $`r`$ の評価、$`j \lt \lvert r \rvert`$ とする。$`\mathrm{Mask}_j(r, \beta)`$ を、定義域が $`\lvert r \rvert`$ で、$`x \prec_r j`$ なら $`\beta(x)`$、そうでなければ $`0`$ を値にとる関数とする。

札 $`\langle r, \mathrm{Mask}_j(r, \beta) \rangle`$ は、局面 $`r`$ と、$`r`$ の位置 $`j`$ の下にある点の値を記録する。

以下の定義は、$`\mathcal G`$ を固定した集合として使う。

**定義 9（約束）.** $`k \le n`$ についての外の再帰で、$`V`$ の関係 $`\mathrm{Rest}_k(h, r, \beta)`$ を定める。$`h \in \omega^V`$、$`r \in \mathcal A`$、$`\beta`$ は $`r`$ の評価である。

```math
\mathrm{Rest}_0(h, r, \beta) :\iff \top
```

```math
\mathrm{Rest}_{k+1}(h, r, \beta) :\iff \mathrm{Rest}_k(h, r, \beta) \land \forall u, \xi, w\ \bigl[\, q(u) = k \lt \min(h, q(r)) \land \mathrm{Ready}_k(u, \xi) \land \mathrm{Fits}(r, \beta, u, \xi, w) \to w \in \mathcal G \,\bigr]
```

ここで $`\mathrm{Fits}(r, \beta, u, \xi, w)`$ は、$`w`$ が $`r`$ を左、$`u`$ を右とする貼り付けであり、$`w`$ の評価 $`\eta`$ で、左が $`\beta`$、右が $`\xi`$ に等しいものがあることである。$`\mathrm{Ready}_k`$ は定義 11 で定める。

展開すると、$`\mathrm{Rest}_n(h, r, \beta)`$ は次と同値である。

```math
\forall u, \xi, w\ \bigl[\, q(u) \lt \min(n, h, q(r)) \land \mathrm{Ready}_{q(u)}(u, \xi) \land \mathrm{Fits}(r, \beta, u, \xi, w) \to w \in \mathcal G \,\bigr]
```

$`\mathrm{Rest}_n(h, r, \beta)`$ を、上限 $`h`$ での **$`(r, \beta)`$ の約束** と呼ぶ。「$`r`$ を左に置き、準備のできた局面 $`u`$ を右に貼ると、整礎な局面になる」という主張である。$`h \ge q(r)`$ のときの約束は、どの上限の約束も含む。

$`q(u)`$ は標準的なので、外の再帰が使える。各 $`k`$ について、$`\mathrm{Rest}_k`$ は $`V`$ で定義できる。再帰の深さは $`n`$ で増える。これが、水準ごとに証明する理由である。

**定義 10（合う札と支払い）.** $`a \in \mathcal A`$、$`\alpha`$ を $`a`$ の評価、$`i \lt \lvert a \rvert`$ とする。

- 札 $`z`$ が局面 $`r`$ と評価 $`\beta`$ に **合う** とは、次が成り立つことである：$`j := j_a(i)`$ は $`r`$ の表面の点の位置である。$`x \lt j`$ なら $`\beta(x) = \alpha(o_a(i) + x)`$ である。$`z = \langle r, \mathrm{Mask}_j(r, \beta) \rangle`$ である。$`\mathrm{br}_a(i)`$ なら、$`\beta`$ の値域は $`\mathrm{dom}(\alpha(i+1))`$ に含まれる。
- 位置 $`i`$ が $`R`$ について **支払い済み** であるとは、$`\mathrm{tok}(\alpha(i))`$ のすべての札 $`z`$ について、$`z`$ が合う $`(r, \beta)`$ で $`R(\kappa_a(i), r, \beta)`$ を満たすものがあることである。

札の位置 $`i`$ の上限 $`\kappa_a(i)`$ で約束を求める。

**定義 11（受け取りと準備）.**

- $`\alpha`$ が **受け取りを持つ** とは、次が成り立つことである。$`a`$ の各点 $`t`$ について $`r = \mathrm{bk}_a(t)`$ とする。$`r`$ の各表面の点 $`j`$ について、関数 $`f`$ があって、$`\langle r, f \rangle \in \mathrm{tok}(\alpha(o_a(t) + j))`$ であり、$`x \prec_r j`$ なら $`f(x) = \alpha(o_a(t) + x)`$ である。
- $`\mathrm{Ready}_k(a, \alpha)`$ とは、$`\alpha`$ が評価であり、受け取りを持ち、すべての位置が $`\mathrm{Rest}_k`$ について支払い済みであることである。

点 $`t`$ の範囲は $`r`$ のコピーである。受け取りは、$`r`$ の表面の点 $`j`$ のコピーが、$`r`$ を名指す札を持つことを表す。その札の記録は、コピーの中の $`j`$ の下の点の現在の値に等しい。

**定義 12（証人）.** $`a \in \mathcal A`$、$`\alpha`$ を $`a`$ の評価、$`j \lt \lvert a \rvert`$ とする。札 $`z`$ の位置 $`j`$ での **証人** とは、$`z = \langle r, \mathrm{Mask}_j(r, \beta) \rangle`$ を満たす $`(r, \beta)`$ で、次を満たすものである。

- $`j`$ は $`r`$ の表面の点の位置であり、$`\beta`$ は $`r`$ の評価である。
- $`x \lt j`$ なら $`\beta(x) = \alpha(x)`$ である。
- $`\mathrm{Rest}_n(q(r), r, \beta)`$ が成り立つ。

**定義 13（札の等式）.** 表面の位置 $`j`$ の **札の等式** とは、次の等式である。

```math
\mathrm{tok}(\alpha(j)) = \bigl\{ z \in I(\mathrm{dom}(\alpha(j))) : z \text{ は位置 } j \text{ での証人を持つ} \bigr\}
```

さらに、$`\mathrm{br}_a(j)`$ のときは、各札が、値域が $`\mathrm{dom}(\alpha(j+1))`$ に含まれる証人を持つことも含める。

**定義 14（正しい評価）.**

- $`\alpha`$ が **正しい** とは、$`\alpha`$ が受け取りを持ち、表面の点で札の等式が成り立ち、隠れた点が $`\mathrm{Rest}_n`$ について支払い済みであることである。これを $`\mathrm{Cor}(a, \alpha)`$ と書く。
- $`\alpha`$ が **自分の札を持つ** とは、$`a`$ の各表面の点 $`j`$ について $`\langle a, \mathrm{Mask}_j(a, \alpha) \rangle \in \mathrm{tok}(\alpha(j))`$ であることである。

表面の点の札の集合は、等式で決まる。それは「$`j`$ より左の値が今と同じで、約束を持つ評価 $`\beta`$」の全体を札の形で並べたものである。この集合は $`\alpha`$ の $`j`$ より左の値と領域だけで決まる。

**性質 5.**

1. $`\mathrm{Cor}(a, \alpha)`$ なら、$`\mathrm{Ready}_n(a, \alpha)`$ である。
2. $`b`$ が $`a`$ の切り詰めで $`\mathrm{Cor}(a, \alpha)`$ なら、$`\mathrm{Cor}(b, \alpha)`$ である。
3. 種の符号を $`s`$ とすると、空の関数 $`\varnothing`$ について $`\mathrm{Cor}(s, \varnothing)`$ である。

*証明.* 1：表面の点 $`j`$ では $`o_a(j) = 0`$、$`j_a(j) = j`$ なので、証人は札に合う。橋を持つ点では、値域の条件を満たす証人を使う。証人の約束の上限は $`q(r)`$ なので、どの上限の約束も含む。2：切り詰めは点の欄を変えず、関係と橋を減らすだけである。3：種には点が無い。$`\square`$

これらの関係は、すべて $`V`$ で定義できる。定義の中の $`\mathcal G`$ は固定した集合なので、定義は循環しない。

## 4.6 測度と主定理

**定義 15（焦点）.** $`a`$ にピン $`i`$ があるとき、$`a`$ と $`\alpha`$ の **焦点** を $`\alpha(i)`$ とする。ピンが無いとき、焦点を記号 $`\top`$ とする。焦点の上の関係 $`\triangleleft`$ を次で定める：値 $`x, y`$ について $`y \triangleleft x \iff y \in \mathrm{TC}(x)`$ とし、すべての値 $`y`$ について $`y \triangleleft \top`$ とする。

$`(b, \beta)`$ が $`(a, \alpha)`$ より **低い** とは、$`b`$ の焦点が $`a`$ の焦点より $`\triangleleft`$ で小さいか、焦点が等しく $`q(b) \lt q(a)`$ であることである。

**補題 6（帰納法）.** $`P(a, \alpha)`$ を $`V`$ で定義できる性質とする。$`\mathrm{Cor}(a, \alpha)`$ を満たすすべての $`(a, \alpha)`$ について、「$`(a, \alpha)`$ より低く $`\mathrm{Cor}`$ を満たすすべての $`(b, \beta)`$ が $`P`$ を満たすなら、$`(a, \alpha)`$ も $`P`$ を満たす」とする。このとき、$`\mathrm{Cor}`$ を満たすすべての $`(a, \alpha)`$ が $`P`$ を満たす。

*証明.* 焦点について、$`V`$ の正則性公理による $`\mathrm{TC}(\{x\})`$ の中の $`\in`$ の帰納法を使う。$`\top`$ は最後に扱う。各焦点の中で、$`q = 0, 1, \ldots, n`$ についての外の帰納法を使う。$`q`$ の値ごとの局面の集合は定義できるので、帰納法の性質も定義できる。$`\square`$

下の図は、「低い」の順を描く。横に焦点、縦に残高をとる。灰色のますが、$`(a, \alpha)`$ より低い組である。

![焦点と残高による低い組の順](04-focus.svg)

**定理 7（安全性）.** 法則を仮定する。$`\mathrm{Cor}(a, \alpha)`$ なら、次の 3 つが成り立つ。

1. $`a \in \mathcal G`$
2. $`\mathrm{Rest}_n(q(a), a, \alpha)`$
3. $`\alpha`$ は自分の札を持つ。

*証明.* 補題 6 を、3 つの連言に使う。$`(a, \alpha)`$ を固定し、それより低いすべての $`(b, \beta)`$ で 3 つが成り立つとする（帰納法の仮定）。

**主張 S.** 焦点が $`(a, \alpha)`$ と等しく、$`q(b) = q(a)`$ で、$`\mathrm{Cor}(b, \beta)`$ を満たすすべての $`(b, \beta)`$ について、$`b \in \mathcal G`$ である。

*主張 S の証明.* 法則 2 により、$`b \to b'`$ を満たすすべての $`b'`$ が $`\mathcal G`$ に入ることを示せばよい。法則 3 で場合を分ける。

- 降りる：性質 5 の 2 で $`\mathrm{Cor}(b', \beta)`$ である。新しいピン $`i`$ と古いピン $`i'`$ は $`i \prec_b i'`$ を満たすので、$`\beta(i) \sqsubset \beta(i')`$ であり、性質 2 の 2 で $`\beta(i) \in \mathrm{TC}(\beta(i'))`$ である。古いピンが無いときは、新しい焦点は $`\top`$ より小さい。よって $`(b', \beta)`$ は低い。帰納法の仮定の 1 で $`b' \in \mathcal G`$ である。
- 書く：補題 8 による。
- 畳む：補題 9 による。帰納法の仮定は使わない。$`\square`$

**2 の証明.** $`q(u) \lt \min(n, q(a))`$、$`\mathrm{Ready}_{q(u)}(u, \xi)`$、$`\mathrm{Fits}(a, \alpha, u, \xi, w)`$ とし、$`w`$ の評価を $`\eta`$ とする。補題 10 で $`\mathrm{Cor}(w, \eta)`$ である。貼り付けは左の残高とピンを保つ。$`\eta`$ は左で $`\alpha`$ に等しい。よって $`w`$ と $`\eta`$ の焦点は $`a`$ と $`\alpha`$ の焦点に等しく、$`q(w) = q(a)`$ である。主張 S により $`w \in \mathcal G`$ である。

**3 の証明.** 表面の点 $`j`$ について $`z = \langle a, \mathrm{Mask}_j(a, \alpha) \rangle`$ とする。マスクの値は $`\alpha(j)`$ より $`\sqsubset`$ で下にあり、$`0 \in \mathrm{dom}(\alpha(j))`$ なので、$`z \in I(\mathrm{dom}(\alpha(j)))`$ である。2 により、$`(a, \alpha)`$ は $`z`$ の位置 $`j`$ での証人である。札の等式により、$`z \in \mathrm{tok}(\alpha(j))`$ である。

**1 の証明.** 主張 S を $`(a, \alpha)`$ 自身に使う。$`\square`$

主張 S は、同じ焦点と同じ残高のすべての局面について成り立つ。2 の証明の貼り付け $`w`$ は、$`a`$ と同じ高さにある。だから帰納法の仮定ではなく主張 S を使う。主張 S を示したあとで、約束 2 を出す。

**定理 1 の証明.** 法則 4 と性質 5 の 3 により、種の符号 $`s`$ について $`\mathrm{Cor}(s, \varnothing)`$ である。定理 7 の 1 により、$`s \in \mathcal G`$ である。$`\square`$

下の図は、定理 7 と定理 1 の証明で、どの補題がどこで使われるかを描く。矢印 A → B は、A が B の証明で使われることを表す。補題 8〜11 は §4.7 で示す。

```mermaid
graph TD
  IH[補題 6 の帰納法の仮定] -->|"仮定の 1"| D[降りる場合]
  IH -->|"仮定の 1 と 3"| L8[補題 8 書く手]
  P5[性質 5] -->|"5 の 2"| D
  P5 -->|"5 の 1 と 2"| L9[補題 9 畳む手]
  L11[補題 11 誕生] --> L8
  L4[補題 4 生の辺で足りる] --> L11
  L4 --> L9
  D --> S[主張 S]
  L8 --> S
  L9 --> S
  S --> T1[定理 7 の 1 整礎]
  S --> T2[定理 7 の 2 約束]
  L10[補題 10 約束の復元] --> T2
  T2 --> T3[定理 7 の 3 自分の札]
  T1 --> TH[定理 1 種の安全性]
  P53[法則 4 と性質 5 の 3] --> TH
```

## 4.7 書く手、畳む手、復元、誕生

**補題 8（書く手）.** 定理 7 の証明の中で、$`b \to b'`$ が書く手の場合とする。このとき $`b' \in \mathcal G`$ である。

*証明.* 法則 3 の列 $`b_0, \ldots, b_e`$ を取る。$`x \le e`$ についての $`V`$ の中の帰納法で、次を示す。

```math
P(x) :\iff \exists \eta\ \bigl[\, \mathrm{Cor}(b_x, \eta) \land b_x \text{ と } \eta \text{ の焦点が } a \text{ と } \alpha \text{ の焦点に等しい} \land q(b_x) = q(b_0) \,\bigr]
```

$`P`$ は $`V`$ で定義できる。

- $`x = 0`$：$`b_0`$ は $`b`$ の切り詰めで、ピンが同じなので、$`\eta = \beta`$ でよい。
- $`x`$ から $`x+1`$：$`q(b_x) = q(b_0) \lt q(b) = q(a)`$ なので、$`(b_x, \eta)`$ は $`(a, \alpha)`$ より低い。帰納法の仮定の 3 で、$`\eta`$ は自分の札を持つ。補題 11 で、$`\mathrm{Cor}(b_{x+1}, \eta')`$ を満たす $`\eta' \supseteq \eta`$ がある。誕生はピンと残高を変えないので、焦点も残高も保たれる。

$`P(e)`$ により、$`(b', \eta)`$ は $`(a, \alpha)`$ より低い。帰納法の仮定の 1 で $`b' \in \mathcal G`$ である。$`\square`$

列の長さ $`e`$ が標準的でなくても、この帰納法は使える。帰納法の仮定は、帰納法の各段階の中で使うだけである。帰納法の性質 $`P`$ は帰納法の仮定に触れないので、定義可能である。

**補題 9（畳む手）.** $`\mathrm{Cor}(b, \beta)`$ とし、$`b \to b'`$ が畳む手で、鍵 $`i`$、印 $`t`$、$`r = \mathrm{bk}_b(t)`$、$`j = j_b(i)`$、切り詰め $`u`$ を持つとする。このとき $`b' \in \mathcal G`$ である。

*証明.*

1. 受け取りを点 $`t`$ と $`r`$ の表面の点 $`j`$ に使う。札 $`\langle r, f \rangle \in \mathrm{tok}(\beta(o_b(t) + j))`$ があり、$`x \prec_r j`$ なら $`f(x) = \beta(o_b(t) + x)`$ である。
2. $`i \equiv_b o_b(t) + j`$ なので、$`\beta(i) = \beta(o_b(t) + j)`$ である。よって $`\langle r, f \rangle \in \mathrm{tok}(\beta(i))`$ である。
3. 性質 5 の 1 により、位置 $`i`$ は $`\mathrm{Rest}_n`$ について支払い済みである。札 $`\langle r, f \rangle`$ が合う $`(r, \gamma)`$ で、$`\mathrm{Rest}_n(\kappa_b(i), r, \gamma)`$ を満たすものがある。$`f = \mathrm{Mask}_j(r, \gamma)`$ である。
4. $`\gamma`$ は $`r`$ の全体の評価であり、次を満たす：$`x \lt j`$ なら $`\gamma(x) = \beta(o_b(i) + x)`$（鍵の範囲での読み）。$`x \prec_r j`$ なら $`\gamma(x) = f(x) = \beta(o_b(t) + x)`$（印の範囲での読み）。$`\mathrm{br}_b(i)`$ なら $`\gamma`$ の値域は $`\mathrm{dom}(\beta(i+1))`$ に含まれる。
5. $`\eta`$ を、左に $`\gamma`$、右に $`\beta`$ を並べた関数とする。生の辺を調べる：$`r`$ と $`u`$ の辺は $`\gamma`$ と $`\beta`$ が評価であることから、支えは 4 の 1 つ目から、イデアルは 4 の 2 つ目から、橋は 4 の 3 つ目から成り立つ。補題 4 で $`\eta`$ は $`b'`$ の評価である。よって $`\mathrm{Fits}(r, \gamma, u, \beta, b')`$ である。
6. $`\mathrm{Cor}(u, \beta)`$（性質 5 の 2）から $`\mathrm{Ready}_n(u, \beta)`$ であり、$`\mathrm{Ready}_{q(u)}(u, \beta)`$ である。$`q(u) \lt q(b) \le n`$、$`q(u) \lt \kappa_b(i)`$、$`q(u) \lt q(r)`$ なので、3 の約束から $`b' \in \mathcal G`$ である。$`\square`$

畳む手では、鍵の点の値が、しおりの局面 $`r`$ の評価を 1 つ持っている。その評価は、支えとイデアルで貼り合わされる点で、現在の値と一致する。約束が、貼り付けた局面の整礎性を直接与える。

下の図は、ゲームの第 3 章の例 7（水準 3、履歴 $`(13, 17)`$）で、札がどこから来て、畳む手でどう読まれるかを描く。$`a`$ は書く手で 3 個目の点が生まれる直前の局面、$`b`$ は畳む直前の局面である。点 2 が生まれるとき、点 1 の値がすでに持つ自分の札が、点 2 の受け取りになる（補題 11）。畳む手は、その札を読む（補題 9）。

![例 7 で札が受け取りになり畳む手で読まれる流れ](04-ticket.svg)

**補題 10（約束の復元）.** $`\mathrm{Cor}(a, \alpha)`$、$`\mathrm{Ready}_{q(u)}(u, \xi)`$ とし、$`w`$ は $`a`$ を左、$`u`$ を右とする貼り付けで、$`\eta`$ は左が $`\alpha`$、右が $`\xi`$ の $`w`$ の評価とする。このとき $`\mathrm{Cor}(w, \eta)`$ である。

*証明.* 左の点は欄が変わらないので、$`a`$ の受け取りと札の等式がそのまま使える。右の点は隠れた点なので、$`\mathrm{Rest}_n`$ について支払い済みであることを示す。右の位置 $`\lvert a \rvert + y`$ の札 $`z`$ について、$`u`$ の位置 $`y`$ での支払いから $`(r, \gamma)`$ と $`\mathrm{Rest}_{q(u)}(\kappa_u(y), r, \gamma)`$ が得られる。上限 $`\kappa_w(\lvert a \rvert + y)`$ の約束で調べる局面 $`u'`$ は $`q(u') \lt \kappa_w(\lvert a \rvert + y) \le \min(q(u), \kappa_u(y))`$ を満たす（切り詰めの条件）。よって $`\mathrm{Rest}_{q(u)}(\kappa_u(y), r, \gamma)`$ が $`u'`$ を扱う。右の点の受け取りは、$`u`$ の受け取りを $`\lvert a \rvert`$ ずらしたものである。$`\square`$

右に貼られた局面の点は、すべて隠れた点になる。その支払いは、$`u`$ の準備にすでに含まれている。上限が $`q(u)`$ より小さいので、$`\mathrm{Rest}`$ の添字は下がる。

**補題 11（誕生）.** $`\mathrm{Cor}(a, \alpha)`$ とし、$`\alpha`$ が自分の札を持つとする。$`b`$ が $`a`$ からの誕生なら、値 $`v`$ があって $`\mathrm{Cor}(b, \alpha \frown v)`$ である。

*証明.* $`m = \lvert a \rvert`$ とする。まず領域 $`U`$ を決め、次に札の集合を決める。

```math
v := \bigl\langle\, U,\ \{ z \in I(U) : z \text{ は } \alpha \text{ について位置 } m \text{ での証人を持つ} \} \,\bigr\rangle
```

$`U`$ は次のように選ぶ。

- 白い点で、親が $`x`$ のとき：$`U = \mathrm{TC}(\{\omega^V, \alpha(x)\})`$ とする。補題 3 の 1 により、$`\alpha(x) \sqsubset v`$ であり、$`x \prec_a y`$ を満たす黒い $`y`$ について $`v \sqsubset \alpha(y)`$ である。
- 黒い点で、最後の点 $`m-1`$ が表面の点のとき：このとき点 $`m-1`$ は新しく橋を持ちうる。$`\mathrm{tok}(\alpha(m-1))`$ の各札は証人を持つ（札の等式）。$`V`$ の **収集公理** により、集合 $`T`$ で、各札が値域を $`T`$ に含む証人を持つものがある。補題 3 の 2 で、$`\mathrm{ran}(\alpha) \cup T \subseteq V_\lambda`$ となる $`\lambda`$ を取り、$`U = V_\lambda`$ とする。
- 黒い点で、それ以外のとき：$`\mathrm{ran}(\alpha) \subseteq V_\lambda`$ となる $`\lambda`$ を取り、$`U = V_\lambda`$ とする。

次に $`\mathrm{Cor}(b, \alpha \frown v)`$ を確かめる。

- 評価であること：新しい矢を補題 4 で調べる。黒い点ではすべての古い値が $`\sqsubset v`$ であり、白い点では上の 2 つの関係が成り立つ。
- 新しい点の受け取り：$`\mathrm{bk}_b(m) = a`$、$`o_b(m) = 0`$ なので、必要な受け取りは、$`a`$ の各表面の点 $`j`$ についての $`\langle a, \mathrm{Mask}_j(a, \alpha) \rangle \in \mathrm{tok}(\alpha(j))`$ である。これは $`\alpha`$ が自分の札を持つことそのものである。古い点の受け取りは変わらない。
- 新しい点の札の等式：$`v`$ の定義による。新しい点は橋を持たない。
- 古い点：札の等式は、左の値と次の点の領域だけで決まる。新しく橋を持つ点 $`m-1`$ では、$`T \subseteq U`$ により、値域が $`\mathrm{dom}(v)`$ に含まれる証人がある。$`\square`$

領域 $`U`$ は札の集合より先に決まる。札の集合は $`\alpha`$ と $`U`$ だけで決まる。よって定義は循環しない。

収集公理は、黒い点が前の表面の点に橋をかけるときにだけ使う。証人は一意でなく、ZF には証人を 1 つずつ定義可能に選ぶ方法が無い。収集公理は、各札について少なくとも 1 つの証人の値域を含む集合を与える。白い点は橋を作らないので、収集公理を使わない。

## このリポジトリでの使われ方

| 使う章 | 使う言葉 |
|---|---|
| [3. 下界 1](03-lower-presentation.md) | 定理 1 |
| [5. 下界 3](05-lower-transfer.md) | $`V`$ の局面、$`\mathcal A`$、$`\mathcal G`$、局面の欄、切り詰め、モデルの中の誕生、モデルの中の貼り付け、法則、補題 4、補題 6、定理 1 |
