# 开发环境与协作指南

本文档供项目成员快速配置开发环境、理解目录结构、运行检查和提交代码。文档使用中文，**代码标识符、依赖包名、配置字段和终端命令保持英文**。

## 1. 开发环境约定

| 项目 | 当前约定 | 说明 |
| --- | --- | --- |
| Python | 3.10 | 与 `environment.yml` 一致 |
| 环境管理 | Conda | 环境名为 `ali_multimodal` |
| 运行依赖 | `requirements.txt` | PyTorch、Transformers、FAISS 等 |
| 开发依赖 | `requirements-dev.txt` | Black、isort、Flake8、mypy、Pylint、pytest |
| 代码位置 | `src/ecommerce_ai/` | 按模块组织，预留接口和服务层 |
| 测试位置 | `tests/` | 单元测试、集成测试 |
| 数据位置 | `data/`（本地） | 不提交原始数据和加工数据 |

**说明**：依赖版本由仓库文件统一管理。不同系统（macOS、Linux、Windows）的 GPU 后端可能不同：Apple Silicon 常用 MPS，NVIDIA GPU 常用 CUDA，均不应被视为默认可用。GitHub Actions 当前在 Linux 上执行基础检查。

## 2. 初次配置

### 2.1 获取当前初始化分支

```bash
git clone https://github.com/7i4ns/ecommerce-multimodal.git
cd ecommerce-multimodal
git switch feature/project-setup
```

当初始化 PR 合并至 `main` 后，新成员可改用 `main`。在 PR 尚未合并前，不要误以为 `main` 已包含完整开发环境。

### 2.2 安装与激活

```bash
conda env create -f environment.yml
conda activate ali_multimodal

python -m pip install -r requirements.txt
python -m pip install -r requirements-dev.txt
python -m pip check
```

如果环境已存在，直接激活即可。需要升级依赖时，应先与团队核对对应的 `requirements` 文件，避免仅修改某个人的本地环境而造成协作差异。

### 2.3 配置 IDE

打开项目根目录，在 VS Code 中：

1. 按推荐安装 Python、Pylance、Black、isort、Flake8、mypy 和 Pylint 等扩展。
2. 选择 Python 解释器为 Conda 环境 `ali_multimodal`。
3. 确认工作区包含 `.vscode/settings.json`，使 `src/` 包路径、格式化和 pytest 发现配置生效。

## 3. 数据目录与配置

项目统一从 `src/ecommerce_ai/config.py` 获取路径，主要常量包括：

| 常量 | 默认位置 | 用途 |
| --- | --- | --- |
| `PROJECT_ROOT` | 仓库根目录 | 基准路径 |
| `DATA_DIR` | `data/` | 所有本地数据 |
| `RAW_DATA_DIR` | `data/raw/` | 未处理数据 |
| `ECOMMERCE_DATA_DIR` | `data/raw/ecommerce/` | 电商数据 |
| `DEEPFASHION_DATA_DIR` | `data/raw/deepfashion/` | DeepFashion 数据 |
| `FASHION_AI_DATA_DIR` | `data/raw/fashion_ai/` | FashionAI 数据 |
| `INTERIM_DATA_DIR` | `data/interim/` | 临时清洗产物 |
| `PROCESSED_DATA_DIR` | `data/processed/` | 处理后的数据 |
| `OUTPUT_DIR` | `outputs/` | 实验输出 |
| `CHECKPOINT_DIR` | `checkpoints/` | 模型检查点 |

可以手动创建这些目录；配置模块**不会自动下载数据，也不会保证目录已经存在**。

当数据存放在别处时，在执行 Python 程序前设置 `ECOMMERCE_DATA_DIR`：

macOS / Linux（当前终端会话）：

```bash
export ECOMMERCE_DATA_DIR=/path/to/dataset-root
```

Windows PowerShell（当前终端会话）：

```powershell
$env:ECOMMERCE_DATA_DIR = "D:\datasets\ecommerce-ai"
```

注意：该环境变量指向**数据总目录**，而不是 `data/raw/ecommerce` 单个数据集；相对路径以仓库根目录为基准。当前不包含自动加载 `.env` 的实现，`.env.example` 只用于解释配置项。

数据集获取前必须确认授权、用途、使用范围及标注真值情况。不要上传未经授权的数据、个人敏感信息或内部材料。原始数据、检查点、实验产物和凭据一律留在本地或合规的内部存储系统。

## 4. 检查和测试

在仓库根目录执行以下命令。

### 4.1 基础环境检查

```bash
python --version
python -m pip check
python -m pytest -v
```

### 4.2 代码质量检查

```bash
python -m black --check src tests
python -m isort --check-only src tests
python -m flake8 src tests
MYPYPATH=src python -m mypy src tests
PYTHONPATH=src python -m pylint src/ecommerce_ai tests
```

上面的环境变量赋值写法适用于 macOS / Linux。PowerShell 下可先运行 `$env:MYPYPATH = "src"` 或 `$env:PYTHONPATH = "src"`，再运行相应 Python 命令。

需要自动格式化时使用：

```bash
python -m black src tests
python -m isort src tests
```

请先检查修改内容，避免格式化无关文件。

### 4.3 GPU 可用性（按需检查）

```bash
python -c "import torch; print('MPS:', torch.backends.mps.is_available()); print('CUDA:', torch.cuda.is_available())"
```

返回 `False` 并不必然表示环境配置失败，可能仅表示当前硬件或驱动不支持该加速后端。基础测试不能代替模型推理、显存、检索性能或跨平台验证。

### 4.4 CI 检查范围

GitHub Actions 工作流位于 `.github/workflows/ci.yml`，当前包含 Black、isort、Flake8、mypy、Pylint 和 pytest。CI 会在配置的分支推送及向 `main` 提交 PR 时触发；实际执行结果以 GitHub Actions 页面为准。

## 5. Git 协作规范

推荐流程：

1. 先同步团队认可的基础分支。
2. 每个任务单独创建分支，如 `feature/data-loader`、`fix/path-config`。
3. 提交信息使用 Conventional Commits 前缀（如 `feat:`、`fix:`、`docs:`、`test:`），后面的描述可使用中文。
4. 提交前先运行质量检查和测试。
5. 推送分支并发起 PR，说明目的、修改范围、验证情况及待确认事项。
6. 经团队审查后合并，禁止未经审查直接推送重要改动到 `main`。

更新本次尚未合并的初始化分支时：

```bash
git switch feature/project-setup
git pull --ff-only origin feature/project-setup
```

**建议 PR 描述模板**：背景 / 本次修改 / 验证结果 / 风险与待确认事项。

## 6. 常见问题

**Q：`pytest` 找不到 `ecommerce_ai`？**  
A：确认当前目录是仓库根目录，使用 `python -m pytest -v`，并检查 `pyproject.toml` 中的 `pythonpath = ["src"]`。

**Q：本地已经有 `ali_multimodal` 环境，创建时报重名？**  
A：先 `conda activate ali_multimodal`。如需要重建，先确认不会影响本地其他项目，再按团队共识处理。

**Q：写了 `.env`，为什么数据路径没变化？**  
A：当前没有自动读取 `.env` 的逻辑；请在运行程序前显式设置 `ECOMMERCE_DATA_DIR`。

**Q：数据目录为空，是否初始化失败？**  
A：不是。数据文件不随 Git 仓库分发，需单独获取、确认授权后放入对应目录。

**Q：CI 通过是否代表检索模型已经可用？**  
A：不是。当前 CI 只覆盖基础工程和测试；后续需要为数据处理、模型推理、索引建立及检索评测添加专门测试。

---

本文档属于工程协作说明，后续随着技术方案、数据授权及团队规范更新而维护。
