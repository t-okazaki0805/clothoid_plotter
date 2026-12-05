# クロソイド曲線計算アプリケーション

このアプリケーションは、クロソイド曲線（Clothoid curve）を計算・可視化するためのPythonプログラムです。

## ファイル構成

- `main.py` - クロソイド曲線の計算・可視化および実行スクリプト
- `requirements.txt` - 必要なPythonパッケージリスト

## 実行方法

### 1. 必要条件のインストール
必要なライブラリ（`numpy`, `scipy`, `matplotlib`）をインストールします。

```bash
pip install -r requirements.txt
```

### 2. スクリプトの実行
メインスクリプトを実行すると、複数のパラメータセットに基づいたクロソイド曲線が計算され、プロット画像が生成されます。

```bash
python main.py
```

### 出力

- 生成された画像（PNG形式）は `output` ディレクトリに保存されます。

## パラメータのカスタマイズ

`main.py` ファイル内の `create_sample_curves()` 関数が返すリストを編集することで、異なるパラメータや計算モードでクロソイド曲線を生成できます。

```python
def create_sample_curves():
    return [
        # 1. 半径 (R) と 角度 (deg) を指定して計算
        ClothoidCurve.from_radius_and_angle(radius=5, angle_deg=90),
        
        # 2. 曲線長 (L) と 半径 (R) を指定して計算 (角度が自動計算される)
        ClothoidCurve.from_length_and_radius(curve_length=15, radius=5),
        
        # 3. 曲線長 (L) と 角度 (deg) を指定して計算 (半径が自動計算される)
        ClothoidCurve.from_length_and_angle(curve_length=15, angle_deg=45)
    ]
```
