<p align="center"><img src="assets/screenshots/icon.png" alt="Guijing" width="86"></p>
<h1 align="center">Guijing · 归径</h1>
<p align="center"><strong>Come back to one task.</strong></p>
<p align="center">
  <a href="https://github.com/pyinx/zhuanzhuli/releases"><img alt="Preview" src="https://img.shields.io/github/v/release/pyinx/zhuanzhuli?include_prereleases&label=preview&color=426958"></a>
  <img alt="macOS 15+" src="https://img.shields.io/badge/macOS-15%2B-455964">
  <a href="https://github.com/pyinx/zhuanzhuli/actions/workflows/macos.yml"><img alt="macOS CI" src="https://github.com/pyinx/zhuanzhuli/actions/workflows/macos.yml/badge.svg?branch=main"></a>
  <a href="LICENSE"><img alt="MIT (code)" src="https://img.shields.io/badge/code-MIT-597365"></a>
</p>

[简体中文](README.md) · **English**　·　[Download preview](https://github.com/pyinx/zhuanzhuli/releases)　·　[77-second demo](https://github.com/user-attachments/assets/a105fe41-9d72-4c4c-9e96-8f7fa7e3142f)　·　[Issues](https://github.com/pyinx/zhuanzhuli/issues)

Set a goal, choose the apps you need and start a timer. Guijing can hide other windows while you work, with optional nature sounds and a timer that stays out of the way. The macOS interface is in Simplified Chinese.

![Choose a goal, duration and work apps](assets/screenshots/overview.jpg)

| Nature scenes | Pause and resume | Focus history |
| --- | --- | --- |
| [![Nature scenes](assets/screenshots/scenes.jpg)](assets/screenshots/scenes.jpg) | [![Pause and resume](assets/screenshots/timer.jpg)](assets/screenshots/timer.jpg) | [![Focus history](assets/screenshots/stats.jpg)](assets/screenshots/stats.jpg) |

## Download the preview

Requires macOS 15 or later. Open [Releases](https://github.com/pyinx/zhuanzhuli/releases) and choose the newest **Pre-release** with both architectures. Under Assets, download the DMG and its matching `.dmg.sha256` file. No Go or Python installation is needed.

| About This Mac | File suffix |
| --- | --- |
| Apple M series | `-arm64.dmg` |
| Intel | `-x86_64.dmg` |

Place the pair in an empty folder and run these commands there.

```sh
shasum -a 256 -c Guijing-*.dmg.sha256
hdiutil verify Guijing-*.dmg
```

After both checks pass, quit the previous version, open the DMG and drag **归径** into Applications. The preview is ad hoc signed and has no Apple Developer ID or notarization. Updates may require granting Accessibility access again.

## If macOS blocks the app

**“归径 is damaged”** — Stop and verify the download. If either check fails, discard it and download both files again from this repository. Reinstall from the verified DMG and check the installed signature.

```sh
codesign --verify --deep --strict --verbose=2 /Applications/归径.app
```

If verification fails or the warning persists, do not run that copy. [Report the issue](https://github.com/pyinx/zhuanzhuli/issues) with your macOS version, chip and verification results. Remove private paths and goals.

**Unidentified developer** — Only if you trust the source and verification passed, try opening the app once, then go to System Settings → Privacy & Security → Open Anyway if offered. If macOS detects malware or warns that the app will damage your Mac, stop. See [Apple’s guidance](https://support.apple.com/en-us/102445).

## Watch a session

The 77-second demo shows the native app, from choosing a task through pausing and reviewing a session. It has embedded Chinese subtitles.

https://github.com/user-attachments/assets/a105fe41-9d72-4c4c-9e96-8f7fa7e3142f

[Subtitles](videos/product-intro/guijing-intro.srt) · [Video credits](videos/product-intro/CREDITS.md)

## Getting started

1. Open 专注 (Focus). Write one concrete goal, such as “Finish the first draft.” Choose 1–180 minutes or use a 5, 15, 30 or 60 minute preset.
2. Pick the apps you need. Guijing tries to hide ordinary apps outside your selection while leaving them running. Finder and essential system interactions remain available. Choose 加入本次 to allow another app for this session only.
3. Choose a mountain, snowy peak, meadow, forest, pond or garden. Preview the opening clip, turn off the background or mix music with rain, birds, waves or flowing water. All scenes and sounds work offline. Voice guidance and the end chime are optional.
4. Start the session. The timer in the upper-right corner lets clicks pass through. Closing the window leaves the timer running. Use the menu bar or Dock to pause, resume or end the session. After the scheduled time, Guijing gives a short reminder and keeps tracking overtime.

**Immersive mode.** In 设置 → 专注设置, you can ask Guijing to move supported work windows into native full screen. This requires Accessibility permission. Timing works without it. When pausing or ending, Guijing attempts to reverse only changes it can attribute to this session. Windows already in full screen stay there.

**Templates.** Save a duration, apps, scene and audio mix as a template. Pin a frequently used template to the menu bar to start it when idle. Starting directly uses the template name as your goal. Temporary changes do not overwrite a template unless you save them.

**Statistics and history.** Open 统计 to review today, the last 7 or 30 days, or a custom range. Search goals, filter by date or reuse a previous goal. A deleted record can be restored before quitting the app.

## Privacy and limitations

Preferences, templates and history are stored locally in `~/Library/Application Support/Zhuanzhuli`. Guijing does not read the contents of your work documents. Optional local debug logs may contain app identifiers. Review exported logs before sharing them.

The app supports light and dark appearances. System Focus integration is experimental. Notifications, calls, critical alerts and in-app messages may still appear. This preview has not completed full product acceptance testing.

## Build on macOS

Use a fresh checkout with Xcode Command Line Tools, Go as specified in [go.mod](go.mod) and Python 3.13. The preview uses existing media in the repository. Allow several GB of free space.

```sh
python3 -m venv .cache/venv
source .cache/venv/bin/activate
python -m pip install Pillow==12.2.0
go mod download && go mod verify
go vet ./...
go test -race -count=1 ./...
FOCUS_ALLOW_ADHOC_DMG=1 python scripts/preview.py
```

The universal app is at `.build/归径.app`. The two DMGs and checksums are in `.build/preview/`. [Actions](.github/workflows/macos.yml) tests the host build, checks bundled resources against the manifest, then mounts both images to verify signatures and architecture. Pushing a `vX.Y.Z` tag matching `VERSION` in `scripts/build.py` publishes a **prerelease**. This does not certify system notification behavior or replace the production acceptance process.

## License and credits

The [MIT license](LICENSE) covers original source code only. Branding, artwork, screenshots, recordings, music, video and third-party resources retain their respective rights. See [code notices](assets/CODE-LICENSES.txt), [nature audio](assets/media/v5/AUDIO-NOTICES.txt), [music](assets/media/v5/THIRD-PARTY-NOTICES.txt), [footage](assets/media/v5/VIDEO-NOTICES.txt) and [demo credits](videos/product-intro/CREDITS.md). Screenshots are cropped from the project’s demo recording.
