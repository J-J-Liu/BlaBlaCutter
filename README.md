# BlaBlaCutter

> BlaBlaCut 静态网站的智能内容生成工具 - 自动解读 PDF 论文并生成结构化报告

BlaBlaCutter 是一个专为学术论文解读设计的自动化工具，通过集成 MinerU PDF 解析服务和通义千问大语言模型，将 PDF 论文转换为多层次的结构化分析报告。生成的报告可直接用于 [BlaBlaCut](https://j-j-liu.github.io/BlaBlaCut/) 网站发布。

## ✨ 核心特性

- **🤖 PDF 自动解析** - 基于 MinerU 服务，智能提取 PDF 中的文本、图片和表格数据
- **📊 多层次分析** - 生成 3 种不同深度的报告：技术分析、通俗讲解、图表详解
- **🧠 LLM 驱动** - 采用通义千问模型，智能提取论文核心贡献、技术细节和实验结果
- **🔧 模块化架构** - 清晰的代码结构，易于扩展和维护
- **🖼️ 智能图片处理** - 自动提取论文图表并生成独立的图像分析报告
- **📝 元数据管理** - 自动提取作者、期刊、年份等论文基本信息

## 🚀 快速开始

### 环境要求

- Python 3.10 或更高版本
- pip 包管理工具

### 三步上手

#### 1️⃣ 安装依赖

```bash
pip install -r requirements.txt
```

#### 2️⃣ 配置 API Key

在项目根目录创建 `.env` 文件，填入必要的 API 密钥：

```bash
# 通义千问 API Key（必需）
DASHSCOPE_API_KEY=your_dashscope_api_key_here

# MinerU API Token（必需，用于 PDF 解析）
MINERU_API_TOKEN=your_mineru_token_here
```

**获取 API Key：**
- **通义千问 API Key**：访问 [百炼控制台](https://bailian.console.aliyun.com/?tab=model#/api-key) 创建
- **MinerU Token**：访问 [MinerU Token 管理](https://mineru.net/apiManage/token) 创建

#### 3️⃣ 运行分析

```bash
# 分析 PDF 文件
python main.py /path/to/your/paper.pdf

# 或分析已解析的 Markdown 目录
python main.py /path/to/markdown_directory
```

分析完成后，结果将保存在 `outputs/` 目录中。

---

## 📖 详细安装与配置

### Python 环境准备

确保您的系统已安装 Python 3.10+：

```bash
python --version  # 检查版本
```

### 安装依赖包

项目依赖以下核心库：

- `requests` - HTTP 请求处理
- `PyMuPDF` - PDF 元数据提取
- `python-dotenv` - 环境变量管理

安装命令：

```bash
pip install -r requirements.txt
```

### API Key 配置说明

#### 通义千问 API Key (DASHSCOPE_API_KEY)

- **用途**：驱动 LLM 进行论文分析
- **获取方式**：
  1. 访问 [阿里云百炼控制台](https://bailian.console.aliyun.com/?tab=model#/api-key)
  2. 创建 API Key
  3. 复制 Key 到 `.env` 文件

- **模型配置**（代码中已预配置）：
  - 文本分析模型：`qwen3-max`
  - 图片解析模型：`qwen3-vl-plus`

#### MinerU API Token (MINERU_API_TOKEN)

- **用途**：PDF 文件解析服务
- **获取方式**：
  1. 访问 [MinerU Token 管理页面](https://mineru.net/apiManage/token)
  2. 创建 Token
  3. 复制 Token 到 `.env` 文件

### 配置验证

创建 `.env` 文件后，运行以下命令验证配置：

```bash
python -c "from src import config; print('✅ 配置成功' if config.API_KEY and config.MINERU_API_TOKEN else '❌ 缺少 API Key')"
```

---

## 💡 使用方法

### 支持的输入格式

BlaBlaCutter 支持两种输入模式：

#### 模式 A：PDF 文件输入（推荐）

直接提供 PDF 文件路径，工具将自动完成解析和分析全流程：

```bash
python main.py inputs/paper.pdf
```

**工作流程**：
1. 上传 PDF 到 MinerU 服务
2. 等待解析完成（自动轮询状态）
3. 下载解析结果（Markdown + 图片）
4. 执行 LLM 分析
5. 生成结构化报告

#### 模式 B：Markdown 目录输入

如果已有 MinerU 解析后的目录（包含 `.md` 文件和图片），可直接分析：

```bash
python main.py /path/to/markdown_directory
```

**目录要求**：
- 必须包含至少一个 `.md` 文件
- 优先读取 `full.md` 或 `md.md`
- 图片文件可放在 `images/` 子目录

### 命令行参数

```bash
usage: main.py [-h] input_path

positional arguments:
  input_path   输入路径：PDF 文件或包含 .md 文件的目录

optional arguments:
  -h, --help   显示帮助信息
```

### 使用示例

**示例 1：分析单篇论文**

```bash
python main.py inputs/ipcp.pdf
```

输出：
```
📄 检测到 PDF 文件输入: inputs/ipcp.pdf
[1/4] 正在申请上传链接: ipcp.pdf ...
[2/4] 正在上传文件内容...
      上传成功! Batch ID: 1234567890
[3/4] 开始等待解析完成 (每5秒查询一次)...
      正在解析中... 已处理: 15/15 页
      解析完成！
[4/4] 正在下载结果文件...
[Success] 文件已保存至: /path/to/ipcp_result.zip
✅ PDF 解析完成，工作目录: /path/to/ipcp_extracted

--- [核心技术提取] 正在提取关键技术点列表 ---
--- [核心技术细节] 开始深度挖掘 ---
✅ 主报告已保存
✅ 通俗解释报告已保存: ELI5_notes.md
✅ 图表报告已保存
```

**示例 2：批量处理**

```bash
# 处理多个 PDF 文件
for pdf in inputs/*.pdf; do
    python main.py "$pdf"
done
```

---

## 📂 输出文件说明

分析完成后，在 `outputs/` 目录下生成以下结构：

```
outputs/
└── [论文标题_slug]/          # 以论文标题命名的子目录
    ├── info.json             # 论文元数据（作者、期刊、年份等）
    ├── paper_notes.md        # 技术分析报告（主报告）
    ├── ELI5_notes.md         # 通俗解释报告
    ├── figs_notes.md         # 图表详解报告
    └── images/               # 复制的图片资源
        ├── figure1.jpg
        ├── figure2.png
        └── ...
```

### 各文件详细说明

#### 1️⃣ `info.json` - 论文元数据

包含论文的基本信息，以 JSON 格式存储：

```json
{
  "index": "paper-title-slug",
  "paper_title": "论文完整标题",
  "metadata": {
    "authors": ["作者1", "作者2"],
    "venue": "会议/期刊名称",
    "year": "2024",
    "affiliations": ["机构1", "机构2"]
  },
  "description": "论文简短描述"
}
```

#### 2️⃣ `paper_notes.md` - 技术分析报告（主报告）

面向专业读者的深度技术分析，包含以下章节：

- **0. 论文基本信息** - 作者、发表期刊/会议、年份、机构
- **1. 摘要** - 结构化摘要（目的、方法、结果、结论）
- **2. 背景知识与核心贡献** - 研究背景、动机及核心贡献
- **3. 核心技术和实现细节** - 技术架构概览 + 逐点深入分析
- **4. 实验方法与实验结果** - 实验设置、结果数据、消融实验

**适用场景**：
- 研究人员快速了解论文技术细节
- 开发者参考实现方案
- 技术调研文献综述

#### 3️⃣ `ELI5_notes.md` - 通俗解释报告

用通俗易懂的语言解释论文核心创新点：

- **整体创新点通俗解读** - 用生活化比喻解释核心思想
- **逐个技术点的通俗解释** - 将专业术语转化为直觉性概念

**特点**：
- 避免专业术语和数学公式
- 使用类比和实例说明
- 聚焦"为什么"而非"怎么做"

**适用场景**：
- 快速了解论文价值（非专家读者）
- 向团队成员展示研究成果
- 准备演讲或分享材料

#### 4️⃣ `figs_notes.md` - 图表详解报告

对论文中的每个图表进行独立分析：

```markdown
### 图表标题或文件名

![图表](images/figure1.jpg)

**图表分析内容**：
- 图表类型和目的
- 关键数据解读
- 与论文结论的关系
```

**特点**：
- 每个图表独立分析，上下文完整
- 结合图表说明（caption）进行解读
- 支持高精度图片分析

#### 5️⃣ `images/` - 图片资源目录

从原始 PDF 中提取的所有图片文件，按原始顺序排列。

---

## 🏗️ 项目架构

### 工作流程图

```
PDF 文件输入
     ↓
[MinerU 解析服务]
     ↓
┌─────────────────────────────┐
│  Markdown 文本 + 图片资源    │
│  (full.md, images/)         │
└─────────────────────────────┘
     ↓
[BlaBlaCutter 分析引擎]
     ↓
┌──────────────┬──────────────┬──────────────┐
│              │              │              │
paper_notes  ELI5_notes  figs_notes  info.json
(技术分析)   (通俗讲解)  (图表详解)  (元数据)
```

### 核心模块说明

```
src/
├── config.py           # 配置管理
│   ├── API 配置（通义千问、MinerU）
│   ├── 模型选择（qwen3-max、qwen3-vl-plus）
│   └── 系统提示词
│
├── mineru_client.py    # MinerU 服务客户端
│   ├── 上传 PDF 文件
│   ├── 轮询解析状态
│   └── 下载解析结果
│
├── parser.py           # 文件解析模块
│   ├── Markdown 图片提取
│   ├── 论文元数据提取
│   ├── PDF 元数据读取
│   └── 图片说明映射
│
├── llm_client.py       # LLM API 客户端
│   ├── Prompt Cache 优化
│   ├── JSON 结构化输出
│   ├── 速率限制处理
│   └── 重试机制
│
├── core.py             # 核心业务逻辑
│   ├── 上下文构建（文本 + 图片）
│   ├── 技术点提取
│   ├── 技术深挖分析
│   ├── ELI5 通俗解释
│   ├── 图表独立分析
│   └── 元数据生成
│
├── prompts.py          # 提示词模板
│   ├── 全局样式提示
│   ├── ELI5 角色提示
│   ├── 图表分析提示
│   └── 元数据提取提示
│
├── utils.py            # 工具函数
│   ├── 图片 Base64 编码
│   ├── 文档内容格式化
│   ├── 图片引用修正
│   ├── ZIP 文件解压
│   └── URL Slug 生成
│
└── __init__.py         # 模块初始化

main.py                 # 主入口（命令行接口）
```

### 技术实现亮点

1. **Prompt Cache 优化**
   - 使用 Anthropic 的 ephemeral cache 机制
   - 减少重复上下文的 Token 消耗
   - 降低 API 调用成本

2. **JSON 结构化输出**
   - 强制 LLM 返回 JSON 格式
   - 确保技术点提取的稳定性
   - 便于后续数据处理

3. **图片智能引用修正**
   - 自动检测 Markdown 中的图片引用
   - 修正相对路径为绝对路径
   - 生成图片说明映射表

4. **双模型协同**
   - `qwen3-max`：长文本分析（摘要、技术深挖）
   - `qwen3-vl-plus`：视觉理解（图表解析）

5. **容错与重试机制**
   - API 速率限制自动等待
   - 最多 5 次重试
   - 异常降级处理

---

## ❓ 常见问题（FAQ）

### 配置相关

**Q: 提示 `DASHSCOPE_API_KEY not found` 怎么办？**

A: 请检查以下步骤：
1. 确认已在项目根目录创建 `.env` 文件
2. 检查文件内容格式：`DASHSCOPE_API_KEY=your_key_here`（无引号）
3. 确保 `.env` 文件不在 `.gitignore` 中被忽略
4. 重启终端或 IDE 以重新加载环境变量

---

**Q: MinerU Token 在哪里获取？**

A:
1. 访问 [MinerU Token 管理页面](https://mineru.net/apiManage/token)
2. 登录或注册账号
3. 创建新 Token
4. 复制 Token 到 `.env` 文件：`MINERU_API_TOKEN=your_token_here`

---

### 使用相关

**Q: 支持哪些 PDF 格式？**

A: 支持：
- 标准 PDF 文件（.pdf）
- 包含图片、表格的学术论文
- 双栏排版（如 IEEE/ACM 模板）
- 中文和英文论文

不支持：
- 加密或密码保护的 PDF
- 扫描版 PDF（图片格式）

---

**Q: PDF 解析失败怎么办？**

A: 可能的原因和解决方案：
1. **API Token 无效**：检查 `MINERU_API_TOKEN` 是否正确
2. **网络问题**：检查网络连接，确保可访问 mineru.net
3. **PDF 文件损坏**：尝试用 PDF 阅读器打开文件
4. **服务端错误**：稍后重试或联系 Mineru 支持

---

**Q: 分析一篇论文需要多长时间？**

A: 典型耗时：
- PDF 解析：1-5 分钟（取决于页数）
- LLM 分析：3-10 分钟（取决于论文长度和图片数量）
- 总计：约 5-15 分钟

---

### 费用相关

**Q: 使用 BlaBlaCutter 需要多少费用？**

A: 费用主要由两部分组成：

1. **通义千问 API 费用**：
   - 按实际 Token 消耗计费
   - 典型论文（10-15 页）：约 ¥0.5-2 元
   - 详细定价参考：[阿里云百炼价格页](https://bailian.console.aliyun.com/)

2. **MinerU 解析费用**：
   - 免费额度：每月一定页数
   - 超出后按页数计费
   - 具体定价参考 MinerU 官方说明


### 错误排查

**Q: 遇到 `429 Rate Limit` 错误？**

A: 这是 API 速率限制，工具会自动等待并重试。如频繁出现：
1. 减少并发请求数
2. 增加请求间隔时间
3. 考虑升级 API 套餐

---

**Q: 图片引用错误或丢失？**

A: 检查：
1. MinerU 解析结果是否包含 `images/` 目录
2. Markdown 中的图片路径格式是否正确
3. 查看 `parser.py` 日志，确认图片提取是否成功

---

## 🔗 相关链接

- **BlaBlaCut 网站**：[https://j-j-liu.github.io/BlaBlaCut/](https://j-j-liu.github.io/BlaBlaCut/)
- **通义千问文档**：[阿里云百炼文档中心](https://help.aliyun.com/zh/model-studio/)
- **MinerU 官网**：[https://mineru.net/](https://mineru.net/)

---

## 📮 联系方式

如有问题或建议，欢迎联系：isliujunjie@163.com

---

**BlaBlaCutter - 让论文解读更高效 🚀**
