import os
import sys

# コマンドとsys.argvの要素数をkeyと値のペアにした連想配列。バリデーションで使用。
command = {
    "reverse" : 4,
    "copy" : 4,
    "duplicate-contents" : 4,
    "replace-string" : 5
}

# コマンドが入力されていない場合に終了させる処理
if len(sys.argv) < 2:
    print("Enter a command.")
    sys.exit(1)

# 対応していないコマンドが入力された場合に終了させる処理
if command.get(sys.argv[1]) is None:
    print("Command not found.")
    sys.exit(1)

# CLI引数の数が合わない場合に終了させる処理
if len(sys.argv) != command[sys.argv[1]]:
    print("Invalid number of arguments.")
    sys.exit(1)

# inputpathが存在しない場合に終了させる処理
if not os.path.isfile(sys.argv[2]):
    print("Input path not found.")
    sys.exit(1)

# 文字列を逆にする関数
def reverse_string(string):
    length = len(string)

    result = ["" for _ in range(length)]

    string_index = length - 1 
    result_index = 0

    while result_index < length:
        result[result_index] = string[string_index]

        string_index -= 1
        result_index += 1

    return "".join(result)

# 受け取ったファイルパスの内容を読み取り返す関数
def read_file(filepath):
    with open(filepath, 'r') as f:
        contents = f.read()

    return contents

# 受け取ったコンテンツをファイルに書き込む関数
def write_file(contents, filepath):
    with open(filepath, 'w') as f:
        f.write(contents)

# コマンドに応じて処理
# inputpathの内容を逆表示にしてoutputpathに書き込む処理
if sys.argv[1] == "reverse":
    contents = read_file(sys.argv[2])
    reversed_contents = reverse_string(contents)

    # 反転後に改行が先頭に来る場合があるので削除する処理
    if len(reversed_contents) != 0 and reversed_contents[0] == "\n":
        reversed_contents = reversed_contents[1:]

    write_file(reversed_contents, sys.argv[3])

# inputpathの内容をoutputpathに複製する処理
elif sys.argv[1] == "copy":
    contents = read_file(sys.argv[2])
    write_file(contents, sys.argv[3])

# inputpathの内容をn回複製する処理
elif sys.argv[1] == "duplicate-contents":
    # 第３引数が整数でない場合終了
    try:
        n = int(sys.argv[3])
    except ValueError:
        print("The third argument must be an integer.")
        sys.exit(1)

    if n <= 0:
        print("The third argument must be a positive integer.")
        sys.exit(1)

    contents = read_file(sys.argv[2]) 
    duplicated_contents = contents * n
    write_file(duplicated_contents, sys.argv[2])

# 第３引数の文字列を第４引数の文字列に置換する処理
elif sys.argv[1] == "replace-string":
    contents = read_file(sys.argv[2])
    new_contents = contents.replace(sys.argv[3], sys.argv[4])
    write_file(new_contents, sys.argv[2])
        

