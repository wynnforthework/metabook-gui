# Metabook.AI GUI 客户端

这是一个为 Metabook.AI 网络小说创作平台命令行工具创建的可视化界面。

## 功能特性

- 🤖 **AI设置**: 支持配置 OpenAI、DeepSeek、Grok、Gemini 等AI服务
- 📝 **章节创作**: 为指定作品创建新章节正文内容
- 📖 **故事创作**: 为指定作品创建后续故事情节
- ⚙️ **初始化配置**: 初始化metabook客户端配置
- 📊 **实时日志**: 显示命令执行过程和结果
- 💾 **日志保存**: 支持保存执行日志到文件

## 使用要求

- Python 3.6+
- tkinter (通常随Python一起安装)
- metabook.exe 程序在同一目录下

## 安装和运行

1. 确保 `metabook.exe` 和 `metabook_gui_modern.py` 在同一目录下
2. 运行GUI程序：
   ```bash
   python metabook_gui_modern.py
   ```

## 使用步骤

1. **初始化配置**: 在"初始化"选项卡中点击"初始化配置"
2. **设置AI服务**: 在"AI设置"选项卡中配置API密钥
3. **开始创作**: 使用"章节创作"或"故事创作"功能

## 支持的AI服务

- OpenAI
- DeepSeek
- Grok
- Gemini

## 注意事项

- 请确保API密钥有效且有足够额度
- 创作过程可能需要一些时间，请耐心等待
- 建议先创建少量章节测试效果

## 文件说明

- `metabook_gui_modern.py`: 主程序文件
- `metabook.exe`: Metabook.AI 命令行工具
- `doc_cli_tutorial.pdf`: 命令行工具使用文档
