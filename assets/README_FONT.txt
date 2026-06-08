Open Sans 字体说明

本项目使用 Google Fonts 的 Open Sans（OpenSans-Regular.ttf）作为示例字体，用于在没有可靠系统字体时保证界面一致性。

为了避免在仓库中直接提交大型二进制字体文件（并考虑带宽与仓库体积），仓库提供了一个下载脚本：

  scripts\download_open_sans.ps1

使用方法（PowerShell，项目根目录下）：

  # 激活虚拟环境（如有）
  cd 'C:\Users\ASUS\PycharmProjects\PythonProject'
  . .\.venv\Scripts\Activate.ps1

  # 运行下载脚本（需要联网）
  .\scripts\download_open_sans.ps1

脚本会把字体下载到：

  assets\OpenSans-Regular.ttf

字体来源与许可：详见 assets\OPEN_SANS_LICENSE.txt

如果你确实希望我把字体文件直接添加到仓库，请回复“直接添加字体”，我会把字体二进制加入仓库并在 README 中注明来源与许可（注意：这将显著增加仓库体积）。

已加入仓库说明：
-----------------
已将示例字体文件添加到本仓库（你刚才已在本地复制）：

- 仓库路径： `assets\OpenSans-Regular.ttf`
- 许可证说明文件： `assets\OPEN_SANS_LICENSE.txt`（包含 OFL-1.1 许可证链接）

如果你不希望把字体二进制保存在仓库中，可以将该文件移除并改用 `scripts\download_open_sans.ps1` 在本地下载。

