[←← Root](../README.md) | [← Previous](08-upper-generic.md)

# 9. 上界 4：ZF のモデルと矛盾

前提

| 章 | ここで使う言葉 |
|---|---|
| [1. ZF の証明論的順序数](01-pto.md) | 文字どおりの組、$`\delta`$、$`\varphi`$、数の領域 $`\mathrm{NumDom}`$、演算のグラフ、翻訳 $`\chi^I`$、$`\mathrm{Min}_L`$、性質 1 |
| [6. 上界 1](06-upper-reply.md) | 記録、補題 1、定理 3 |
| [7. 上界 2](07-upper-sites.md) | 仮定（負け）、場、対象、ラベル、本体の条件、基本の辺、$`\mathrm{Down}`$、$`\mathrm{Black}`$、強い所属 $`\in_a`$、性質 8、補題 10〜15 |
| [8. 上界 3](08-upper-generic.md) | 辺、項、標本、$`\forall^U`$、極限、定理 1、補題 2、強制関係 $`\Vdash`$、$`\mathrm{rk}`$、性質 3、極限の構造 $`(\mathcal V, \varepsilon)`$、定理 4、定理 7、$`\mathcal N`$、補題 8、定理 9、定理 10 |

この章で、第 6 章の定理 3 の証明を終える。仮定（負け）のもとで、ZF のモデル $`\mathcal Z`$ を作り、$`\mathcal Z`$ で $`\mathrm{Min}_L`$ が成り立たないことを示す。ZF が $`\mathrm{Min}_L`$ を証明するなら、健全性定理で $`\mathcal Z \models \mathrm{Min}_L`$ となり、矛盾する。

流れは次のとおりである。

```mermaid
graph TD
  G[極限 U] --> V[構造 V と epsilon]
  V --> R[生の宇宙の公理]
  R --> Q[外延的な商 Z]
  N[算術 N] --> W[行と omega]
  Q --> W
  W --> B[omega と N の一致]
  B --> S[応答の集合]
  S --> X[矛盾]
```

## 9.1 ラベルと辺

**定義 1（ラベル）.** ラベルの集合 $`\Lambda`$ を次で定める。

- $`\mathrm{cut}(A, \nu)`$：$`A`$ は集合の言語の論理式で、1 つの変数と有限個のパラメータを持つ。$`\nu`$ はパラメータの位置の記録である。段階は $`\mathrm{gr} = \mathrm{rk}(A)`$ で、有効である。
- $`\mathrm{row}(i)`$（$`i \in \mathbb N`$）、$`\mathrm{numbers}`$、$`\mathrm{answers}`$：段階は 0 で、有効でない。

**定義 2（行）.** 場 $`a`$ の対象 $`u`$ と $`i \in \mathbb N`$ について、$`\mathrm{Row}_a(i, u)`$ を次で定める：$`u`$ は白く、ラベル $`\mathrm{row}(i)`$ を持ち、$`i = k + 1`$ なら $`\mathrm{Down}_a(y, u)`$ かつ $`\mathrm{Row}_a(k, y)`$ を満たす $`y`$ がある。

$`\mathrm{Row}_a(i, u)`$ は、行 $`0, 1, \ldots, i`$ の有限の鎖で確かめられる。所属の関係を再帰的に使わない。

**定義 3（基本の辺と本体の条件）.**

- $`E_{\mathrm{base}}(a, u, v)`$ は、次のどれかが成り立つことである。
  - $`v`$ がラベル $`\mathrm{row}(i)`$ を持ち、$`j \lt i`$ について $`\mathrm{Row}_a(j, u)`$。
  - $`v`$ がラベル $`\mathrm{numbers}`$ を持ち、ある $`i`$ について $`\mathrm{Row}_a(i, u)`$。
  - $`v`$ がラベル $`\mathrm{answers}`$ を持ち、ある $`i`$ について、$`i`$ が記録 $`S_a`$ に現れ、$`\mathrm{Row}_a(i, u)`$。
- $`\mathrm{cut}(A, \nu)`$ の本体の条件 $`\mathrm{Body}(E, a, j, u)`$ は、$`\nu`$ が記録する位置（$`j`$ より前）にあるパラメータの対象 $`\vec\rho`$ について、$`a \Vdash_E A[u, \vec\rho]`$ が成り立つことである。

$`D_L \subseteq \mathbb N`$ なので、応答は自然数である。

本体の条件は第 7 章の 2 つの性質を満たす（第 8 章の性質 3）。よって、第 7 章の定義 11 で強い所属 $`\in`$ が定まる。$`\in`$ は移動で保たれ、$`\mathrm{Down}`$ に含まれる（第 7 章の性質 8）。第 8 章の辺 $`E`$ として $`\in`$ を使う。第 8 章の定理 1 の極限 $`U`$ を 1 つ固定し、極限の構造を $`(\mathcal V, \varepsilon)`$ とする。

$`\mathcal V`$ の要素 $`X = [t]`$、$`Y = [t']`$ について、$`\mathrm{Down}(X, Y) :\iff \forall^U x.\ \mathrm{Down}_{x.a}(x.\mathrm{obj}(t), x.\mathrm{obj}(t'))`$ とする。$`\mathrm{Black}(X)`$ も同様に定める。

## 9.2 生の宇宙

**定理 1（生の宇宙の公理）.** $`(\mathcal V, \varepsilon)`$ で次が成り立つ。等号は $`\mathcal V`$ の等号である。

1. （空集合）要素を持たない $`X`$ がある。
2. （対）$`X, Y`$ について、$`Z \mathrel{\varepsilon} P \iff Z = X \lor Z = Y`$ を満たす $`P`$ がある。
3. （和集合）$`X`$ について、$`Z \mathrel{\varepsilon} P \iff \exists Y \mathrel{\varepsilon} X\ (Z \mathrel{\varepsilon} Y)`$ を満たす $`P`$ がある。
4. （正則性）空でない集合は $`\varepsilon`$ について極小な要素を持つ。
5. （推移的な包）各 $`X`$ は、ある推移的な集合の要素である。
6. （生の冪集合）各 $`X`$ について $`P`$ があって、$`X`$ の部分集合 $`Y`$（$`\forall Z\,(Z \mathrel{\varepsilon} Y \to Z \mathrel{\varepsilon} X)`$）のそれぞれに、同じ要素を持つ $`Y' \mathrel{\varepsilon} P`$ がある。
7. （分出）パラメータつきの論理式 $`\psi`$ について、$`Z \mathrel{\varepsilon} P \iff Z \mathrel{\varepsilon} X \land \psi(Z)`$ を満たす $`P`$ がある。
8. （収集）パラメータつきの論理式 $`\theta`$ について、$`\forall Z \mathrel{\varepsilon} X\ \exists Y\ \theta(Z, Y)`$ なら、$`\forall Z \mathrel{\varepsilon} X\ \exists Y \mathrel{\varepsilon} P\ \theta(Z, Y)`$ を満たす $`P`$ がある。

無限公理はここに含めない（§9.4）。外延性は成り立つとは限らない（§9.3）。

証明は、次の 2 つの補題からの組み立てである。

**補題 2（屋根）.** $`X, Y`$ について、黒い $`P`$ があって、$`\mathrm{Down}(X, P)`$、$`\mathrm{Down}(Y, P)`$ であり、すべての $`Z`$ について $`Z \mathrel{\varepsilon} P \iff \mathrm{Down}(Z, P)`$ である。

*証明.* ほとんどの標本で、親を $`\bot`$ として黒い点を 1 個書く。新しい点は、すべての古い対象の上にある。この対象を補題 2 の 1（第 8 章）で項として名指す。黒い対象の要素は、下にある対象の全体である（第 7 章の性質 8 の 3）。$`\square`$

**補題 3（切り出し）.** $`B`$ が黒く、$`\mathrm{Down}(X, B)`$ とし、$`\psi`$ をパラメータつきの論理式とする。このとき $`P`$ があって、$`\mathrm{Down}(X, P)`$、$`\mathrm{Down}(P, B)`$ であり、すべての $`Z`$ について $`Z \mathrel{\varepsilon} P \iff \mathrm{Down}(Z, P) \land \psi(Z)`$ である。

*証明.* $`\psi`$ を強制の形の論理式 $`A`$ と、パラメータの項に書き直す。

- 作る：ほとんどの標本で、第 7 章の補題 12 で、$`X`$ の上にラベル $`\mathrm{cut}(A, \nu)`$ の白い点を置く。$`\nu`$ はパラメータの今の位置を記録する。この点は鍵の条件を持ち、$`B`$ の下にある。項として名指して $`P`$ とする。
- （$`\Rightarrow`$）$`Z \mathrel{\varepsilon} P`$ とする。ほとんどの標本で $`\in`$ が成り立つ。$`P`$ は有効なラベルを持つ白い点なので、所属は封による。封を開く（第 7 章の補題 10）。段階 $`\mathrm{rk}(A) + 1`$ の移動の先で、本体の条件 $`\Vdash A[Z, \vec\rho]`$ が成り立つ。鍵の範囲の前の部分は戻されるので、$`\vec\rho`$ はパラメータの像である。閉じる規則（第 8 章の補題 2 の 2）で、ほとんどの標本で $`\Vdash A[Z, \text{パラメータ}]`$ である。真理の補題で $`\psi(Z)`$ である。
- （$`\Leftarrow`$）$`\mathrm{Down}(Z, P)`$ と $`\psi(Z)`$ とする。真理の補題で、ほとんどの標本で $`\Vdash A`$ が成り立つ。封をする（第 7 章の補題 11）。その仮定は、強制関係の安定性（第 8 章の性質 3 の 1）で満たされる。段階 1 の移動の先で $`\in`$ が成り立つ。閉じる規則で、ほとんどの標本で $`\in`$ が成り立つ。$`\square`$

黒い点は「下にあるものすべて」を集め、白い点は「下にあるもののうち論理式を満たすもの」を集める。

下の図は、1 つの標本での屋根と切り出しの点を描く。

![屋根と切り出し](09-roof-cut.svg)

**定理 1 の証明.**

以下で $`B_X`$ を、補題 2 で $`X`$ と $`X`$ から作った屋根とする。$`B_X`$ は黒く $`\mathrm{Down}(X, B_X)`$ なので、$`X \mathrel{\varepsilon} B_X`$ である。$`\varepsilon \subseteq \mathrm{Down}`$ と $`\mathrm{Down}`$ の推移律を何度も使う。

- 分出：補題 3 を $`X`$、$`B_X`$、論理式 $`Z \mathrel{\varepsilon} X \land \psi(Z)`$ に使い、$`P`$ を得る。$`Z \mathrel{\varepsilon} X`$ なら $`\mathrm{Down}(Z, X)`$ と $`\mathrm{Down}(X, P)`$ から $`\mathrm{Down}(Z, P)`$ なので、$`Z \mathrel{\varepsilon} P \iff Z \mathrel{\varepsilon} X \land \psi(Z)`$ である。
- 空集合：分出で $`\psi`$ を偽とする。
- 対：$`X`$ と $`Y`$ の屋根 $`B`$ では $`X, Y \mathrel{\varepsilon} B`$ である。$`B`$ を $`Z = X \lor Z = Y`$ で分出する。
- 和集合：$`Z \mathrel{\varepsilon} Y \mathrel{\varepsilon} X`$ なら $`\mathrm{Down}(Z, B_X)`$ なので $`Z \mathrel{\varepsilon} B_X`$ である。$`B_X`$ を $`\exists Y \mathrel{\varepsilon} X\ (Z \mathrel{\varepsilon} Y)`$ で分出する。
- 正則性：第 8 章の定理 7。
- 推移的な包：$`B_X`$ そのもの。$`W \mathrel{\varepsilon} Z \mathrel{\varepsilon} B_X`$ なら $`\mathrm{Down}(W, B_X)`$ なので $`W \mathrel{\varepsilon} B_X`$ である。
- 生の冪集合：$`P = B_X`$ とする。$`X`$ の部分集合 $`Y`$ について、補題 3 を $`X`$、$`B_X`$、論理式 $`Z \mathrel{\varepsilon} Y`$ に使い、$`Y'`$ を得る。$`Z \mathrel{\varepsilon} Y`$ なら $`Z \mathrel{\varepsilon} X`$ なので $`\mathrm{Down}(Z, Y')`$ であり、$`Y'`$ は $`Y`$ と同じ要素を持つ。$`\mathrm{Down}(Y', B_X)`$ なので $`Y' \mathrel{\varepsilon} B_X`$ である。
- 収集：第 7 章の補題 13 で束を作り、黒い $`Q`$ を項として名指す。$`Q`$ は入力 $`Z`$ を選ぶ前に決める。$`Z \mathrel{\varepsilon} X`$ と $`\theta(Z, Y)`$ について、真理の補題で $`\theta`$ を強制に直す。第 7 章の補題 14 で、$`Q`$ の下にある証人 $`Y'`$ を移動の先に作る。補題 2 の 1（第 8 章）で $`Y'`$ を項として名指す。$`Q`$ は黒いので $`Y' \mathrel{\varepsilon} Q`$ であり、真理の補題で $`\theta(Z, Y')`$ である。$`\square`$

定理 1 の各項目と、使う補題の関係は次のとおりである。

```mermaid
graph TD
  L2[補題2 屋根] --> BX[屋根 B_X]
  L3[補題3 切り出し] --> SEP[分出]
  BX --> SEP
  SEP -->|"ψ を偽にする"| EMP[空集合]
  L2 -->|"X と Y の屋根"| PAIR[対]
  SEP --> PAIR
  BX --> UNI[和集合]
  SEP --> UNI
  BX --> TC[推移的な包]
  BX --> POW[生の冪集合]
  L3 --> POW
  L7[第7章 補題13と14] --> COL[収集]
  T4[第8章 定理4 真理の補題] --> COL
  T7[第8章 定理7] --> REG[正則性]
```

## 9.3 外延的な商

$`(\mathcal V, \varepsilon)`$ では、同じ要素を持つ 2 つの集合が等しいとは限らない。双模倣で割って、外延的にする。

**定義 4（双模倣）.** $`(\mathcal V, \varepsilon)`$ の Kuratowski の順序対を使って、集合 $`R`$ を 2 項関係として読む。関係 $`R`$ が **双模倣** であるとは、$`(X, Y) \in R`$ のとき、$`X`$ の各要素に $`R`$ で結ばれる $`Y`$ の要素があり、その逆も成り立つことである。

```math
X \simeq Y :\iff \text{集合で表される双模倣 } R \text{ があって } (X, Y) \in R
```

```math
X \mathrel{\tilde\varepsilon} Y :\iff \exists Z \mathrel{\varepsilon} Y\ (X \simeq Z)
```

$`\simeq`$ と $`\tilde\varepsilon`$ は、$`(\mathcal V, \varepsilon)`$ の一階の論理式で書ける。

**補題 4.**

1. $`\simeq`$ は同値関係であり、$`\tilde\varepsilon`$ は $`\simeq`$ について両側で合同である。
2. 論理式で定義できる双模倣 $`P`$ について、$`P(X, Y)`$ なら $`X \simeq Y`$ である。
3. （外延性）$`\forall Z\,(Z \mathrel{\tilde\varepsilon} X \leftrightarrow Z \mathrel{\tilde\varepsilon} Y)`$ なら $`X \simeq Y`$ である。

*証明.* 2：$`X`$ と $`Y`$ を含む推移的な包の上に $`P`$ を制限し、生の冪集合と分出で集合として表す。クラス全体を集める必要は無い。3：関係「$`\simeq`$ であるか、$`(X, Y)`$ である」は定義できる双模倣なので、2 を使う。1 も同じ方法で示す。$`\square`$

**定理 5（商のモデル）.** $`(\mathcal V, \varepsilon)`$ に無限公理（§9.4 の補題 8）が成り立つとき、$`(\mathcal V, \simeq, \tilde\varepsilon)`$ は、$`\simeq`$ を等号と読んで ZF を満たす。$`\mathcal Z := \mathcal V / \simeq`$ に $`\tilde\varepsilon`$ から決まる所属を入れたものは、ZF のモデルである。

*証明.* 公理ごとに、定理 1 の生の公理から示す。

| 公理 | 使う生の公理 |
|---|---|
| 等号の公理 | 補題 4 の 1 |
| 外延性 | 補題 4 の 3 |
| 空集合、対、和集合 | 定理 1 の 1、2、3 |
| 冪集合 | 生の冪集合で $`P`$ を取り、$`\tilde\varepsilon`$ で $`X`$ に含まれる要素を分出する。部分集合 $`Z`$ について、$`\{U \mathrel{\varepsilon} X : U \mathrel{\tilde\varepsilon} Z\}`$ のコピーを取ると、外延性で $`Z \simeq`$ コピー |
| 無限 | §9.4 の補題 8 |
| 正則性 | $`X`$ の推移的な包の中で $`\{Y : Y \mathrel{\tilde\varepsilon} X\}`$ を分出し、生の正則性を使う |
| 分出 | 生の分出。論理式は $`\simeq`$ で不変なものに読み替える |
| 置換 | 生の収集と分出 |

$`\mathcal Z`$ は、$`\simeq`$ を等号とするモデルの商である。等号の公理が成り立つので、$`\mathcal Z`$ は同じ文を満たす。$`\square`$

ここでの ZF は選択公理を含まない。

$`\mathrm{val} : \mathcal V \to \mathcal Z`$ を商への写像とする。$`\mathrm{val}(X) = \mathrm{val}(Y) \iff X \simeq Y`$、$`\mathrm{val}(X) \in \mathrm{val}(Y) \iff X \mathrel{\tilde\varepsilon} Y`$ である。$`\mathcal Z`$ で定義できる性質は、$`\mathrm{val}`$ で引き戻すと $`\mathcal V`$ で定義できる。

下の図は、双模倣の例と、$`\mathrm{val}`$ による商への写り方を描く。図の V は $`\mathcal V`$ である。

![双模倣と商](09-bisim.svg)

## 9.4 行と無限公理

**定義 5（行の代表）.** $`i \in \mathcal N`$（第 8 章の定義 8）と $`X \in \mathcal V`$ について、$`X`$ が **$`i`$ の行を代表する** とは、項 $`t, u`$ があって、$`\langle t \rangle = i`$、$`[u] = X`$、$`\forall^U x.\ \mathrm{Row}_{x.a}(x.\mathrm{num}(t), x.\mathrm{obj}(u))`$ であることである。

行の添字は、項の数の座標である。1 つの $`i`$ に、$`=`$ で異なる代表が多くありうる。$`i`$ の行は、フォン・ノイマンの数 $`\{0, 1, \ldots, i-1\}`$ を表す。

**補題 6（行の性質）.**

1. （全域）すべての $`i \in \mathcal N`$ は代表を持つ。
2. （開く）$`X`$ が $`i`$ の行を代表し $`Z \mathrel{\varepsilon} X`$ なら、$`Z`$ はある $`j \lt i`$ の行を代表する。
3. （詰める）$`X`$ が $`i`$ の行を代表し $`j \lt i`$ なら、$`j`$ の行を代表する $`Z \mathrel{\varepsilon} X`$ がある。
4. （数の集合）$`I \in \mathcal V`$ があって、$`Z \mathrel{\varepsilon} I`$ と「$`Z`$ がある $`i`$ の行を代表する」が同値であり、すべての $`i`$ が $`I`$ の要素の代表を持つ。
5. （最小の不一致）$`\simeq`$ で異なる 2 つの代表を持つ $`i`$ があれば、そのような $`i`$ の最小のものがある。

*証明.* 1：ほとんどの標本で、ある黒い点の下に、ラベル $`\mathrm{row}(0), \ldots, \mathrm{row}(i)`$ の白い点の鎖を書く。白い点は、親の上で、親の上にある黒い点の下に置かれる。2、3：$`\mathrm{row}(i)`$ のラベルの基本の辺と、補題 2 の 1（第 8 章）による。大小は $`\mathcal N`$ の大小に移す。4：まず黒い点 $`W`$ を書き、その上にラベル $`\mathrm{numbers}`$ の白い点 $`p`$ を置く。各行は、あとの書く手で $`W`$ の下に書く。$`W`$ を先に決めるので、$`p`$ はすべての添字に使える。$`I = [p]`$ である。5：「$`i`$ の 2 つの代表が $`\simeq`$ で異なる」は、数の座標と対象の条件が混ざった判定である。第 8 章の定理 10 を使う。$`\square`$

下の図は、1 つの標本での行の鎖と、4 の証明の点 $`W`$、$`p`$ を描く。

![行の鎖とラベル numbers の点](09-rows.svg)

**補題 7.** $`X, Y`$ が同じ $`i`$ の行を代表するなら、$`X \simeq Y`$ である。

*証明.* 最小の不一致 $`k`$ を取る（補題 6 の 5）。$`k`$ の 2 つの代表の要素は、$`k`$ より小さい行の代表であり（開く）、相手側にも同じ添字の代表がある（詰める）。それらは最小性により $`\simeq`$ である。外延性（補題 4 の 3）で、$`k`$ の 2 つの代表は $`\simeq`$ であり、矛盾する。$`\square`$

**補題 8（無限）.** $`I`$ は、$`\tilde\varepsilon`$ で要素を持たないすべての集合を含み、$`\tilde\varepsilon`$ についての後者で閉じている（$`\simeq`$ を除いて）。

*証明.* $`\mathcal N`$ は真の算術を満たす（第 8 章の定理 9）。よって $`j \lt 0`$ となる $`j`$ は無く、$`j \lt i + 1 \iff j = i \lor j \lt i`$ である。補題 6 と補題 7 で、0 の行は空であり、$`i + 1`$ の行は $`i`$ の行の後者である。$`\square`$

## 9.5 $`\omega`$ と $`\mathcal N`$ の一致

$`\mathcal Z`$ で、$`i \in \mathcal N`$ の行の値を $`c(i) := \mathrm{val}(X)`$（$`X`$ は $`i`$ の行の代表）とする。補題 7 により、$`c(i)`$ は代表によらない。

**補題 9.** $`\mathcal Z`$ のすべての集合 $`W`$ について、$`c(i) \notin W`$ となる $`i`$ があれば、そのような $`i`$ の最小のものがある。

*証明.* 「$`i`$ の行の代表が $`W`$ の代表に $`\tilde\varepsilon`$ で入らない」は混ざった判定である。第 8 章の定理 10 を使う。$`\square`$

**定理 10.** $`\mathrm{val}(I) = \omega^{\mathcal Z}`$ であり、$`c : \mathcal N \to \omega^{\mathcal Z}`$ は全単射で、$`i \lt j \iff c(i) \in c(j)`$ を満たす。

*証明.* 補題 8 で $`\mathrm{val}(I)`$ は帰納的である。帰納的な $`W`$ について、$`c(i) \notin W`$ となる最小の $`i`$ を取る（補題 9）。$`\mathcal N`$ は真の算術を満たすので、$`i = 0`$ か、ある $`j \lt i`$ で $`i = j + 1`$ である。どちらも $`W`$ が帰納的であることに反する。よって $`\mathrm{val}(I) \subseteq W`$ であり、$`\mathrm{val}(I) = \omega^{\mathcal Z}`$ である。全射は補題 6 の 4 による。単射と大小は、$`\mathcal Z`$ の正則性（$`x \notin x`$）と $`\mathcal N`$ の三分律による。$`\square`$

**定理 11（演算のグラフの正しさ）.** $`\mathcal Z`$ で、第 1 章の演算のグラフ（$`I = \omega^{\mathcal Z}`$）は、$`c(0)`$、$`c(1)`$、$`c(i + j)`$、$`c(i \times j)`$ を定義する。よって、算術の論理式 $`\chi`$ と $`\vec i \in \mathcal N`$ について、

```math
\mathcal Z \models \chi^{\omega}(c(\vec i)) \iff \mathcal N \models \chi(\vec i)
```

*証明の概略.* 足し算の跡（第 1 章の定義 3）について、「$`(i, j)`$ の跡が存在し、終点が $`c(i + j)`$ である」を $`i`$ について示す。この性質は、$`\mathcal N`$ の演算 $`i \mapsto i + j`$ と $`\mathcal Z`$ の所属が混ざっている。$`\mathcal N`$ の算術の論理式でも、$`\mathcal Z`$ の内部の添字による論理式でもないので、Łoś の定理も ZF の帰納法も直接には使えない。そこで、最初の失敗の存在（第 8 章の定理 10 を、補題 9 と同じ形で使う）と、$`\mathcal N`$ の各要素が 0 か後者であることから示す。跡の一意性は、$`\mathcal Z`$ の中の $`\omega`$ についての帰納法で示す。掛け算も同じである。後半は $`\chi`$ についての帰納法である。$`\square`$

## 9.6 応答の集合と矛盾

**補題 12（受け取った応答）.** 項 $`t`$ について、$`\forall^U x.\ x.\mathrm{num}(t) \text{ が記録 } S_{x.a} \text{ に現れる}`$ とき、$`t`$ は **受け取られた** という。

1. 受け取られた項がある。
2. $`t`$ が受け取られたなら、$`\mathcal N \models \delta(\langle t \rangle)`$ である。
3. $`t`$ が受け取られたなら、受け取られた $`u`$ があって $`\mathcal N \models \varphi(\langle u \rangle, \langle t \rangle)`$ である。

*証明.* 1：第 7 章の補題 15 の 1 を要求とし、極限の証人の性質で項にする。2：記録の応答は $`D_L`$ の要素なので、各標本で $`\mathbb N \models \delta`$ である。Łoś の定理（第 8 章の定理 9）を使う。3：第 7 章の補題 15 の 2 を $`y = x.\mathrm{num}(t)`$ に使う。応答 $`x'`$ は $`x' \lt_L y`$、すなわち $`\mathbb N \models \varphi(x', y)`$ を満たす。数の座標を持つ項として名指し（第 8 章の補題 8 と同じ方法）、Łoś の定理を使う。記録は移動で減らないので、受け取りは保たれる。$`\square`$

**補題 13（応答の集合）.** $`\mathcal Z`$ の集合 $`S`$ があって、次が成り立つ。

```math
z \in S \iff \text{受け取られた項 } t \text{ があって } z = c(\langle t \rangle)
```

*証明.* 補題 6 の 4 と同じく、黒い点 $`W`$ の上にラベル $`\mathrm{answers}`$ の白い点 $`p`$ を置く。基本の辺により、$`p`$ の要素は、記録に現れる添字の行である。受け取られた各項について、その添字の行を $`W`$ の下に書く。$`S = \mathrm{val}([p])`$ とする。$`\square`$

**定理 3（第 6 章）の証明.** 仮定（負け）のもとで、ZF が $`\mathrm{Min}_L`$ を証明するとして矛盾を導く。健全性定理で $`\mathcal Z \models \mathrm{Min}_L`$ である。$`\mathrm{Min}_L`$ を $`I = \omega^{\mathcal Z}`$ と補題 13 の $`S`$ に使う。

- $`\omega^{\mathcal Z}`$ は数の領域である。
- $`S \subseteq \omega^{\mathcal Z}`$ であり、$`S`$ の各要素は $`\delta^{\omega}`$ を満たす（補題 12 の 2、定理 11）。
- $`S`$ は空でない（補題 12 の 1）。

よって、$`S`$ の要素 $`z = c(\langle t \rangle)`$（$`t`$ は受け取られた項）で、$`S`$ のどの $`y`$ についても $`\varphi^{\omega}(y, z)`$ でないものがある。補題 12 の 3 で、受け取られた $`u`$ について $`\mathcal N \models \varphi(\langle u \rangle, \langle t \rangle)`$ である。定理 11 で $`\mathcal Z \models \varphi^{\omega}(c(\langle u \rangle), z)`$ であり、$`c(\langle u \rangle) \in S`$ である。これは $`z`$ の最小性に反する。$`\square`$

下の図は、$`S`$ と $`\mathrm{Min}_L`$ から矛盾が出る流れを描く。

![応答の集合と矛盾](09-answers.svg)

ゲームの言葉では、相手は「次」の問いに、常により小さい応答を返す。極限では、受け取った応答の集合 $`S`$ は最小元を持たない。一方、ZF が $`\mathrm{Min}_L`$ を証明するなら、ZF のモデル $`\mathcal Z`$ で $`S`$ は最小元を持つ。この矛盾により、ある水準 $`n`$ で $`(\mathrm{seed}_n, ())`$ は勝ちである。

$`L`$ が許容的であることは、この証明で使わない。ZF の証明は、最後に健全性定理を通してだけ使う。$`\mathcal Z`$ は ZF の証明を見る前に、仮定（負け）だけから作られる。

## このリポジトリでの使われ方

| 使う章 | 使う言葉 |
|---|---|
| [6. 上界 1](06-upper-reply.md) | 定理 3 の証明 |
