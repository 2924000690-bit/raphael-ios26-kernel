# raphael-ios26 — 在 Redmi K20 Pro 上跑 iOS 26 内核

用 GitHub Actions 的 macOS runner 构建 **XNU 12377**（iOS 26 / macOS 26 内核源码），叠加 [Bergamota](https://github.com/ry-diffusion/Bergamota) 的 iOS 26 移植补丁与 [UniXNU raphael](https://github.com/Gsjsjzhznsz/UniXNU-raphael-iOS18-K20Pro) 的 SM8150 设备补丁，产出 `kernel.development.sweet`。配合自建 UEFI 引导链和 iOS 26.6.2 根文件系统，在 Redmi K20 Pro（`raphael` / `d22` / SM8150）上启动到 SpringBoard。

> 本项目仅面向**自备设备、自备 iOS 根镜像**的折腾用途。仓库**不包含也不分发** Apple 的 iOS 根文件系统、IPSW、设备固件或 KDK。

## 当前状态（2026-12）

- ✅ 启动到 SpringBoard（iOS 26.6.2 / iPhone 11 `23G90` 根文件系统）
- ✅ UFS + HFS+ 根卷读写（约 24 GiB，`darwin` 分区）
- ✅ Adreno 640 显示与 GPU 合成（含 GMU 页表 WCOMB 修复）
- ✅ 触摸、按键、电量显示
- 🚧 Wi-Fi（WCN3990）：固件启动、QMI/HTC/WMI 服务连接已打通，正在做 HTT 初始化
- ❌ 蜂窝、相机、音频、蓝牙等尚未移植

每个内核构建都是实验性的，功能随提交变化。

## 构建

fork 本仓库后，在 Actions 中运行：

| workflow | 内容 |
| --- | --- |
| `xnu-ios26-raphael` | 基础内核（含 GPU/UFS/触摸等设备补丁） |
| `xnu-ios26-raphael-wifi` | 在基础内核上编译并链接 ath10k Wi-Fi 栈 |
| `publish-kernel` | 把构建产物发布为 release |

构建会下载 Apple 开源的 XNU / HFS 源码，以及 Bergamota、UniXNU raphael 补丁集，需要 macOS 26 runner（Xcode 26、KDK 26.5）。产物为 `kernel.development.sweet`，同时上传到 run 的 `xnu-kernel` artifact。

Release 只保留当前最新的一次构建；历史构建可在 Actions 里按 commit 查找。

## 刷机前提

本仓库**只产出内核**，要真正开机还需要：

- 已解锁 Bootloader 的 Redmi K20 Pro（`raphael`）
- 项目自建的 UEFI / boot payload（如 HeliumStudio hackios 的 `raphael-uefi`）
- 自备的 iOS 26.6.2 根文件系统（从自己持有的 IPSW 构建，参考 `ios26-root` workflow；**请勿分发**）
- 对应机型的 ADT / toml 等设备描述文件

## 仓库结构

- `.github/workflows/` — 构建流程
- `fixes/` — 最后叠加的本地补丁
- `.ci/` — 构建期补丁脚本（BearSSL 源、ath10k CE 轮询、HFSINC 日志抑制等）
- `kernel/` — 最近一次发布的内核（发布流程写入，历史遗留）

## 许可与第三方

- 本仓库的脚本与补丁：MIT，见 [`LICENSE`](LICENSE)
- XNU、HFS：Apple Public Source License 2.0
- Bergamota、UniXNU raphael、blacktop/darwin-xnu-build：见各自仓库
- ath10k（Linux，GPL-2.0）：内核中包含由此编译的目标文件；对 ath10k 的修改与构建脚本见 `.ci/`，源码可从 kernel.org 获取
- 完整说明见 [`NOTICE`](NOTICE)

## 免责声明

实验性项目，可能导致数据丢失或设备变砖，风险自负。与 Apple、小米、高通均无关，不提供任何担保。
