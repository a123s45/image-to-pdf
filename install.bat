@echo off
REM install.bat - 一键安装脚本
REM 自动复制 VBScript 到 SendTo 文件夹并配置路径

echo ========================================
echo Image to PDF Converter - 安装脚本
echo ========================================
echo.

REM 检查 Python 是否安装
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [错误] 未检测到 Python，请先安装 Python 3.13+
    pause
    exit /b 1
)

echo [1/4] 安装 Python 依赖...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo [错误] 依赖安装失败
    pause
    exit /b 1
)

echo [2/4] 复制 VBScript 到 SendTo 文件夹...
set "sendToDir=%APPDATA%\Microsoft\Windows\SendTo"
copy "Convert to PDF.vbs" "%sendToDir%\" >nul
if %errorlevel% neq 0 (
    echo [错误] 复制失败，请检查权限
    pause
    exit /b 1
)

echo [3/4] 配置 VBScript 路径...
REM 获取当前 Python 路径
for /f "delims=" %%i in ('where python') do set "pythonPath=%%i" & goto :found
:found
echo 检测到 Python: %pythonPath%

REM 获取当前脚本路径
set "scriptPath=%~dp0ConvertImagesToPdf.py"
echo 脚本路径: %scriptPath%

REM 更新 VBScript 中的路径（需要 PowerShell 辅助）
powershell -Command "(Get-Content '%sendToDir%\Convert to PDF.vbs') -replace 'strPython = .*', 'strPython = \"%pythonPath%\"' -replace 'strScript = .*', 'strScript = \"%scriptPath%\"' | Set-Content '%sendToDir%\Convert to PDF.vbs'"

echo [4/4] 安装完成！
echo.
echo 使用方法：
echo   1. 选中一张或多张图片
echo   2. 右键 -^> 发送到 -^> Convert to PDF
echo   3. PDF 会生成在图片所在目录
echo.
echo 日志位置: %LOCALAPPDATA%\Scripts\convert_log.txt
echo.
pause
