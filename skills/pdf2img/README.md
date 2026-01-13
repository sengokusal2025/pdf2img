# PDF to Image Converter (PDF画像変換ツール)

このスキルは、PDFドキュメントを個別のPNG画像に変換します。各ページが別々の画像ファイルとして保存されます。

## 使用方法

PDFを画像に変換するには、pdf2img.pyスクリプトにPDFファイルパスを指定して実行します：

```bash
python scripts/pdf2img.py <PDFファイルのパス>
```

## 機能説明

1. PDFファイルを入力として受け取ります
2. `{PDFファイル名}_images`という名前の出力ディレクトリを作成します
3. 各ページをPNG画像に変換します（デフォルトは72 DPI）
4. 画像を`page_001.png`、`page_002.png`などとして保存します

## 必要要件

- PyMuPDF (fitz)ライブラリのインストールが必要です：`pip install PyMuPDF`

## 使用例

```bash
# document.pdfを画像に変換
python scripts/pdf2img.py document.pdf

# 出力結果:
# - ディレクトリ作成: document_images/
# - 画像保存: page_001.png, page_002.png, page_003.png, など
```

## 解像度オプション

スクリプトはデフォルトで72 DPIを使用します。解像度を上げるには、スクリプトを変更してスケーリングマトリックスを使用してください：

```python
# 144 DPI (2倍ズーム)の場合
matrix = fitz.Matrix(2, 2)
pix = page.get_pixmap(matrix=matrix)
```

## エラーハンドリング

スクリプトは以下のエラーを処理します：
- ファイルが見つからないエラー
- PDF開封エラー
- ディレクトリ作成エラー

すべてのエラーは説明メッセージ付きで報告されます。

## スキル情報

- **名前**: pdf2img
- **説明**: PDFドキュメントを画像ファイル（PNG形式）に変換します。ユーザーがPDFからページを画像として抽出したり、PDFをPNGに変換したり、PDFページの画像バージョンを作成する必要がある場合に使用します。各ページは個別のPNGファイルになります。
