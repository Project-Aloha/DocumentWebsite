# GPT "Fix" for Windows 24H2 and later
Since 24H2, there is a weird bug which will turn your device into a brick after OOBE or updates.
This guide provides a method that must be performed before installing 24H2 by modifying the partition table, helping you prevent this issue from occurring.

:::danger
Please always do GPT fix before installing/reinstalling Windows.
:::

## Requirements
- A phone running Android
- Termux, gdisk, and root access on Android.

## Steps in Android/Linux
- Install [Termux](https://github.com/termux/termux-app/releases)
- General setup and installation of gptfdisk
```bash
# Replace mirror
#  *Use space to select and enter to confirm*
termux-change-repo 
# Update
apt update
# Install root repo
apt install root-repo
# Install gptfdisk
apt install tsu gptfdisk
```
- Open gdisk and run
```bash
tsu # when termux requests root permission, please agree.
gdisk /dev/block/sda # sda can be sda, sdb, or other letters
# In gdisk CLI
x
j
# Enter without typing anything
k
# Enter without typing anything
w
y
```
- **Redo** the last step for sdb, sdc, sdd, sde, sdf... until gdisk gives an error.

## Why Windows corrupts your GPT?
Windows increases `Starting LBA of entries` of all luns except lun0 but did not move LBA entries and update CRC.
Causes the beginning LBA to not be recognized and GPT corruption. Then your device cannot boot anymore.

## Repair a GPT already corrupted by Windows

If the device is stuck in Qualcomm 9008 mode after Windows setup or an update, use this repair when the primary GPT header points to the wrong location and the partition entries are still intact at LBA 2. The script backs up both GPT copies, verifies the entries, and prepares a corrected header. It writes only affected primary headers and verifies them by readback. <a href="/InstallationGuides/GPTErrata/repair_9008_gpt.py" download>Download repair_9008_gpt.py</a>.

On a Windows PC with Python 3.10 or later and the Qualcomm 9008 serial driver, install `pyserial` with `python -m pip install pyserial`. Connect one device in 9008 mode. The script detects its COM port and uses UFS LUNs 0–5 with 4096-byte sectors.

```powershell
python .\repair_9008_gpt.py --firehose .\prog_ufs_firehose.elf
```

- `--firehose <path>` uploads a Firehose programmer accepted by your device.
- `--no-firehose` reuses a Firehose programmer already running on the device.
- `--backup <path>` sets the backup location. Each run saves the original GPTs and `run.json` in a new subfolder under `./backup/` by default.
- `--not-writeback` saves the repaired GPT images under `./fixed/` and skips writing them to the device.

After writeback, check the latest `run.json` for `complete_readback_verified` and keep the backups.

## Reference
- [TG - Chat message](https://t.me/project_aloha_issues/1/93859)
- [Zhihu – Analysis and recovery without data loss after a Windows on Arm upgrade leaves a phone in 9008 mode](https://zhuanlan.zhihu.com/p/1984041980913807755)
