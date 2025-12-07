# PackingSolver - 日本語ガイド

最先端の充填問題（パッキング問題）ソルバー

## 概要

PackingSolverは、様々な幾何学的充填問題を解くための高性能ソルバーです。以下の問題タイプに対応しています：

| 問題タイプ | 説明 | 例 |
|:---------|:----|:---|
| **rectangleguillotine**<br>（矩形ギロチンカット） | 2次元矩形アイテム<br>端から端へのカットのみ許可 | <img src="https://github.com/fontanf/packingsolver/blob/master/img/rectangleguillotine.png" width="400"> |
| **rectangle**<br>（矩形） | 2次元矩形アイテム<br>カット制約なし | <img src="https://github.com/fontanf/packingsolver/blob/master/img/rectangle.png" width="400"> |
| **box**<br>（直方体） | 3次元直方体アイテム | <img src="https://github.com/fontanf/packingsolver/blob/master/img/box.png" width="400"> |
| **boxstacks**<br>（箱積み） | 3次元直方体アイテム<br>同じ底面を持つアイテムをスタック可能 | <img src="https://github.com/fontanf/packingsolver/blob/master/img/boxstacks.png" width="400"> |
| **onedimensional**<br>（1次元） | 1次元アイテム（棒切り問題など） | <img src="https://github.com/fontanf/packingsolver/blob/master/img/onedimensional.png" width="400"> |
| **irregular**<br>（不規則形状） | 2次元多角形アイテム | <img src="https://github.com/fontanf/packingsolver/blob/master/img/irregular.png" width="400"> |

## セットアップ手順

### 1. 必要な環境

- **Python**: 3.12以上
- **CMake**: 3.15以上
- **C++コンパイラ**: 
  - Windows: Visual Studio 2019以上（MSVC）
  - Linux/Mac: GCC 9以上 または Clang 10以上

### 2. Pythonパッケージのインストール

```powershell
# 仮想環境の作成
python -m venv .venv

# 仮想環境の有効化（Windows PowerShell）
.\.venv\Scripts\Activate.ps1

# 必要なパッケージのインストール
pip install cmake plotly pandas streamlit gdown ninja
```

### 3. データの生成

```powershell
# ベンチマークデータの変換（必須）
python scripts/convert_box.py
python scripts/convert_onedimensional.py
python scripts/convert_rectangle.py
python scripts/convert_irregular.py
```

### 4. C++ソルバーのビルド

#### Windows（PowerShell）の場合

```powershell
# CMake設定
cmake -S . -B build -G "Visual Studio 17 2022" -A x64 -DCMAKE_BUILD_TYPE=Release

# ビルド
cmake --build build --config Release --parallel

# インストール
cmake --install build --config Release --prefix install
```

#### Linux/Macの場合

```bash
# CMake設定とビルド
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build --config Release --parallel
cmake --install build --config Release --prefix install
```

ビルドが成功すると、`install/bin/` ディレクトリに以下の実行ファイルが生成されます：
- `packingsolver_rectangleguillotine.exe`
- `packingsolver_rectangle.exe`
- `packingsolver_box.exe`
- `packingsolver_boxstacks.exe`
- `packingsolver_onedimensional.exe`
- `packingsolver_irregular.exe`

## 使い方

### 基本的な実行例

#### 矩形ギロチンカット問題

```powershell
.\install\bin\packingsolver_rectangleguillotine.exe `
    --verbosity-level 1 `
    --items data/rectangle/alvarez2002/ATP35_items.csv `
    --bins data/rectangle/alvarez2002/ATP35_bins.csv `
    --objective knapsack `
    --number-of-stages 3 `
    --cut-type non-exact `
    --first-stage-orientation horizontal `
    --no-item-rotation `
    --certificate solution.csv `
    --time-limit 60
```

### テストの実行

```powershell
# スモークテスト（動作確認）
python scripts/run_tests.py benchmark_results/smoke -t rectangleguillotine-single-knapsack-tree-search
```

### ベンチマークの実行

```powershell
# 特定のベンチマークセットを実行
python scripts/run_benchmarks.py rectangleguillotine_bin_packing_3nho
```

## 結果の可視化

### Streamlit UI（推奨）

ベンチマーク結果を対話的に分析できるWebベースのUIです。

```powershell
# 仮想環境を有効化
.\.venv\Scripts\Activate.ps1

# Streamlit UIの起動
streamlit run scripts/process_benchmarks.py
```

ブラウザで http://localhost:8501 が開き、以下の機能が利用できます：

- **ベンチマーク選択**: ドロップダウンメニューから表示するデータセットを選択
- **結果の比較**: 複数の実行結果を並べて表示
- **色分け表示**: 
  - 🟢 **緑色**: 最適解と一致
  - 🟡 **黄色**: 最適解より悪い（改善の余地あり）
  - 🔵 **青色**: 既知の最適解より良い（新記録！）
- **ソート・フィルタリング**: 列のヘッダーをクリックして並び替え

### 個別解の可視化

特定のインスタンスの詰め方（配置）を図として表示できます。

```powershell
# 例: Class_01.2bp_20_10 の解を可視化
python scripts/visualize_rectangleguillotine.py `
    benchmark_results/rectangleguillotine_bin_packing_3nho/2025-12-07_03-33-29/berkey1987/Class_01.2bp_20_10_solution.csv
```

ブラウザにインタラクティブな図が表示されます：
- **ズーム**: マウスホイールで拡大/縮小
- **パン**: ドラッグで移動
- **詳細表示**: 各アイテムにカーソルを合わせると情報が表示

他の問題タイプの可視化スクリプト：
- `visualize_rectangle.py` - 矩形問題
- `visualize_box.py` - 3次元箱詰め問題
- `visualize_irregular.py` - 不規則形状問題
- `visualize_onedimensional.py` - 1次元切断問題

## 主な機能

### rectangleguillotine（矩形ギロチンカット）ソルバー

**対応する目的関数:**
- **Knapsack（ナップサック）**: 利益を最大化
- **Open dimension X/Y**: 片方の寸法を最小化
- **Bin packing（ビンパッキング）**: 使用するビン数を最小化
- **Variable-sized bin packing**: 異なるサイズのビンを使用

**制約条件:**
- アイテムの回転（許可/不許可）
- スタック制約（取り出し順序の制約）
- ビン内の欠陥領域
- 2段階/3段階カットパターン
- カット方向（縦優先/横優先/自由）
- トリム（余白）の設定
- カット厚さの考慮
- カット間の最小/最大距離

### rectangle（矩形）ソルバー

ギロチンカット制約のない自由配置問題に対応。

### box（3次元箱詰め）ソルバー

3次元空間での直方体アイテムの配置を最適化。

### irregular（不規則形状）ソルバー

任意の多角形形状のアイテムに対応。CG SHOP 2024など最新のベンチマークに対応。

## ベンチマークデータセット

プロジェクトには以下の著名なベンチマークデータが含まれています：

### 矩形問題
- Berkey & Wang (1987)
- Martello & Vigo (1998)
- Hopper & Turton (2001)
- Burke et al. (2004)
- 他多数

### 不規則形状問題
- Albano & Sapuppo (1980)
- Jakobs (1996)
- Blazewicz et al. (1993)
- CG SHOP 2024コンテスト問題
- OpenCutList実データ

### 3次元問題
- Bischoff & Ratcliff (1995)
- Davies & Bischoff (1999)
- ROADEF 2022コンテスト問題

## トラブルシューティング

### Windows環境でのBoost抽出エラー

CMake実行時に `Problem with archive_write_header()` エラーが出る場合：

```powershell
# 手動でBoostを抽出
python scripts/extract_boost.py

# Boostのソースディレクトリを指定してCMakeを再実行
cmake -S . -B build -G "Visual Studio 17 2022" -A x64 `
    -DCMAKE_BUILD_TYPE=Release `
    -DFETCHCONTENT_SOURCE_DIR_BOOST="$PWD/build/_deps/boost-src/boost-1.84.0"
```

### PowerShellスクリプト実行エラー

`Activate.ps1` が実行できない場合：

```powershell
# 実行ポリシーを一時的に変更（現在のセッションのみ）
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process

# その後、仮想環境を有効化
.\.venv\Scripts\Activate.ps1
```

### Streamlitのメールプロンプト

初回起動時にメールアドレスを求められる場合は、`.streamlit/config.toml` を作成：

```toml
[browser]
gatherUsageStats = false

[client]
showErrorDetails = false
```

## パフォーマンスのヒント

### 長時間実行する場合

```powershell
# バックグラウンドで実行
Start-Process powershell -ArgumentList `
    "-NoProfile", "-Command", `
    "Set-Location '$PWD'; .\.venv\Scripts\python.exe scripts\run_benchmarks.py rectangleguillotine_bin_packing_3nho 2>&1 | Tee-Object benchmark.log" `
    -WindowStyle Minimized
```

### 進捗の確認

```powershell
# 完了したインスタンス数をカウント
$completed = @(Get-ChildItem benchmark_results\rectangleguillotine_bin_packing_3nho -Recurse -Filter *.json).Count
Write-Host "完了: $completed インスタンス"

# ログファイルの末尾を監視
Get-Content benchmark.log -Wait -Tail 20
```

## コマンドラインオプション

### 共通オプション

- `--verbosity-level <0-3>`: 出力の詳細度（0=最小、3=最大）
- `--time-limit <秒>`: 実行時間制限
- `--certificate <ファイル名>`: 解をCSVファイルに出力
- `--output <ファイル名>`: 結果をJSONファイルに出力

### rectangleguillotine固有オプション

- `--objective <knapsack|bin-packing|...>`: 目的関数
- `--number-of-stages <2|3>`: カット段階数
- `--cut-type <exact|non-exact>`: 厳密/非厳密カット
- `--first-stage-orientation <horizontal|vertical|any>`: 第1段階のカット方向
- `--no-item-rotation`: アイテムの回転を禁止
- `--use-tree-search <0|1>`: ツリー探索アルゴリズムを使用

詳細なオプションは各ソルバーの `--help` で確認できます：

```powershell
.\install\bin\packingsolver_rectangleguillotine.exe --help
```

## ライセンス

このプロジェクトはMITライセンスの下で公開されています。詳細は [LICENSE](LICENSE) ファイルを参照してください。

## 参考文献

オリジナル版（英語）: [GitHub - fontanf/packingsolver](https://github.com/fontanf/packingsolver)

## サポート

問題が発生した場合やご質問がある場合は、GitHubのIssuesセクションでお知らせください。

---

**最終更新**: 2025年12月7日
