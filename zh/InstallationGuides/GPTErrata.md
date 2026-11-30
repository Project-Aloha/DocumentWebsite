# Windows 24H2 及更高版本的 GPT "修复"
自 24H2 以来，有一个奇怪的 bug，会在 OOBE 或更新后将您的设备变成砖头。
本指南提供一种需要在安装24H2之前、修改分区表执行的方法以帮助您防止这种情况发生。

:::danger
请在每次安装/重新安装 Windows之前，或者重新分区之后进行GPT修复。
:::

## 要求
- 一部运行 Android 的手机
- Termux、gdisk 和 Android 上的 root 访问权限。

## Android/Linux 中的步骤
- 安装 [Termux](https://github.com/termux/termux-app/releases)
- gptfdisk 的一般设置和安装
```bash
# 替换镜像
#  *使用空格选择并回车确认*
termux-change-repo 
# 更新
apt update
# 安装 root repo
apt install root-repo
# 安装 gptfdisk
apt install tsu gptfdisk
```
- 打开 gdisk 并运行
```bash
tsu # 当 termux 请求 root 权限时，请同意。
gdisk /dev/block/sda # sda 可以是 sda、sdb 或其他字母
# 在 gdisk CLI 中
x
j
# 直接回车，不输入任何内容
k
# 直接回车，不输入任何内容
w
y
```
- **对 sdb、sdc、sdd、sde、sdf... 重复** 最后一步，直到 gdisk 给出错误。

## 为什么 Windows 会损坏您的 GPT？
Windows 增加了除 lun0 之外所有 lun 的 `Starting LBA of entries`，但没有移动 LBA 条目并更新 CRC。
导致起始 LBA 不被识别和 GPT 损坏。然后您的设备无法再启动。

## 修复已被 Windows 损坏的 GPT

如果设备在 Windows 首次设置或更新后卡在高通 9008 模式，且主 GPT 表头指向了错误位置，但分区条目仍完好地保存在 LBA 2，可以使用此脚本修复。脚本会备份主、备 GPT，校验分区条目并生成修正后的表头。执行写入时，脚本只更新受影响的主 GPT 表头，并回读验证。<a href="/InstallationGuides/GPTErrata/repair_9008_gpt.py" download>下载 repair_9008_gpt.py</a>。

在 Windows 电脑上安装 Python 3.10 或更高版本和高通 9008 串口驱动，并运行 `python -m pip install pyserial` 安装 `pyserial`。连接一台处于 9008 模式的设备。脚本会自动识别 COM 端口，按 4096 字节扇区处理 UFS LUN 0–5。

```powershell
python .\repair_9008_gpt.py --firehose .\prog_ufs_firehose.elf
```

- `--firehose <路径>` 上传设备可接受的 Firehose 引导文件。
- `--no-firehose` 使用设备上已在运行的 Firehose。
- `--backup <路径>` 指定备份位置。默认在 `./backup/` 下为每次运行新建子目录，保存原始 GPT 和 `run.json`。
- `--not-writeback` 将修复后的 GPT 镜像保存到 `./fixed/`，跳过设备写入。

写入后，确认最新 `run.json` 中的状态为 `complete_readback_verified`，并保留备份。

## 参考
- [TG - 聊天消息](https://t.me/project_aloha_issues/1/93859)
- [知乎 · 手机刷WOA新版本系统黑砖9008问题分析及无损修复](https://zhuanlan.zhihu.com/p/1984041980913807755)
