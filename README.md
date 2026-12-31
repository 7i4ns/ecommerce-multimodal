# 电商多模态 AI 项目

## 一、项目概述

本项目面向电商场景，围绕商品内容生成、多模态检索及
服饰细粒度理解三个核心业务方向，开展相关算法研究与工程实现。

通过图像、文本等多模态信息的理解、特征提取与联合表征，
探索人工智能技术在电商商品内容生产、信息检索及属性理解中的应用。

### 1.1 核心业务方向

| 业务模块 | 主要研究内容 |
| --- | --- |
| 商品文案生成（Product Content Generation） | 基于商品图像、属性及文本信息，探索商品标题、描述及营销文案的自动生成 |
| 商品多模态检索（Multimodal Retrieval） | 探索图像与文本的联合表征、相似度计算及跨模态商品检索 |
| 服饰细粒度理解（Fine-grained Understanding） | 探索服饰区域分割、细粒度属性识别及结构化商品信息提取 |

主要技术研究方向：

- 多模态特征提取与向量表征（Embedding）
- 向量索引构建与相似度检索
- 商品属性识别与细粒度视觉理解
- 商品文本生成与生成质量评估
- 检索效果评估与性能优化
- 千问大模型及其他多模态模型的应用探索

具体功能范围、模型选型和评价指标以项目技术方案及评审结果为准。

### 1.2 当前项目状态

目前处于基础工程初始化与开发环境验证阶段。

已完成基础项目结构、依赖管理、路径配置、代码质量检查及
持续集成流程的搭建。数据处理、模型接入、检索算法与评测
模块将在后续开发阶段逐步实现。

## 二、开发环境

| 技术或工具 | 主要用途 |
| --- | --- |
| Python 3.10 | 项目主要开发语言 |
| Conda | 虚拟环境与 Python 版本管理 |
| PyTorch | 深度学习与模型推理 |
| Transformers | 预训练模型加载与应用 |
| FAISS | 向量索引与相似度检索 |
| VS Code | 代码开发与调试 |
| pytest | 自动化测试 |
| Git / GitHub | 版本控制与团队协作 |
| GitHub Actions | 持续集成与自动化检查 |

## 三、环境配置与快速开始

### 3.1 获取项目代码

```bash
git clone https://github.com/7i4ns/ecommerce-multimodal.git
cd ecommerce-multimodal
```

根据当前开发任务切换至团队指定的分支。

项目初始化尚未合并时，应使用对应 PR 的开发分支；
初始化完成后，以团队认可的主分支作为后续开发基础。

### 3.2 创建并激活虚拟环境

```bash
conda env create -f environment.yml
conda activate ali_multimodal
```

如果已创建同名环境，则直接激活，无需重复创建。

### 3.3 安装项目依赖

```bash
python -m pip install -r requirements.txt
python -m pip install -r requirements-dev.txt
python -m pip check
```

依赖文件说明：

- `environment.yml`：基础 Conda 环境配置。
- `requirements.txt`：项目运行与算法相关依赖。
- `requirements-dev.txt`：代码检查、格式化与测试依赖。

团队成员应使用统一的依赖版本。若出现平台兼容性问题，
应记录问题并与团队确认后再修改公共依赖配置。

### 3.4 配置 VS Code

1. 使用 VS Code 打开项目根目录。
2. 安装 `.vscode/extensions.json` 中的推荐扩展。
3. 打开命令面板，选择 `Python: Select Interpreter`。
4. 选择 `ali_multimodal` 对应的 Python 解释器。

项目已提供统一的代码格式化、导入排序及 pytest 测试配置。

### 3.5 验证开发环境

```bash
python --version
python -m pip check
python -m pytest -v
```

上述测试用于验证基础开发环境、Python 包导入及项目路径配置。

模型推理能力、GPU 加速、跨平台兼容性及检索性能
需要通过独立实验进一步验证。

## 四、项目目录结构

```text
ecommerce-multimodal/
├── .github/
│   └── workflows/
│       └── ci.yml              # 持续集成配置
├── .vscode/                    # IDE 开发配置
├── configs/                    # 模型与实验配置（预留）
├── docs/                       # 项目技术文档
│   └── development_guide.md    # 开发环境与协作指南
├── scripts/                    # 工程脚本（预留）
├── src/
│   └── ecommerce_ai/
│       ├── api/                # API 接口层（预留）
│       ├── service/            # 业务与算法服务层（预留）
│       ├── dao/                # 数据访问层（预留）
│       ├── models/             # 模型相关模块（预留）
│       ├── common/             # 公共工具、常量与异常
│       └── config.py           # 基础配置与路径管理
├── tests/
│   ├── unit/                   # 单元测试
│   └── integration/            # 集成测试（预留）
├── .env.example                # 环境变量配置示例
├── .flake8                     # Flake8 检查配置
├── .gitignore                  # Git 文件忽略规则
├── environment.yml             # Conda 环境配置
├── requirements.txt            # 项目运行依赖
├── requirements-dev.txt        # 项目开发依赖
├── pyproject.toml              # 工具与测试配置
└── README.md                   # 项目说明文档
```

目录结构将根据后续技术方案及模块开发进度逐步完善。

## 五、数据管理与路径规范

### 5.1 本地数据目录

```text
data/
├── raw/                        # 原始数据
│   ├── ecommerce/              # 电商数据集
│   ├── deepfashion/            # DeepFashion 数据集
│   └── fashion_ai/             # FashionAI 数据集
├── interim/                    # 中间处理数据
└── processed/                  # 标准化处理后的数据
```

数据集的实际获取方式、样本规模、标注质量及使用授权
以项目数据方案和确认结果为准。

上述目录为本地数据存储约定，不随 Git 仓库分发。

### 5.2 路径管理

项目通过以下模块统一管理资源路径：

`src/ecommerce_ai/config.py`

开发过程中应遵循以下原则：

- 使用 `pathlib` 进行路径处理。
- 不在代码中硬编码个人设备的绝对路径。
- 默认使用项目根目录下的 `data/` 作为数据根目录。
- 如需自定义数据位置，可在运行前设置环境变量
  `ECOMMERCE_DATA_DIR`。

`.env.example` 仅作为环境变量配置示例，
当前项目不具备自动读取 `.env` 文件的功能。

### 5.3 数据安全

禁止将以下内容提交至 Git 仓库：

- 未经授权的原始数据及标注数据。
- 内部业务数据、技术资料和敏感信息。
- API Key、访问令牌及其他身份凭据。
- 模型权重、训练检查点及大型实验产物。

相关本地目录及常见文件类型已配置 Git 忽略规则。
提交代码前仍需人工检查，避免敏感文件被误提交。

## 六、代码规范

| 检查工具 | 主要职责 |
| --- | --- |
| Black | Python 代码格式化 |
| isort | Import 导入排序 |
| Flake8 | 代码风格检查 |
| mypy | 静态类型检查 |
| Pylint | 代码质量检查 |
| pytest | 自动化测试 |

团队开发约定：

- 项目说明、设计文档及必要的代码注释优先使用中文。
- 文件名、变量名、函数名、类名及配置字段使用英文。
- Black 格式化目标行长度为 88 字符。
- 公共接口应添加必要的类型注解。
- 函数和类推荐使用 Google 风格文档字符串。
- 新增功能应根据实际情况补充相应的自动化测试。

## 七、版本控制与团队协作

项目使用 Git 进行版本控制，并通过 Pull Request（PR）
完成代码审查与分支合并。

基本协作流程：

1. 同步团队认可的基础分支。
2. 为独立开发任务创建功能分支。
3. 完成代码开发、文档更新及本地测试。
4. 提交代码并推送至远程仓库。
5. 创建 PR，说明修改内容和验证结果。
6. 完成代码审查后合并至目标分支。

提交信息遵循 Conventional Commits 规范，
提交类型使用英文，具体描述可使用中文。

示例：

```text
feat: 新增商品特征提取模块
fix: 修复数据集路径解析问题
docs: 更新开发环境配置说明
test: 补充检索模块单元测试
refactor: 重构公共工具模块
```

## 八、持续集成

GitHub Actions 工作流配置位于：

`.github/workflows/ci.yml`

当前工作流包含以下检查：

- Black 格式检查
- isort 导入排序检查
- Flake8 代码风格检查
- mypy 静态类型检查
- Pylint 代码质量检查
- pytest 自动化测试

实际检查结果以对应提交的 GitHub Actions 执行记录为准。

## 九、相关文档

- [开发环境与协作指南](docs/development_guide.md)

其他需求分析、技术设计、实验报告及数据规范将在
确认内容及适用的共享权限后逐步完善。

## 十、后续开发方向

后续将根据项目技术方案，逐步推进以下工作：

1. 数据获取、授权确认与数据质量分析。
2. 数据清洗、预处理及标注规范设计。
3. 多模态模型选型与基础验证。
4. 商品特征提取与向量表征。
5. 向量索引及检索算法实现。
6. 检索效果评估与性能优化。
7. 模块集成、测试及技术文档完善。

具体任务及实施顺序以团队评审结果为准。
