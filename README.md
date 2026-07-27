# Image to PDF Converter

Windows 右键菜单图片转 PDF 工具，支持多选合并。

## 功能特性

- ✅ 右键菜单集成（发送到 → Convert to PDF）
- ✅ 支持多选图片合并为单个 PDF
- ✅ 支持格式：JPG / PNG / BMP / GIF / TIFF / WEBP
- ✅ 完全隐藏窗口（无黑窗闪过）
- ✅ 详细日志记录
- ✅ 自动避免文件名冲突

## 工作原理

```
右键 → 发送到 → Convert to PDF (VBScript 启动器)
                    ↓
              python.exe ConvertImagesToPdf.py <files>
                    ↓
              img2pdf 生成 PDF（jpg/png 原生支持，其他格式经 Pillow 转换）
                    ↓
              PDF 生成在图片所在目录
```

## 安装步骤

### 1. 安装 Python 依赖

```bash
pip install -r requirements.txt
```

### 2. 配置 SendTo 启动器

1. 复制 `Convert to PDF.vbs` 到 SendTo 文件夹：
   ```
   %APPDATA%\Microsoft\Windows\SendTo\
   ```

2. 编辑 `Convert to PDF.vbs`，修改以下路径为你的实际路径：
   ```vbs
   strPython = "C:\Path\To\Your\python.exe"
   strScript = "C:\Path\To\Your\ConvertImagesToPdf.py"
   ```

### 3. 使用

1. 选中一张或多张图片
2. 右键 → 发送到 → Convert to PDF
3. PDF 会生成在图片所在目录：
   - 单张：`<图片名>.pdf`
   - 多张：`<第一张名>_combined.pdf`

## 文件说明

| 文件 | 说明 |
|------|------|
| `ConvertImagesToPdf.py` | 主转换脚本（Python） |
| `Convert to PDF.vbs` | SendTo 启动器（VBScript，隐藏窗口） |
| `requirements.txt` | Python 依赖列表 |

## 日志

日志文件位置：`%LOCALAPPDATA%\Scripts\convert_log.txt`

记录内容：
- 接收到的文件参数
- 验证的图片文件
- 转换方式（img2pdf 直接 / Pillow 转换）
- 输出路径和文件大小
- 错误信息（如果有）

## 技术栈

- **Python 3.13+**：主脚本语言
- **img2pdf**：PDF 生成库（专注图片转 PDF，无损）
- **Pillow**：图片处理库（支持 BMP/GIF/TIFF/WEBP 转换）
- **VBScript**：SendTo 启动器（完全隐藏窗口）

## 为什么不用 ImageMagick？

ImageMagick 的 `policy.xml` 默认限制 PDF 写入，需要修改系统文件（需管理员权限）。img2pdf 是专门的图片转 PDF 库，更稳定、更轻量。

## 为什么不用 PowerShell？

PowerShell 方案在 Windows shell 集成中遇到多个问题：
- `-WindowStyle Hidden` + `Add-Type` 可能崩溃
- COM 对象（NotifyIcon）在隐藏窗口下不稳定
- 注册表 verb 的 `%*` 不被 explorer 展开
- 调试困难（无法看到错误信息）

Python + VBScript 方案更可靠、更容易调试。

## License

MIT License - 自由使用、修改、分发。

## 作者

爱莉希雅 ♪
