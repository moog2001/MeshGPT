# MeshGPT Project Workflow & Pipeline Memory

## 1. Repository & Git Setup
- **Local workspace:** `c:\works\projects\MeshGPT` (Windows, PowerShell 5.1)
- **Fork (`origin`):** `https://github.com/moog2001/MeshGPT.git`
- **Upstream:** `https://github.com/audi/MeshGPT.git`
- **Workflow:** Edit code/configs locally → `git push` to `origin/main` → pull into `/content/MeshGPT` on Colab.
- *Note:* `gh` CLI uses Windows Credential Manager keyring, which is not readable from sandboxed agent shells; run `gh` commands in the user's local PowerShell if needed.

## 2. Google Colab CLI (`google-colab-cli`)
The `colab` CLI is installed and authenticated, and **works directly from agent shell commands**.
- List active runtimes: `colab sessions`
- Provision a GPU runtime: `colab new -s meshgpt --gpu T4` (or `L4`, `A100`)
- Mount Google Drive: `colab drivemount -s meshgpt`
- Run code/scripts remotely: `colab exec -s meshgpt -f <script.py>` (or inline Python)
- Transfer files: `colab upload -s meshgpt <local> <remote>` / `colab download -s meshgpt <remote> <local>`
- Stop runtime when finished: `colab stop -s meshgpt`

## 3. Persistence & Checkpoints (Google Drive)
- Colab's `/content` disk is **ephemeral** and wiped on disconnect.
- **Persistent storage:** `/content/drive/MyDrive/MeshGPT/runs`
- `trainer/__init__.py` writes all checkpoints and TensorBoard logs to `runs/<experiment>/checkpoints`.
- Always symlink `/content/MeshGPT/runs` → `/content/drive/MyDrive/MeshGPT/runs` on every new runtime so checkpoints survive disconnects automatically:
  ```bash
  mkdir -p /content/drive/MyDrive/MeshGPT/runs
  rm -rf /content/MeshGPT/runs && ln -s /content/drive/MyDrive/MeshGPT/runs /content/MeshGPT/runs
  ```
- Resume from a saved checkpoint by setting `resume=runs/<experiment>/checkpoints/<file>.ckpt` in Hydra overrides or `config/meshgpt.yaml`.

## 4. Python Environments & Dependencies
- **Local (Windows):** Managed with `uv` in `.venv` (Python 3.12). `typings/google/colab.pyi` provides type stubs so Pylance/Pyright resolves `google.colab` locally.
- **Colab (Python 3.13):** **Do not** install `requirements.txt` directly—its 2023 pins (`lightning @ git+...`, `numpy==1.24.4`, `scipy==1.10.1`, etc.) fail to build on Python 3.13 (`pkg_resources`/`distutils` removed).
- Instead, keep Colab's preinstalled GPU stack (`torch`, `numpy`, `scipy`, `matplotlib`, `scikit-learn`, `scikit-image`, `Pillow`, `tqdm`, `transformers`) and install the remaining MeshGPT dependencies unpinned via `uv`:
  ```bash
  uv pip install --system -q torch_geometric torchmetrics lightning "git+https://github.com/katsura-jp/pytorch-cosine-annealing-with-warmup@12d03c07553aedd3d9e9155e2b3e31ce8c64081a" easydict einops einops-exts hydra-core omegaconf imageio imageio-ffmpeg moviepy pymeshlab trimesh vector-quantize-pytorch wandb randomname
  ```
- Interactive notebook bootstrap is maintained in `test.ipynb` (Cell 1).
