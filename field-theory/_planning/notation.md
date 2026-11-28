# 数式と記号

本書の表記規約（2026-11-28 編集責任者承認）。各記号は初出時に名称と意味を説明し、物理量には単位、ベクトルには成分の順序も示す。

## 単位系

第1〜10章では光速 \(c\) と換算プランク定数 \(\hbar\) を明示する。第11章以降で自然単位系を用いる節は、冒頭で \(c=\hbar=1\) の意味を説明する。既習の式と初めて照合するときは定数を戻して次元を確認する。以下の相対論的な式は、定数を明示した行を除き自然単位系で記す。

## 力学と場の記号

| 対象 | 表記 | 意味・関係 |
|---|---|---|
| 正準変数 | \(q,\ p,\ \dot q\) | 一般化座標、共役な正準運動量、座標の時間微分。ばねの例では \(q\) は変位。 |
| ラグランジアンと作用 | \(L,\ \mathcal L,\ S\) | \(\mathcal L\) はラグランジアン密度。粒子の経路には \(S[q]=\int dt\,L\)、場には \(S=\int d^4x\,\mathcal L\) を使う。 |
| ハミルトニアン | \(H,\ \mathcal H\) | \(\mathcal H\) はハミルトニアン密度。\(H=\int d^3x\,\mathcal H\)。 |
| 場 | \(\phi,\ \psi,\ A_\mu\) | 順に実スカラー場、ディラック場、ゲージ場。 |

## 線形代数・状態・演算子

| 対象 | 表記と使い方 |
|---|---|
| ベクトルと随伴 | 列ベクトルは \(\mathbf x\)、転置は \(\mathbf x^{\mathsf T}\)、複素共役は \(\mathbf x^*\)、随伴は \(\mathbf x^\dagger\)。複素内積では左の引数を共役にする。 |
| ブラとケット | 状態は \(\lvert n\rangle\)、その随伴は \(\langle n\rvert\)。\(\lvert0\rangle\) は、二状態系の基底、振動子の基底状態、場の真空のどれを指すか、系を切り替える箇所で説明する。 |
| 古典量と演算子 | 古典量 \(q,p,H\) に対応する演算子は \(\hat q,\hat p,\hat H\)。場の量子化を導入する際も帽子を付ける。以後省略する節では、場が演算子を表すと明示する。 |
| 交換子と反交換子 | \([A,B]=AB-BA\)、\(\{A,B\}=AB+BA\)。 |
| 生成・消滅演算子 | \(a_i^\dagger\) はモード \(i\) の粒子を生成し、\(a_i\) は消滅させる。離散モードではボース粒子は \([a_i,a_j^\dagger]=\delta_{ij}\)、フェルミ粒子は \(\{a_i,a_j^\dagger\}=\delta_{ij}\)。生成同士・消滅同士の対応する括弧はゼロ。連続モードでは右辺を一粒子状態の規格化にそろえる。 |

### 状態の規格化

通常の状態ベクトルはノルムを1とする。連続基底はデルタ関数で規格化し、有限箱の離散和から移る際には対応する積分測度も示す。

| 基底 | 内積 | 完全性関係での和・積分 |
|---|---|---|
| 離散正規直交基底 | \(\langle m\vert n\rangle=\delta_{mn}\) | \(\sum_n\lvert n\rangle\langle n\rvert=1\) |
| 位置基底（第4章、一次元） | \(\langle x\vert y\rangle=\delta(x-y)\) | \(\int dx\,\lvert x\rangle\langle x\rvert=1\) |
| 相対論的一粒子運動量基底 | \(\langle\mathbf p'\vert\mathbf p\rangle=2E_{\mathbf p}(2\pi)^3\delta^{(3)}(\mathbf p'-\mathbf p)\) | 一粒子空間での測度は \(d^3p/[(2\pi)^3\,2E_{\mathbf p}]\)。スピンがあれば内積に \(\delta_{s's}\)、完全性関係にスピン和を加える。 |

## 時空と微分

| 対象 | 規約 |
|---|---|
| 四元ベクトル | 第6章では \(x^\mu=(ct,\mathbf x)\)、\(p^\mu=(E/c,\mathbf p)\)。時間成分を先頭に置く。 |
| 計量と添字 | \(\eta_{\mu\nu}=\mathrm{diag}(1,-1,-1,-1)\)。時空添字 \(\mu,\nu\) は0〜3、空間添字 \(i,j\) は1〜3。 |
| 上げ下げと縮約 | \(v_\mu=\eta_{\mu\nu}v^\nu\)、\(v^\mu=\eta^{\mu\nu}v_\nu\)。同じ添字が上と下に一度ずつ現れるとき、その範囲で和を取る。初出では和を明記してから略記する。三次元の太字ベクトルの内積はユークリッド内積とする。 |
| 微分演算子 | \(\partial_\mu=\partial/\partial x^\mu=(\partial_t,\nabla)\)、\(\partial^\mu=(\partial_t,-\nabla)\)。 |
| ダランベルシアン | \(\Box=\partial_\mu\partial^\mu=\partial_t^2-\nabla^2\)。 |

## フーリエ変換とデルタ関数

| 変換 | 順変換 | 逆変換 |
|---|---|---|
| 空間三次元 | \(\tilde f(\mathbf k)=\int d^3x\,e^{-i\mathbf k\cdot\mathbf x}f(\mathbf x)\) | \(f(\mathbf x)=\int \frac{d^3k}{(2\pi)^3}\,e^{i\mathbf k\cdot\mathbf x}\tilde f(\mathbf k)\) |
| 時空四次元 | \(\tilde f(p)=\int d^4x\,e^{ip\cdot x}f(x)\) | \(f(x)=\int \frac{d^4p}{(2\pi)^4}\,e^{-ip\cdot x}\tilde f(p)\) |

波数と運動量は \(\mathbf p=\hbar\mathbf k\) で結ぶ。\(p\cdot x=p^0x^0-\mathbf p\cdot\mathbf x\) なので、両方の逆変換で空間部分の指数は正符号になる。空間変換の対から \(\delta^{(3)}(\mathbf x)=\int \frac{d^3k}{(2\pi)^3}\,e^{i\mathbf k\cdot\mathbf x}\) を得る。

## 相対論的量子場

| 対象 | 規約 |
|---|---|
| ディラック場 | ガンマ行列は \(\{\gamma^\mu,\gamma^\nu\}=2\eta^{\mu\nu}\mathbf1\) を満たす。ディラック随伴は \(\bar\psi=\psi^\dagger\gamma^0\)。 |
| 共変微分とゲージ変換 | \(D_\mu=\partial_\mu+iqA_\mu\) に対して \(\psi'=e^{-iq\alpha}\psi\)、\(A'_\mu=A_\mu+\partial_\mu\alpha\)。この組で \(D'_\mu\psi'=e^{-iq\alpha}D_\mu\psi\) が成り立つ。電子の電荷は \(q=-e\)（\(e>0\)）。 |
| ファインマン伝播関数 | 自由実スカラー場では \(D_F(x-y)=\langle0\rvert T\phi(x)\phi(y)\lvert0\rangle\)。\(T\) は時間順序を表す。運動量表示は \(i/(p^2-m^2+i0)\) で、\((\Box_x+m^2)D_F(x-y)=-i\delta^{(4)}(x-y)\)。 |
| 質量次元 | 四次元時空では \([S]=0\)、\([x]=-1\)、\([\partial]=1\)、\([\mathcal L]=4\)。標準的な運動項から \([\phi]=[A_\mu]=1\)、\([\psi]=3/2\)。ここで角括弧は質量次元を表す。 |

伝播関数や振幅の初出では、計量、指数の符号、状態の規格化、全体に掛かる \(i\) を併記する。参照文献と規約が異なる場合は計算前に対応を示す。

## HTMLでの数式と相互参照

| 用途 | 書き方 |
|---|---|
| 行内式・独立式 | 行内は `\(...\)`、独立式は `<div class="equation">\[...\]</div>`。複数行の導出は等号をそろえ、変形の理由を隣の段落に置く。 |
| 式番号 | 参照する式に章内連番を付ける。第1章の最初の番号付きの式なら、独立式のLaTeX内に `\tag{1.1}` を置く。 |
| 相互参照 | 式を囲む要素に意味の分かる `id="eq-01-action"` などを付ける。同章からは `#eq-01-action`、他章からは公開済み章の相対URLに同じ参照先を付ける。番号が変わっても id は維持する。 |
