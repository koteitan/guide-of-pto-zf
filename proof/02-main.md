[←← Root](../README.md) | [← Previous](01-pto.md) | [Next →](03-lower-presentation.md)

# 2. 主定理と証明の形

前提

| 章 | ここで使う言葉 |
|---|---|
| [ゲーム 2. 手](../dots-game/02-moves.md) | 1 手 $`\to_n`$、履歴、合法、$`T_n`$、性質 1 |
| [ゲーム 5. 順位と順序型](../dots-game/05-rank.md) | 整礎、順位 $`\mathrm{rk}_n`$、$`\rho_n`$、$`\rho`$、KB 順序 $`\lt_{\mathrm{KB}}`$、定理 1、補題 2、系 3、$`D`$、$`\lt_D`$、$`\Vert\mathrm{Dots}\Vert`$、性質 3、主定理 |
| [1. ZF の証明論的順序数](01-pto.md) | 提示、$`D_L`$、$`\lt_L`$、$`\Vert\mathrm{ZF}\Vert`$、性質 2 |

この章は、主定理を 3 つの定理に分け、それらから主定理を導く。3 つの定理は第 3 章から第 9 章で示す。

## 2.1 主定理

**主定理.**

```math
\Vert\mathrm{ZF}\Vert = \rho = \Vert\mathrm{Dots}\Vert
```

- $`\Vert\mathrm{ZF}\Vert`$ は ZF の証明論的順序数である（第 1 章の定義 7）。
- $`\rho = \sup_n \rho_n`$ はゲームの順位である（ゲームの第 5 章の定義 2）。
- $`\Vert\mathrm{Dots}\Vert`$ は、水準つき KB 順序の順序型である（ゲームの第 5 章の定義 5）。その順序 $`(D, \lt_D)`$ は原始再帰的である。

この解説では、不等式 $`\rho \le \Vert\mathrm{ZF}\Vert`$ を **$`\Vert\mathrm{ZF}\Vert`$ の下界**、不等式 $`\Vert\mathrm{ZF}\Vert \le \rho`$ を **$`\Vert\mathrm{ZF}\Vert`$ の上界** と呼ぶ。

## 2.2 3 つの定理

**定理 A（水準の被覆）.** すべての $`n`$ について、提示 $`L`$ と、順序を保つ単射

```math
e : (T_n, \lt_{\mathrm{KB}}) \to (D_L, \lt_L)
```

がある。すなわち $`s \lt_{\mathrm{KB}} t \iff e(s) \lt_L e(t)`$ である。

下の図は、定理 A の単射 $`e`$ の形を描く。

![木 T_n の KB 順序と、D_L への順序を保つ単射 e](02-embedding.svg)

定理 A は第 3 章から第 5 章で示す。

**定理 B（提示の上界）.** すべての提示 $`L`$ について、ある $`n`$ で次が成り立つ。

```math
\mathrm{otp}(D_L, \lt_L) \le \rho_n
```

定理 B は第 6 章から第 9 章で示す。

**補題 C（有限個の水準を 1 つの水準に入れる）.** すべての $`k`$ について、ある $`n`$ で次が成り立つ。

```math
\sum_{i \lt k} \mathrm{otp}(T_i, \lt_{\mathrm{KB}}) \le \rho_n
```

補題 C は第 3 章で、定理 A の証明と定理 B を使って示す。

定理 A は、ゲームの第 5 章の定理 1（各水準の整列性）を含む。$`(D_L, \lt_L)`$ は整列順序であり（第 1 章の性質 2）、$`e`$ はそこへの順序を保つ単射だからである。よって、ゲームの第 5 章で定理 1 を仮定して述べたこと（$`\rho_n`$ の定義、補題 2、系 3）は、定理 A のあとでは仮定なしに成り立つ。

## 2.3 主定理の証明

**$`\rho \le \Vert\mathrm{ZF}\Vert`$ の証明.** $`n`$ を固定する。定理 A の $`L`$ と $`e`$ を取る。系 3（ゲームの第 5 章）と $`e`$ から、次が成り立つ。

```math
\rho_n \lt \mathrm{otp}(T_n, \lt_{\mathrm{KB}}) \le \mathrm{otp}(D_L, \lt_L) \le \Vert\mathrm{ZF}\Vert
```

$`n`$ についての上限を取ると $`\rho \le \Vert\mathrm{ZF}\Vert`$ である。$`\square`$

**$`\Vert\mathrm{ZF}\Vert \le \rho`$ の証明.** 定理 B により、すべての提示 $`L`$ について $`\mathrm{otp}(D_L, \lt_L) \le \rho_n \le \rho`$ となる $`n`$ がある。$`L`$ についての上限を取ればよい。$`\square`$

下の図は、2 つの不等式の証明を順序数の線の上に描く。

![下界と上界の証明に出てくる順序数の並び](02-two-bounds.svg)

**$`\rho = \Vert\mathrm{Dots}\Vert`$ の証明.** ゲームの第 5 章の性質 3 により、$`\Vert\mathrm{Dots}\Vert = \sum_n \mathrm{otp}(T_n, \lt_{\mathrm{KB}})`$ である。

- $`\rho_n \lt \mathrm{otp}(T_n, \lt_{\mathrm{KB}}) \le \Vert\mathrm{Dots}\Vert`$ なので、$`\rho \le \Vert\mathrm{Dots}\Vert`$ である。
- 逆向きを示す。$`\alpha \lt \Vert\mathrm{Dots}\Vert`$ とする。順序和のある要素 $`(i, s)`$ について、$`\alpha`$ は $`(i, s)`$ より前の要素の順序型である。その要素はすべて水準 $`i`$ 以下にあるので、$`\alpha \lt \sum_{i' \lt i+1} \mathrm{otp}(T_{i'}, \lt_{\mathrm{KB}})`$ である。補題 C により、右辺はある $`\rho_n`$ 以下である。よって $`\alpha \lt \rho`$ である。$`\alpha`$ は任意なので $`\Vert\mathrm{Dots}\Vert \le \rho`$ である。$`\square`$

下の図は、逆向きの証明を描く。

![順序和の中の要素 (i, s) と、その前の部分の順序型 α](02-ordered-sum.svg)

主定理の 2 つの等式が示された。$`\Vert\mathrm{Dots}\Vert`$ の順序 $`(D, \lt_D)`$ 自体が提示になる（ZF がその最小元の原理を証明する）とは主張していない。

## 2.4 証明の地図

```mermaid
graph TD
  A[定理 A 水準の被覆] --> W[各水準の整列性]
  W --> R[順位 rho_n の定義]
  A --> LB[下界 rho ≤ ZF]
  B[定理 B 提示の上界] --> UB[上界 ZF ≤ rho]
  R --> B
  A --> C[補題 C]
  B --> C
  C --> D[rho = Dots]
```

各章の役割は次のとおりである。

| 章 | 内容 |
|---|---|
| 3. 下界 1 | 水準 $`n`$ の木を算術の論理式で書く。ZF のモデルの中で、木の根が「内部で整礎」なら KB 順序の最小元の原理が成り立つことを示す。完全性定理とコンパクト性定理で ZF の証明を得る。補題 C を示す。 |
| 4. 下界 2 | ZF のモデルの中で、ゲームの種が内部で整礎であることを示す。点に集合の値を割り当て、局面についての帰納法を行う。 |
| 5. 下界 3 | 第 4 章で使う手の性質を、数についての一階の主張（数の証明書）として書き、$`\mathbb N`$ からモデルの $`\omega`$ へ移す。 |
| 6. 上界 1 | 応答ゲームを定義し、「応答ゲームに勝てる」ことと「順序型が順位以下」であることの同値を示す。定理 B を、どの水準でも勝てないという仮定からの矛盾に帰着させる。 |
| 7. 上界 2 | どの水準でも勝てないと仮定し、負けの局面から「場」と場の間の移動を作る。黒い点、白い点、畳む手、降りる手が、集合の操作を表すことを示す。 |
| 8. 上界 3 | 場と項の値の組（標本）の上の超フィルターとして、場の極限を作る。強制関係と真理の補題、正則性、極限の算術を示す。 |
| 9. 上界 4 | 極限から ZF のモデルを作り、その $`\omega`$ を極限の算術と一致させる。そのモデルで、相手の応答が最小元を持たない集合になる。これは ZF が $`\mathrm{Min}_L`$ を証明することに矛盾する。 |

## このリポジトリでの使われ方

| 使う章 | 使う言葉 |
|---|---|
| [3. 下界 1](03-lower-presentation.md) | 定理 A、補題 C、$`\Vert\mathrm{ZF}\Vert`$ の下界 |
| [6. 上界 1](06-upper-reply.md) | 定理 B、$`\Vert\mathrm{ZF}\Vert`$ の上界 |
