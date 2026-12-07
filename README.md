# ai-dev-harness（Antigravity 用プロジェクトテンプレート）

『ハーネス＆ループで自走するAI駆動開発』（技術評論社、2026年）のサンプルコードリポジトリ（[`cc-project-template`](https://github.com/noriyukitakei/cc-project-template)）を、**Google Antigravity** から利用できるようにカスタマイズしたテンプレートです。  
要件定義から基本設計・詳細設計・実装・4観点並列コードレビュー・V字モデルテスト（仕様書作成〜テストコード自動生成・実行・差し戻しループ）までを一貫して進められます。

> 元の Claude Code 版テンプレートは `main` ブランチに残っています。  
> 本リポジトリは書籍サンプルのカスタマイズ版であり、Google または Anthropic の公式プロジェクトではありません。

## 書籍情報（ベーステンプレート）

| 項目 | 内容 |
|---|---|
| 書名 | 『ハーネス＆ループで自走するAI駆動開発』 |
| ISBN | 978-4-297-16043-2 |
| 出版社 | 技術評論社 |
| 書籍ページ | <https://gihyo.jp/book/2026/978-4-297-16043-2> |

## 前提条件

- **Google Antigravity**（Antigravity App / Antigravity IDE / Antigravity CLI `agy`）
- **Python 3** および **`ruff`** … Python ファイル編集後の自動 Lint フック（`ruff-check`）を有効に使う場合（未導入でもフックは編集を阻害せずスキップします）
- **Node.js（`npx`）** … Playwright MCP サーバー（`ai-dev-harness_playwright`）を使う場合
- **Docker** … `.devcontainer/` の隔離コンテナを使う場合（Antigravity 本体の Terminal Sandbox でも隔離実行可能です）

## クイックスタート

1. 本ディレクトリ（リポジトリルート）を **Antigravity のワークスペース**として開きます（CLI の場合はこのディレクトリで `agy` を起動します）。
2. ルートの [`AGENTS.md`](./AGENTS.md) とワークスペースプラグイン [`.agents/plugins/ai-dev-harness/`](./.agents/plugins/ai-dev-harness/) が自動的に検出されます。
   - **Skills & Customizations** 画面で `AI Dev Harness` プラグインが有効になっていることを確認してください。
3. チャットで以下のように依頼して開発を開始します。

```text
プロジェクトを初期化して（initial-project）   … アイデア検討 → 要件定義 → 基本設計 → 詳細設計（最初に一度）
〇〇の機能を追加して（feature）               … 要件照合 → タスクリスト → 実装 → 並列レビュー → テストまで
```

## ディレクトリ構成（Antigravity 対応）

```text
.
├── AGENTS.md                                  # プロジェクト大原則（常時適用ルール）
├── .agents/
│   └── plugins/
│       └── ai-dev-harness/                    # ワークスペースプラグイン（一括管理）
│           ├── plugin.json                    # プラグインマニフェスト
│           ├── mcp_config.json                # Playwright MCP（playwright → ai-dev-harness_playwright）
│           ├── hooks.json                     # PostToolUse（edit_file|write_file）設定
│           ├── hooks/
│           │   └── ruff_check.py              # Python 編集後 ruff 検査フック（OS横断）
│           ├── agents/                        # カスタムサブエージェント（7体）
│           │   ├── reviewer-security.md
│           │   ├── reviewer-correctness.md
│           │   ├── reviewer-performance.md
│           │   ├── reviewer-maintainability.md
│           │   ├── testspec-writer.md
│           │   ├── test-to-code.md
│           │   └── test-runner.md
│           └── skills/                        # スキル（13個＋テンプレート）
│               ├── initial-project/
│               ├── feature/
│               ├── requirements-definition/
│               ├── basic-design/
│               ├── detailed-design/
│               ├── code-review-loop/
│               ├── code-review-conventions/
│               ├── test-loop/
│               ├── unit-testing/
│               ├── integration-testing/
│               ├── system-testing/
│               ├── pytest-conventions/
│               └── playwright-conventions/
├── .devcontainer/                             # 隔離開発コンテナ定義（Python/Node/ruff・FW設定）
├── changes/                                   # 機能別タスクリスト（changes/YYYYMMDD-<機能名>/tasklist.md）
└── docs/
    ├── ideas/                                 # アイデアサマリー
    ├── specs/                                 # 要件定義書・基本設計書・詳細設計書・OpenAPI仕様
    └── tests/                                 # テスト仕様書（unit / integration / system）
```

## Claude Code 版からの主な変更点

| 要素 | Claude Code 版（`main`） | Antigravity 版（本ブランチ） |
|---|---|---|
| プロジェクト大原則 | `CLAUDE.md` | [`AGENTS.md`](./AGENTS.md) |
| カスタマイズ配置 | `.claude/` ＋ `.mcp.json` | ワークスペースプラグイン [`.agents/plugins/ai-dev-harness/`](./.agents/plugins/ai-dev-harness/) に統合 |
| サブエージェント起動 | `Agent` ツール | `invoke_subagent` ツール（7体を `agents/*.md` で定義） |
| ツール権限マッピング | `Read/Edit/Write/Bash/Skill` | `read_file` / `edit_file` / `write_file` / `run_command` / `manage_task`（責務分離を維持） |
| 編集後 Lint フック | `.claude/settings.json` ＋ `ruff-check.sh`（bash / `exit 2`） | `hooks.json`（`edit_file\|write_file`）＋ `hooks/ruff_check.py`（Windows/Linux/macOS 対応・`overwriteResult` でフィードバック） |
| ブラウザ実画面確認 | `.mcp.json` の Playwright MCP | プラグイン内 `mcp_config.json`（`ai-dev-harness_playwright`）＋ Antigravity 組み込み `browser` サブエージェント／証跡スクショ閲覧に対応 |
| 開発コンテナ | Claude Code インストール・Anthropic FW 許可 | Python / `ruff` / Node 環境・Google/Antigravity/PyPI/npm FW 許可へ更新 |

工程の順序や成果物の置き場所の正本は [`AGENTS.md`](./AGENTS.md) です。

## ライセンス

本リポジトリのサンプルコードは [MIT License](./LICENSE) のもとで公開しています。
