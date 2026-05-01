# File Manipulator Program

Pythonで作成したCLIファイル操作ツールです。

コマンドライン引数を使って、ファイルの内容を反転、コピー、複製、文字列置換することができます。

## 概要

このプロジェクトでは、Pythonのファイル読み書きと、`sys.argv` を使ったコマンドライン引数の扱いを学習しました。

主に以下の操作を行えます。

- ファイル内容の反転
- ファイルのコピー
- ファイル内容の複製
- ファイル内の文字列置換

また、対応していないコマンドや引数の数が正しくない場合にエラーメッセージを表示するバリデーションも実装しています。

## 使用技術

- Python 3.12.3
- コマンドライン引数
- ファイル入出力

## 実行環境

- Ubuntu 24.04 LTS

## 実行方法

以下の形式で実行します。

```bash
python3 file_manipulator.py <command> <inputpath> [arguments...]
```

## コマンド一覧

### reverse

`inputpath` のファイル内容を逆順にして、`outputpath` に保存します。

```bash
python3 file_manipulator.py reverse input.txt output.txt
```

### copy

`inputpath` のファイル内容をコピーして、`outputpath` に保存します。

```bash
python3 file_manipulator.py copy input.txt output.txt
```

### duplicate-contents

`inputpath` のファイル内容を読み込み、その内容を `n` 回繰り返した内容で同じファイルを上書きします。

```bash
python3 file_manipulator.py duplicate-contents input.txt 3
```

### replace-string

`inputpath` のファイル内容から `needle` を探し、すべて `newstring` に置き換えて同じファイルを上書きします。

```bash
python3 file_manipulator.py replace-string input.txt needle newstring
```

## 学んだこと

- `sys.argv` を使ったCLI引数の扱い方
- `open()` 関数を使ったファイルの読み込み・書き込み
- コマンドごとに処理を分岐する方法
- 引数の数や入力値を確認するバリデーション
- ファイルパスが存在するかを確認する方法

## 工夫した点

- ファイルの読み込み・書き込み処理を関数化し、同じ処理を何度も書かないようにしました。
- コマンド名と必要な引数の数を辞書で管理し、バリデーションしやすくしました。
- 対応していないコマンドや、引数の数が正しくない場合にエラーメッセージを表示するようにしました。