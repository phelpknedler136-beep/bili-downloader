# 📺 B站视频终极下载器 (Bili Downloader)

这是一个基于 Python 和 FastAPI 开发的 B 站视频抓取与下载工具。提供极简的 Web UI 控制台，支持一键解析、下载并自动合并 B 站的音视频流。

## ✨ 核心特性
- **开箱即用**：内置 `imageio-ffmpeg`，无需用户手动配置系统环境变量即可完成音视频合并。
- **Web 控制台**：提供友好的前端图形界面，实时反馈下载状态。
- **纯净直连**：针对本地代理冲突进行了底层优化，直连 B 站接口，告别网络报错。

## 🛠️ 运行环境
- **OS**: Windows / macOS / Linux
- **Python**: 3.9 或更高版本

## 📦 安装依赖
在项目根目录下，打开终端并运行以下命令安装所需依赖：
```bash
pip install -r requirements.txt