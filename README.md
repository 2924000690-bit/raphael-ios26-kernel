# raphael-ios26-kernel

Redmi K20 Pro (`raphael`, SM8150) 的 XNU 12377 / iOS 26 **early-log 内核**构建仓库。

这是把 `ios26-port` 的两个补丁放到 GitHub Actions 的 macOS runner 上实际编译，不是完整可开机镜像。

## 产物

- `kernel.development.sweet`：XNU 12377 + SWEET 16K + raphael PAC 模拟的 DEVELOPMENT 内核。
- 只用于 `fastboot boot` 早期 bring-up，不能直接当 iOS 26 完整 boot。

## 运行

推送到 `main` 或手动 `workflow_dispatch`。工作流会下载 Apple 的 XNU 源代码和 KDK，应用补丁并构建。

## 当前缺口

这个内核还没有 raphael 的 UFS/DSI/触摸/APFS/root switch 驱动，因此即使编译成功也只能用于 early log 验证。

<!-- trigger: 2026-11-29 -->
