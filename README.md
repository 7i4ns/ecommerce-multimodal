# 电商多模态 AI 项目

本项目面向电商场景，重点探索**商品多模态检索**（文字、图片等信息的联合检索）及**服饰细粒度理解**；商品内容生成和千问大模型相关应用将根据后续需求逐步设计与接入。

> **当前进度**：已搭建 Python 开发环境、基础代码目录、质量检查和 CI 流程。检索模型、索引构建、数据处理及评测流程仍在后续开发阶段；此仓库当前不是可直接部署的完整产品。

## 一、开发环境

- Python 3.10，Conda 管理虚拟环境
- PyTorch、Transformers、FAISS 等算法依赖
- VS Code（提供推荐扩展与 Python 开发配置）
- Black、isort、Flake8、mypy、Pylint、pytest（代码质量与测试）
- GitHub Actions（持续集成）

### 1. 获取代码

```bash
git clone https://github.com/7i4ns/ecommerce-multimodal.git
cd ecommerce-multimodal
```

**协作提醒**：项目初始化的内容目前位于 `feature/project-setup` 分支，尚未合并到 `main`。如需查看或使用这一版环境，请执行：

```bash
git switch feature/project-setup
```

### 2. 创建并激活环境

```bash
conda env create -f environment.yml
conda activate ali_multimodal
```

已创建过同名环境的同学，不需要重复创建，可直接运行 `conda activate ali_multimodal`。

### 3. 安装依赖

```bash
python -m pip install -r requirements.txt
python -m pip install -r requirements-dev.txt
python -m pip check
```

`requirements.txt` 用于运行时依赖；`requirements-dev.txt` 用于格式化、静态检查和测试。建议使用 Python 3.10，按文件中的版本安装，遇到平台兼容问题先记录并与协作者确认，不随意改动公共依赖版本。

### 4. 配置 VS Code

用 VS Code 打开项目根目录，按提示安装 `.vscode/extensions.json` 中的推荐扩展，然后通过 **Python: Select Interpreter** 选择 Conda 环境 `ali_multimodal`。

项目已配置保存时格式化、导入排序，以及 pytest 测试发现等功能。

### 5. 验证环境

```bash
python --version
python -m pip check
python -m pytest -v
```

如果测试通过，说明基本环境、包导入和项目路径配置符合当前测试要求；这不代表全部模型功能或跨平台 GPU 加速已经验证。

## 二、项目目录

```text
ecommerce-multimodal/
├── src/ecommerce_ai/             # 核心 Python 包
│   ├── api/                      # API 接口层（预留）
│   ├── service/                  # 业务与算法服务层（预留）
│   ├── dao/                      # 数据访问层（预留）
│   ├── models/                   # 模型相关代码（预留）
│   ├── common/                   # 公共工具、常量及异常
│   └── config.py                 # 项目路径与基础配置
├── tests/                        # 自动化测试
├── scripts/                      # 实用脚本（待补充）
├── configs/                      # 实验和模型配置（待补充）
├── docs/                         # 中文项目文档
├── .github/workflows/ci.yml      # GitHub Actions 持续集成
├── .vscode/                      # VS Code 开发配置
├── .env.example                  # 可选环境变量说明
├── environment.yml               # Conda 环境
├── requirements.txt              # 运行依赖
├── requirements-dev.txt          # 开发依赖
└── pyproject.toml                # 工具与测试配置
```

## 三、数据集与路径管理

目前规划使用的数据集目录如下，数据需在**确认授权和获取方式**后由项目成员放入本地，不通过 Git 上传：

```text
data/
├── raw/
│   ├── ecommerce/
│   ├── deepfashion/
│   └── fashion_ai/
├── interim/
└── processed/
```

项目使用 `src/ecommerce_ai/config.py` 集中管理路径，不要在代码中写死个人电脑的绝对路径。默认数据根目录为项目根目录下的 `data/`；如需调整，可在启动程序前设置环境变量 `ECOMMERCE_DATA_DIR`。

**注意**：`.env.example` 仅为配置示例；当前代码不会自动读取 `.env` 文件。数据、模型权重、实验产物、密钥等已由 `.gitignore` 排除，勿提交仓库。

## 四、代码规范与团队协作

- **文档与面向团队的说明优先使用中文**，保留技术术语和标准工具名称。
- Python 包名、变量、函数、配置字段及命令仍采用英文，避免破坏兼容性。
- Python 代码使用 Black（每行最多 88 字符）和 isort；公共接口添加类型注解，推荐 Google 风格文档字符串。
- 每项开发任务使用独立分支，提交前运行质量检查及 pytest。
- 通过 Pull Request（PR）提交修改，经过代码审查后再合并到 `main`。

完整命令、路径说明、常见问题及协作流程见：[开发环境与协作指南](docs/development_guide.md)。

## 五、当前状态与后续工作

当前仓库主要完成**开发环境与基础工程初始化**。后续依照技术方案逐步完善数据获取与校验、特征提取、多模态索引、检索服务及离线评测；具体模型和指标以评审后的方案为准。
