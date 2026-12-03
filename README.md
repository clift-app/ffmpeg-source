# Clift に同梱している FFmpeg のソースコード

Clift(Windows 版 0.1.2 以降。このビルドを使う版)は、FFmpeg を LGPL 構成でビルドした `ffmpeg.exe` を、改変せずに同梱しています。このリポジトリは、そのソースコードを配るためのものです。Clift 本体のコードは含みません。

- 同梱しているビルド: `ffmpeg-n9.0.2-39-g7adfbe40dc-win64-lgpl-9.0.zip`([BtbN/FFmpeg-Builds `autobuild-2026-10-31-12-59`](https://github.com/BtbN/FFmpeg-Builds/releases/tag/autobuild-2026-10-31-12-59))
- ソース一式: [Releases](../../releases) の添付ファイル

添付ファイルの中身:

- `ffmpeg-7adfbe40.tar.xz`: FFmpeg(コミット `7adfbe40dcde598f93a6963d2f7b22cd75202ccc`)
- `ffmpeg-builds-5031c6f1.tar.xz`: ビルド手順(コミット `5031c6f1082414e53688d39e521849905071070d`。`./build.sh win64 lgpl 9.0`)
- `libraries.tar`: ビルド手順が指定する版の、組み込まれたライブラリなどのソース
- `configuration.txt`: 同梱している `ffmpeg.exe` の構成(configure の指定)
- `SHA256SUMS`: 上のファイルの sha256

ソースは、ビルド手順が指定する配布元から取得しました。rav1e(BSD ライセンス)が使う Rust の部品は、ビルド時に取得されるため含まれていません。各ソフトウェアのライセンスは、それぞれのアーカイブの中にあります。

連絡先: clift.support@gmail.com

## English

Corresponding source for the unmodified LGPL build of `ffmpeg.exe` shipped with Clift for Windows (0.1.2 and later versions using this build). See the release assets. Build with the included FFmpeg-Builds scripts: `./build.sh win64 lgpl 9.0`.
