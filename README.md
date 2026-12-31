<p align="center"><img src="assets/screenshots/icon.png" alt="Guijing" width="86"></p>
<h1 align="center">归径 · Guijing</h1>
<p align="center"><strong>回到正在做的一件事。</strong></p>
<p align="center">
  <a href="https://github.com/pyinx/zhuanzhuli/releases"><img alt="Preview" src="https://img.shields.io/github/v/release/pyinx/zhuanzhuli?include_prereleases&label=preview&color=426958"></a>
  <img alt="macOS 15+" src="https://img.shields.io/badge/macOS-15%2B-455964">
  <a href="https://github.com/pyinx/zhuanzhuli/actions/workflows/macos.yml"><img alt="macOS CI" src="https://github.com/pyinx/zhuanzhuli/actions/workflows/macos.yml/badge.svg?branch=main"></a>
  <a href="LICENSE"><img alt="MIT (code)" src="https://img.shields.io/badge/code-MIT-597365"></a>
</p>

**简体中文** · [English](README.en.md)　·　[下载试用版](https://github.com/pyinx/zhuanzhuli/releases)　·　[77 秒演示](https://github.com/user-attachments/assets/a105fe41-9d72-4c4c-9e96-8f7fa7e3142f)　·　[Issues](https://github.com/pyinx/zhuanzhuli/issues)

写下「写完方案第一版」，留出 30 分钟，只选编辑器和资料库。归径会尝试收起其他应用，把计时放在屏幕角落。你可以听一阵雨，也可以安静地工作。

![设定目标、时长和专注应用](assets/screenshots/overview.jpg)

| 六种自然场景 | 暂停与继续 | 投入统计 |
| --- | --- | --- |
| [![六种自然场景](assets/screenshots/scenes.jpg)](assets/screenshots/scenes.jpg) | [![暂停与继续](assets/screenshots/timer.jpg)](assets/screenshots/timer.jpg) | [![投入统计](assets/screenshots/stats.jpg)](assets/screenshots/stats.jpg) |

## 下载试用版

需要 **macOS 15 或更高版本**。打开 [Releases](https://github.com/pyinx/zhuanzhuli/releases)，选择提供双架构的最新 **Pre-release**。在 Assets 中下载对应的 DMG 和同名 `.dmg.sha256` 文件。安装后无需 Go 或 Python。

| 苹果菜单 → 关于本机 | 文件名结尾 |
| --- | --- |
| Apple M 系列芯片 | `-arm64.dmg` |
| Intel 处理器 | `-x86_64.dmg` |

把这两个文件放到同一个空文件夹，在该文件夹打开终端执行以下命令。

```sh
shasum -a 256 -c Guijing-*.dmg.sha256
hdiutil verify Guijing-*.dmg
```

确认第一条显示 `OK`，第二条校验成功。退出旧版，打开 DMG，将「归径」拖到「应用程序」。试用版采用 ad hoc 临时签名，未经 Apple Developer ID 签名或公证。更新后可能需要重新授予辅助功能权限。

## 首次打开遇到安全提示

**“归径已损坏，无法打开”**　先停止打开并核对下载来源。若上述校验失败，丢弃本次下载，从本仓库重新获取同版本的两个文件。用校验通过的镜像重新安装，再检查应用签名。

```sh
codesign --verify --deep --strict --verbose=2 /Applications/归径.app
```

签名校验失败或仍提示损坏时，请停止使用这份应用。可以[反馈问题](https://github.com/pyinx/zhuanzhuli/issues)，附上系统版本、芯片型号和校验结果，隐藏私人路径和目标。

**“无法验证开发者”**　仅在确认来源可信、校验通过且了解风险后，尝试打开一次，再到「系统设置 → 隐私与安全性」选择「仍要打开」。若系统明确提示恶意软件或“将损坏你的电脑”，请勿继续。详见 [Apple 官方说明](https://support.apple.com/zh-cn/102445)。

## 产品介绍视频

77 秒了解归径的基本功能，观看从设定目标、选择应用与场景，到开始、暂停、继续和结束专注的实际演示。

https://github.com/user-attachments/assets/a105fe41-9d72-4c4c-9e96-8f7fa7e3142f

[中文字幕](videos/product-intro/guijing-intro.srt) · [素材署名](videos/product-intro/CREDITS.md)

## 核心功能

### 围绕一个目标开始

每次专注从一个具体目标出发，例如「写完方案第一版」。支持 **1–180 分钟**的自定义时长，可拖动滑块、直接输入，或选择 5、15、30、60 分钟的常用刻度。

### 减少应用切换带来的分心

选择本次需要使用的应用，支持搜索已安装应用，也可从其他位置添加。专注时，归径会尝试收起范围外的普通应用，让它们保留在后台运行；Finder 和必要的系统交互不拦截。

临时需要其他应用时，可在范围外应用提示中选择「加入本次」。放行会保留到本次专注结束，不改动已保存的模版。

### 按需开启沉浸模式

在「设置 → 专注设置」开启沉浸模式后，归径会在具有辅助功能权限时，尽力将所选工作窗口切入 macOS 原生全屏。

缺少权限、窗口不支持全屏或切换失败时，仍可正常开始和继续计时。暂停或结束时，仅尝试还原能确认由本轮专注造成的全屏和收起效果；原本已全屏的窗口保持原状。

### 选择自然场景与声音

内置 **高山、雪山、草原、森林、池塘、花园**六种自然场景，可预览入场短片，并选择是否显示自然背景。

- **背景音乐**：随场景搭配，可独立开关和调节音量。
- **自然声音**：提供下雨、鸟叫、海浪、流水，可自动随场景搭配或手动选择，音量与音乐分开调整。
- **入场与提醒**：入场短片、人声引导和到点提示音分别设置；支持预听和声音组合试听。

场景媒体随应用保存在本机，离线也可使用。关闭自然背景时会跳过入场短片；偏好安静工作时，也可以关闭各项声音。

### 随时掌握进度

工作时，屏幕右上角显示透明计时，不阻挡鼠标操作。到点后给出短暂提示，并继续记录超出计划的时间。

通过菜单栏或 Dock 返回控制界面，可暂停、继续或结束专注。关闭窗口后会话仍在继续；暂停后恢复不重播入场短片。

### 用模版复用工作习惯

将常用的时长、应用范围、场景和声音配置保存为模版。下次可载入后调整，也可直接开始已保存的模版；直接开始时使用模版名称作为目标。

常用模版可固定到菜单栏，空闲时单击即可开始。本次配置的临时调整不会自动覆盖模版，需要明确保存才会更新。

### 查看投入统计与历史

在「统计」中查看今天、近 7 天、近 30 天或自定义日期范围的专注投入。历史记录支持按目标名称搜索、按日期筛选、查看详情，以及复用过去的目标。

需要整理记录时，可删除历史，并在本次打开应用期间撤销删除。

## 开始一次专注

1. 在「专注」页写下目标，设置时长。
2. 添加本次需要使用的应用，选择自然场景。
3. 按需在「设置 → 专注设置」调整声音、入场和沉浸模式，查看当前保护范围后开始。
4. 工作中通过菜单栏或 Dock 暂停、继续或结束；结束后到「统计」查看投入和记录。

常用配置可另存为模版，方便下一次开始。

## 本地数据与个人偏好

专注记录、模版和偏好保存在本机，默认数据目录为 `~/Library/Application Support/Zhuanzhuli`。归径不读取工作文档内容。

应用提供浅色与深色外观。遇到问题时，可自行开启调试日志，按级别查看并导出当前筛选的记录；日志仅保存在本机，可能包含所选应用的标识。

**通知边界**　系统专注模式联动仍在试验中。系统通知、来电、关键警报和应用自绘提醒仍可能出现。

## 从源码构建

在全新检出的项目目录中使用 Xcode Command Line Tools、[go.mod](go.mod) 指定的 Go 和 Python 3.13。试用版直接使用仓库已有的本地媒体，建议预留数 GB 磁盘空间。

```sh
python3 -m venv .cache/venv
source .cache/venv/bin/activate
python -m pip install Pillow==12.2.0
go mod download && go mod verify
go vet ./...
go test -race -count=1 ./...
FOCUS_ALLOW_ADHOC_DMG=1 python scripts/preview.py
```

通用应用位于 `.build/归径.app`，双架构镜像和校验文件位于 `.build/preview/`。[自动构建](.github/workflows/macos.yml) 在宿主架构运行测试，按清单核对包内资源，并挂载两份镜像检查架构和签名。维护者推送与 `scripts/build.py` 中 `VERSION` 一致的 `vX.Y.Z` 标签后，会自动发布 **Pre-release**。试用包验证不涵盖实际通知拦截效果，正式验收流程仍独立保留。

## 许可与署名

[MIT 许可](LICENSE) 仅适用于本项目自有源代码。品牌、图像、截图、录音、音乐、视频和第三方资源保留各自权利。截图取自项目的产品演示录屏。

[代码依赖许可](assets/CODE-LICENSES.txt) · [自然录音](assets/media/v5/AUDIO-NOTICES.txt) · [音乐](assets/media/v5/THIRD-PARTY-NOTICES.txt) · [场景影像](assets/media/v5/VIDEO-NOTICES.txt) · [演示视频署名](videos/product-intro/CREDITS.md)
