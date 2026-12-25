# GPT-SoVITS 语音流程

用 [GPT-SoVITS](https://github.com/RVC-Boss/GPT-SoVITS) 给 Live2D 角色配音。参考音频必须是你自己录制、或你有权使用的录音。官方干员语音不能放进本仓库，也不能用来克隆特定干员的声音。

## 目录

| 路径 | 用途 |
| --- | --- |
| [`reference/`](reference/README.md) | 放置用户提供的参考音频。仓库里保持为空。 |
| [`scripts/`](scripts/README.md) | 原创中文短台词，可直接用于合成。 |
| [`output/`](output/README.md) | 本地生成的音频。不要提交到 git。 |
| [`check_reference.py`](check_reference.py) | 检查参考音频是否已放入 `reference/`。 |

## 环境

GPT-SoVITS 建议使用带 NVIDIA GPU 的机器。CPU 可以跑，但会很慢。

1. 安装 Python 3.10 或 3.11、`ffmpeg`，以及与本机匹配的 PyTorch。
2. 在仓库外单独克隆 GPT-SoVITS，不要把模型和权重提交进本仓库：

```bash
git clone https://github.com/RVC-Boss/GPT-SoVITS.git
cd GPT-SoVITS
pip install -r requirements.txt
```

3. 按 GPT-SoVITS 官方说明下载预训练模型，放到它自己的目录里。

## 准备参考音频

1. 录一段干净的中文语音，大约 5 到 15 秒，单人、少噪声、少混响。
2. 把文件放到 `voice/reference/`，例如 `voice/reference/my-voice.wav`。
3. 运行检查：

```bash
python3 voice/check_reference.py
```

没有参考音频时，检查脚本会退出并提示需要用户提供录音。此时不要用任何下载来的游戏语音代替。

## 合成

参考音频就绪后，在 GPT-SoVITS 的 WebUI 或推理脚本里：

1. 选择 `voice/reference/` 中的参考音频。
2. 把 `voice/scripts/` 里的一句原创台词作为合成文本。
3. 把生成结果保存到 `voice/output/`。

台词是为本仓库角色写的原创短句，不要改成官方干员的版权台词。

## 本仓库当前状态

参考音频目录是空的。在用户放入有权使用的录音之前，不会生成克隆语音。
