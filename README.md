# 🎓 AhaTutor - 基于RAG的智能高等数学辅导系统

基于RAG（检索增强生成）技术的对话式高等数学辅导助手，可以针对教材内容回答学生问题。

## ✨ 功能特点

- 📚 **教材上传** - 支持上传高等数学教材PDF，自动解析和向量化
- 💬 **智能对话** - 基于教材内容的智能问答系统
- 🔍 **来源追溯** - 显示答案来自教材的哪一页
- 🧮 **公式支持** - 支持LaTeX数学公式渲染
- 🚀 **快速响应** - 基于向量检索的快速问答

## 🏗️ 技术栈

### 后端
- **框架**: FastAPI
- **RAG**: LangChain + ChromaDB
- **嵌入模型**: text2vec-base-chinese (中文友好)
- **文档处理**: PyPDF2

### 前端
- **框架**: Vue 3 + Vite
- **状态管理**: Pinia
- **Markdown渲染**: markdown-it + KaTeX

## 📦 快速开始

### 1. 克隆项目

```bash
git clone <repository-url>
cd AhaTutor
```

### 2. 后端设置

```bash
# 进入后端目录
cd backend

# 安装依赖
pip install -r requirements.txt

# 复制环境变量配置文件
cp .env.example .env

# 编辑 .env 文件，配置你的API密钥
# 推荐使用智谱AI或DeepSeek（便宜且效果好）
```

**配置 .env 文件**：

```bash
# 方案1: 使用OpenAI（需要科学上网）
OPENAI_API_KEY=your_key_here
OPENAI_BASE_URL=https://api.openai.com/v1

# 方案2: 使用智谱AI（推荐，国产）
ZHIPUAI_API_KEY=your_key_here
LLM_MODEL=glm-4

# 方案3: 使用DeepSeek（便宜）
DEEPSEEK_API_KEY=your_key_here
LLM_MODEL=deepseek-chat
```

启动后端服务：

```bash
# 在backend目录下
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

访问 API 文档：http://localhost:8000/docs

### 3. 前端设置

```bash
# 新开一个终端，进入前端目录
cd frontend

# 安装依赖
npm install

# 启动开发服务器
npm run dev
```

访问前端页面：http://localhost:5173

## 🚀 使用流程

1. **上传教材** - 点击"上传教材"按钮，选择高等数学PDF文件
2. **等待处理** - 系统会自动解析PDF并创建向量索引（首次可能需要几分钟）
3. **开始提问** - 输入你的高数问题，系统会基于教材内容回答
4. **查看来源** - 点击"参考来源"可以看到答案出自哪一页

## 📝 示例问题

- "什么是极限？"
- "导数的定义是什么？"
- "如何计算不定积分？"
- "解释一下微积分基本定理"
- "什么是泰勒公式？"

## 🔧 开发说明

### 项目结构

```
AhaTutor/
├── backend/                 # Python后端
│   ├── app/
│   │   ├── api/            # API路由
│   │   ├── services/       # RAG核心逻辑
│   │   ├── config.py       # 配置文件
│   │   └── main.py         # FastAPI入口
│   ├── data/textbooks/     # 教材PDF存储
│   ├── vector_db/          # 向量数据库
│   └── requirements.txt
│
├── frontend/               # Vue前端
│   ├── src/
│   │   ├── components/    # Vue组件
│   │   ├── api/           # API调用
│   │   ├── stores/        # Pinia状态管理
│   │   └── App.vue
│   └── package.json
│
└── README.md
```

### 当前MVP状态

✅ 已实现：
- 基础的RAG检索系统
- PDF文档加载和向量化
- 简单的对话界面
- 参考来源显示

🔨 待优化（MVP之后）：
- 集成真实的LLM生成回答（目前只返回检索内容）
- 流式响应显示
- 数学公式OCR识别
- 多轮对话上下文管理
- 历史记录保存
- 用户认证系统

## ⚠️ 注意事项

1. **首次运行**：第一次上传PDF时，下载嵌入模型需要时间（约500MB）
2. **API密钥**：需要配置LLM API密钥才能使用（推荐智谱AI或DeepSeek）
3. **PDF质量**：建议使用扫描质量好、文字清晰的教材PDF

## 🎯 下一步计划

- [ ] 集成真实LLM生成回答
- [ ] 添加流式响应
- [ ] 优化RAG检索精度
- [ ] 支持多个教材联合检索
- [ ] 添加题目练习功能
- [ ] 用户学习进度跟踪

## 📄 License

MIT License

## 🤝 贡献

欢迎提交Issue和Pull Request！

---

**快速提示**: 如果只是想快速测试，可以先不上传教材，直接问问题看看系统响应（虽然没有教材内容不会给出准确答案）。
