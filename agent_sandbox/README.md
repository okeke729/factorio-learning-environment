# Factorio Agent Sandbox

AI工場観察キット。FLE 0.4.8 の Inspect open-play を利用する。

## Setup (Linux / macOS / WSL2)

Docker を起動し、Python 3.10+ と uv を用意する。

```bash
git clone https://github.com/okeke729/factorio-learning-environment.git
cd factorio-learning-environment
uv sync --extra eval
uv run fle sandbox build
```

利用するモデルのAPIキーをシェルの環境変数（OPENAI_API_KEY / ANTHROPIC_API_KEY）で設定する。キーをコミットしない。

## Play

```bash
uv run python agent_sandbox/play.py --model openai/gpt-4o-mini
```

任意の Inspect 対応モデルIDを指定可能。長時間実験は `--steps 500 --minutes 120`、画像観察をモデルに与えるには `--vision` を追加する。

## Observe

```bash
uv run inspect view --log-dir .fle/playground --port 8000
```

http://localhost:8000 で軌跡・モデル出力・スコアを確認。ライブゲーム映像ではない。

## Limits

デフォルト50ステップ、20分、1サンプル、1エポック。Ctrl+C で停止。時間・ステップ制限は金額上限ではないため、API側でも利用制限を設定すること。停止後に残存Dockerコンテナを確認する。各実験は新規の評価環境で、セーブ継続は未実装。

## Roadmap

- [x] Single-agent autonomous open play launcher
- [x] Inspect trajectory viewer instructions
- [ ] Local smoke test with Docker and model credentials
- [ ] MCP / Claude Code interactive mode
- [ ] Save/resume and live factory spectator
- [ ] Multi-agent factory departments and model tournament
- [ ] Monetary budget guard and launch-specific objective

現段階ではロケット打ち上げ専用の評価ではなく、上流の open-play production task を使用する。実機動作未検証。
