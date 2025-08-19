import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext, filedialog
import subprocess
import threading
import os

class ModernMetabookGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Metabook.AI 网络小说创作平台")
        self.root.geometry("1000x700")
        self.root.configure(bg='#2c3e50')
        
        # 设置窗口图标和最小尺寸
        self.root.minsize(800, 600)
        
        # 设置样式
        self.setup_styles()
        
        # 创建主框架
        self.main_frame = ttk.Frame(root, padding="15")
        self.main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # 配置网格权重
        root.columnconfigure(0, weight=1)
        root.rowconfigure(0, weight=1)
        self.main_frame.columnconfigure(1, weight=1)
        self.main_frame.rowconfigure(2, weight=1)
        
        self.create_widgets()
        
    def setup_styles(self):
        """设置现代化样式"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # 配置颜色主题
        style.configure('Title.TLabel', 
                       font=('Segoe UI', 18, 'bold'), 
                       foreground='#2c3e50',
                       background='#ecf0f1')
        
        style.configure('Header.TLabel', 
                       font=('Segoe UI', 12, 'bold'), 
                       foreground='#34495e',
                       background='#ecf0f1')
        
        style.configure('Info.TLabel', 
                       font=('Segoe UI', 9), 
                       foreground='#7f8c8d',
                       background='#ecf0f1')
        
        # 配置Notebook样式
        style.configure('TNotebook', background='#ecf0f1')
        style.configure('TNotebook.Tab', 
                       font=('Segoe UI', 10, 'bold'),
                       padding=[20, 10],
                       background='#bdc3c7')
        style.map('TNotebook.Tab',
                 background=[('selected', '#3498db'), ('active', '#95a5a6')])
        
    def create_widgets(self):
        # 标题栏
        self.create_header()
        
        # 创建选项卡
        self.notebook = ttk.Notebook(self.main_frame)
        self.notebook.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 15))
        
        # 创建各个选项卡
        self.create_ai_tab()
        self.create_chapter_tab()
        self.create_story_tab()
        self.create_init_tab()
        self.create_help_tab()
        
        # 输出区域
        self.create_output_area()
        
        # 状态栏
        self.create_status_bar()
        
    def create_header(self):
        """创建标题栏"""
        header_frame = ttk.Frame(self.main_frame)
        header_frame.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 15))
        header_frame.columnconfigure(1, weight=1)
        
        # 标题
        title_label = ttk.Label(header_frame, 
                               text="📚 Metabook.AI 网络小说创作平台", 
                               style='Title.TLabel')
        title_label.grid(row=0, column=0, sticky=tk.W)
        
        # 版本信息
        version_label = ttk.Label(header_frame, 
                                 text="AI驱动的智能创作助手", 
                                 style='Info.TLabel')
        version_label.grid(row=1, column=0, sticky=tk.W)
        
        # 快速操作按钮
        button_frame = ttk.Frame(header_frame)
        button_frame.grid(row=0, column=1, rowspan=2, sticky=tk.E)
        
        version_btn = ttk.Button(button_frame, text="版本信息", 
                                command=self.show_version)
        version_btn.pack(side=tk.RIGHT, padx=(5, 0))
        
        clean_btn = ttk.Button(button_frame, text="清除AI痕迹", 
                              command=self.clean_ai)
        clean_btn.pack(side=tk.RIGHT, padx=(5, 0))
        
    def create_ai_tab(self):
        """创建AI设置选项卡"""
        ai_frame = ttk.Frame(self.notebook, padding="20")
        self.notebook.add(ai_frame, text="🤖 AI设置")
        
        # 说明文字
        info_label = ttk.Label(ai_frame, 
                              text="配置AI服务API密钥以启用智能创作功能", 
                              style='Info.TLabel')
        info_label.grid(row=0, column=0, columnspan=2, sticky=tk.W, pady=(0, 20))
        
        # AI服务选择
        ttk.Label(ai_frame, text="AI服务提供商:", style='Header.TLabel').grid(
            row=1, column=0, sticky=tk.W, padx=(0, 10), pady=5)
        
        self.ai_service = tk.StringVar(value="openai")
        ai_services = [
            ("OpenAI", "openai"),
            ("DeepSeek", "deepseek"), 
            ("Grok", "grok"),
            ("Gemini", "gemini")
        ]
        
        ai_frame_services = ttk.Frame(ai_frame)
        ai_frame_services.grid(row=1, column=1, sticky=(tk.W, tk.E), pady=5)
        
        for i, (name, value) in enumerate(ai_services):
            rb = ttk.Radiobutton(ai_frame_services, text=name, value=value, 
                                variable=self.ai_service)
            rb.grid(row=0, column=i, padx=(0, 20))
        
        # API密钥输入
        ttk.Label(ai_frame, text="API密钥:", style='Header.TLabel').grid(
            row=2, column=0, sticky=tk.W, padx=(0, 10), pady=(20, 5))
        
        self.api_key = tk.StringVar()
        api_entry = ttk.Entry(ai_frame, textvariable=self.api_key, show="*", width=60)
        api_entry.grid(row=2, column=1, sticky=(tk.W, tk.E), pady=(20, 5))
        
        # 显示/隐藏密码按钮
        show_btn = ttk.Button(ai_frame, text="👁", width=3, 
                             command=lambda: self.toggle_password_visibility(api_entry))
        show_btn.grid(row=2, column=2, padx=(5, 0), pady=(20, 5))
        
        # Base URL输入（可选）
        ttk.Label(ai_frame, text="Base URL (可选):", style='Header.TLabel').grid(
            row=3, column=0, sticky=tk.W, padx=(0, 10), pady=5)
        
        self.base_url = tk.StringVar()
        url_entry = ttk.Entry(ai_frame, textvariable=self.base_url, width=60)
        url_entry.grid(row=3, column=1, sticky=(tk.W, tk.E), pady=5)
        
        # 设置按钮
        set_btn = ttk.Button(ai_frame, text="✅ 设置AI服务", 
                            command=self.set_ai_service)
        set_btn.grid(row=4, column=0, columnspan=2, pady=30)
        
        ai_frame.columnconfigure(1, weight=1)
        
    def create_chapter_tab(self):
        """创建章节创作选项卡"""
        chapter_frame = ttk.Frame(self.notebook, padding="20")
        self.notebook.add(chapter_frame, text="📝 章节创作")
        
        # 说明文字
        info_label = ttk.Label(chapter_frame, 
                              text="为指定作品创建新章节正文内容", 
                              style='Info.TLabel')
        info_label.grid(row=0, column=0, columnspan=2, sticky=tk.W, pady=(0, 20))
        
        # 作品ID输入
        ttk.Label(chapter_frame, text="作品ID:", style='Header.TLabel').grid(
            row=1, column=0, sticky=tk.W, padx=(0, 10), pady=5)
        
        self.chapter_story_id = tk.StringVar()
        story_entry = ttk.Entry(chapter_frame, textvariable=self.chapter_story_id, width=50)
        story_entry.grid(row=1, column=1, sticky=(tk.W, tk.E), pady=5)
        
        # 章节数量输入
        ttk.Label(chapter_frame, text="章节数量:", style='Header.TLabel').grid(
            row=2, column=0, sticky=tk.W, padx=(0, 10), pady=(20, 5))
        
        count_frame = ttk.Frame(chapter_frame)
        count_frame.grid(row=2, column=1, sticky=tk.W, pady=(20, 5))
        
        self.chapter_count = tk.StringVar(value="1")
        count_entry = ttk.Entry(count_frame, textvariable=self.chapter_count, width=10)
        count_entry.pack(side=tk.LEFT)
        
        # 快速选择按钮
        for count in [1, 3, 5, 10]:
            btn = ttk.Button(count_frame, text=str(count), width=3,
                           command=lambda c=count: self.chapter_count.set(str(c)))
            btn.pack(side=tk.LEFT, padx=(5, 0))
        
        # 创建按钮
        create_btn = ttk.Button(chapter_frame, text="🚀 创建章节", 
                               command=self.create_chapter)
        create_btn.grid(row=3, column=0, columnspan=2, pady=30)
        
        chapter_frame.columnconfigure(1, weight=1)
        
    def create_story_tab(self):
        """创建故事创作选项卡"""
        story_frame = ttk.Frame(self.notebook, padding="20")
        self.notebook.add(story_frame, text="📖 故事创作")
        
        # 说明文字
        info_label = ttk.Label(story_frame, 
                              text="为指定作品创建后续故事情节", 
                              style='Info.TLabel')
        info_label.grid(row=0, column=0, columnspan=2, sticky=tk.W, pady=(0, 20))
        
        # 作品ID输入
        ttk.Label(story_frame, text="作品ID:", style='Header.TLabel').grid(
            row=1, column=0, sticky=tk.W, padx=(0, 10), pady=5)
        
        self.story_story_id = tk.StringVar()
        story_entry = ttk.Entry(story_frame, textvariable=self.story_story_id, width=50)
        story_entry.grid(row=1, column=1, sticky=(tk.W, tk.E), pady=5)
        
        # 故事章节数量输入
        ttk.Label(story_frame, text="故事章节数量:", style='Header.TLabel').grid(
            row=2, column=0, sticky=tk.W, padx=(0, 10), pady=(20, 5))
        
        count_frame = ttk.Frame(story_frame)
        count_frame.grid(row=2, column=1, sticky=tk.W, pady=(20, 5))
        
        self.story_count = tk.StringVar(value="1")
        count_entry = ttk.Entry(count_frame, textvariable=self.story_count, width=10)
        count_entry.pack(side=tk.LEFT)
        
        # 快速选择按钮
        for count in [1, 3, 5, 10]:
            btn = ttk.Button(count_frame, text=str(count), width=3,
                           command=lambda c=count: self.story_count.set(str(c)))
            btn.pack(side=tk.LEFT, padx=(5, 0))
        
        # 创建按钮
        create_btn = ttk.Button(story_frame, text="🎭 创建故事", 
                               command=self.create_story)
        create_btn.grid(row=3, column=0, columnspan=2, pady=30)
        
        story_frame.columnconfigure(1, weight=1)
        
    def create_init_tab(self):
        """创建初始化选项卡"""
        init_frame = ttk.Frame(self.notebook, padding="20")
        self.notebook.add(init_frame, text="⚙️ 初始化")
        
        # 说明文字
        info_label = ttk.Label(init_frame, 
                              text="初始化metabook客户端配置", 
                              style='Info.TLabel')
        info_label.grid(row=0, column=0, columnspan=3, sticky=tk.W, pady=(0, 20))
        
        # 配置文件路径
        ttk.Label(init_frame, text="配置文件路径:", style='Header.TLabel').grid(
            row=1, column=0, sticky=tk.W, padx=(0, 10), pady=5)
        
        self.config_path = tk.StringVar()
        config_entry = ttk.Entry(init_frame, textvariable=self.config_path, width=50)
        config_entry.grid(row=1, column=1, sticky=(tk.W, tk.E), pady=5)
        
        # 浏览按钮
        browse_btn = ttk.Button(init_frame, text="📁 浏览", command=self.browse_config)
        browse_btn.grid(row=1, column=2, padx=(5, 0), pady=5)
        
        # 使用默认配置选项
        self.use_default_config = tk.BooleanVar(value=True)
        default_check = ttk.Checkbutton(init_frame, text="使用默认配置文件", 
                                       variable=self.use_default_config)
        default_check.grid(row=2, column=0, columnspan=3, sticky=tk.W, pady=(20, 0))
        
        # 初始化按钮
        init_btn = ttk.Button(init_frame, text="🔧 初始化配置", 
                             command=self.init_config)
        init_btn.grid(row=3, column=0, columnspan=3, pady=30)
        
        init_frame.columnconfigure(1, weight=1)
        
    def create_help_tab(self):
        """创建帮助选项卡"""
        help_frame = ttk.Frame(self.notebook, padding="20")
        self.notebook.add(help_frame, text="❓ 帮助")
        
        # 帮助内容
        help_text = """
Metabook.AI 网络小说创作平台使用指南

📋 基本步骤：
1. 首先在"初始化"选项卡中初始化配置
2. 在"AI设置"选项卡中配置AI服务API密钥
3. 使用"章节创作"或"故事创作"功能开始创作

🔑 支持的AI服务：
• OpenAI - 需要OpenAI API密钥
• DeepSeek - 需要DeepSeek API密钥  
• Grok - 需要Grok API密钥
• Gemini - 需要Google Gemini API密钥

📝 使用说明：
• 作品ID：您要创作的作品唯一标识符
• 章节数量：要创建的章节数量（1-10）
• Base URL：可选的自定义API端点

⚠️ 注意事项：
• 请确保API密钥有效且有足够额度
• 创作过程可能需要一些时间，请耐心等待
• 建议先创建少量章节测试效果

🛠️ 其他功能：
• 清除AI痕迹：清理本地AI相关缓存
• 版本信息：查看当前程序版本
        """
        
        help_label = ttk.Label(help_frame, text=help_text, justify=tk.LEFT, 
                              style='Info.TLabel')
        help_label.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # 按钮区域
        button_frame = ttk.Frame(help_frame)
        button_frame.grid(row=1, column=0, pady=(20, 0))
        
        version_btn = ttk.Button(button_frame, text="查看版本", 
                                command=self.show_version)
        version_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        clean_btn = ttk.Button(button_frame, text="清除AI痕迹", 
                              command=self.clean_ai)
        clean_btn.pack(side=tk.LEFT)
        
        help_frame.columnconfigure(0, weight=1)
        help_frame.rowconfigure(0, weight=1)
        
    def create_output_area(self):
        """创建输出区域"""
        output_frame = ttk.LabelFrame(self.main_frame, text="📊 输出日志", padding="10")
        output_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        output_frame.columnconfigure(0, weight=1)
        output_frame.rowconfigure(0, weight=1)
        
        # 输出文本框
        self.output_text = scrolledtext.ScrolledText(
            output_frame, height=12, width=80, 
            font=('Consolas', 9),
            bg='#2c3e50', fg='#ecf0f1',
            insertbackground='#ecf0f1'
        )
        self.output_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # 输出控制按钮
        control_frame = ttk.Frame(output_frame)
        control_frame.grid(row=1, column=0, sticky=tk.W, pady=(10, 0))
        
        clear_btn = ttk.Button(control_frame, text="🗑️ 清除输出", 
                              command=self.clear_output)
        clear_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        save_btn = ttk.Button(control_frame, text="💾 保存日志", 
                             command=self.save_log)
        save_btn.pack(side=tk.LEFT)
        
    def create_status_bar(self):
        """创建状态栏"""
        status_frame = ttk.Frame(self.main_frame)
        status_frame.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E))
        
        self.status_label = ttk.Label(status_frame, text="就绪", style='Info.TLabel')
        self.status_label.pack(side=tk.LEFT)
        
        # 进度条
        self.progress = ttk.Progressbar(status_frame, mode='indeterminate')
        self.progress.pack(side=tk.RIGHT, fill=tk.X, expand=True, padx=(10, 0))
        
    def toggle_password_visibility(self, entry):
        """切换密码显示/隐藏"""
        if entry.cget('show') == '*':
            entry.config(show='')
        else:
            entry.config(show='*')
            
    def run_command(self, command):
        """在后台线程中运行命令"""
        def run():
            try:
                self.status_label.config(text="执行中...")
                self.progress.start()
                self.log_output(f"🔧 执行命令: {' '.join(command)}\n")
                
                result = subprocess.run(command, capture_output=True, text=True, encoding='utf-8')
                
                if result.stdout:
                    self.log_output(f"📤 输出:\n{result.stdout}\n")
                if result.stderr:
                    self.log_output(f"⚠️ 错误:\n{result.stderr}\n")
                if result.returncode == 0:
                    self.log_output("✅ 命令执行成功!\n")
                    self.status_label.config(text="执行完成")
                else:
                    self.log_output(f"❌ 命令执行失败，返回码: {result.returncode}\n")
                    self.status_label.config(text="执行失败")
                    
            except Exception as e:
                self.log_output(f"💥 执行出错: {str(e)}\n")
                self.status_label.config(text="执行出错")
            finally:
                self.progress.stop()
                self.status_label.config(text="就绪")
        
        thread = threading.Thread(target=run)
        thread.daemon = True
        thread.start()
        
    def log_output(self, message):
        """在输出区域显示消息"""
        self.output_text.insert(tk.END, message)
        self.output_text.see(tk.END)
        self.root.update_idletasks()
        
    def set_ai_service(self):
        """设置AI服务"""
        service = self.ai_service.get()
        api_key = self.api_key.get()
        base_url = self.base_url.get()
        
        if not api_key:
            messagebox.showerror("错误", "请输入API密钥")
            return
            
        command = ["metabook.exe", "ai", service, "key", api_key]
        
        if base_url:
            command.extend([service, "baseurl", base_url])
            
        self.run_command(command)
        
    def create_chapter(self):
        """创建章节"""
        story_id = self.chapter_story_id.get()
        count = self.chapter_count.get()
        
        if not story_id:
            messagebox.showerror("错误", "请输入作品ID")
            return
            
        if not count.isdigit() or int(count) <= 0:
            messagebox.showerror("错误", "请输入有效的章节数量")
            return
            
        command = ["metabook.exe", "chapter", story_id, count]
        self.run_command(command)
        
    def create_story(self):
        """创建故事"""
        story_id = self.story_story_id.get()
        count = self.story_count.get()
        
        if not story_id:
            messagebox.showerror("错误", "请输入作品ID")
            return
            
        if not count.isdigit() or int(count) <= 0:
            messagebox.showerror("错误", "请输入有效的章节数量")
            return
            
        command = ["metabook.exe", "story", story_id, count]
        self.run_command(command)
        
    def init_config(self):
        """初始化配置"""
        if self.use_default_config.get():
            command = ["metabook.exe", "init"]
        else:
            config_path = self.config_path.get()
            if not config_path:
                messagebox.showerror("错误", "请选择配置文件或使用默认配置")
                return
            command = ["metabook.exe", "init", "--config", config_path]
            
        self.run_command(command)
        
    def browse_config(self):
        """浏览配置文件"""
        filename = filedialog.askopenfilename(
            title="选择配置文件",
            filetypes=[("YAML files", "*.yaml"), ("All files", "*.*")]
        )
        if filename:
            self.config_path.set(filename)
            self.use_default_config.set(False)
            
    def clear_output(self):
        """清除输出"""
        self.output_text.delete(1.0, tk.END)
        
    def save_log(self):
        """保存日志到文件"""
        filename = filedialog.asksaveasfilename(
            title="保存日志",
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
        )
        if filename:
            try:
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write(self.output_text.get(1.0, tk.END))
                messagebox.showinfo("成功", f"日志已保存到: {filename}")
            except Exception as e:
                messagebox.showerror("错误", f"保存失败: {str(e)}")
        
    def show_version(self):
        """显示版本信息"""
        self.run_command(["metabook.exe", "version"])
        
    def clean_ai(self):
        """清除AI痕迹"""
        if messagebox.askyesno("确认", "确定要清除AI痕迹吗？这将清理本地缓存。"):
            self.run_command(["metabook.exe", "clean"])

def main():
    root = tk.Tk()
    app = ModernMetabookGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()
