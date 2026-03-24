# Claude Code カスタムサブエージェント デモ

Claude Code のカスタムサブエージェント機能を簡易的に検証するためのデモプロジェクトです。

## カスタムサブエージェントとは

Claude Code では `.claude/agents/` ディレクトリに Markdown ファイルを配置することで、特定のタスクに特化したサブエージェントを定義できます。各サブエージェントは独自のコンテキストウィンドウで動作し、以下をカスタマイズできます:

- **システムプロンプト**: タスクに特化した指示
- **ツール制限**: 利用可能なツールの制御（読み取り専用、Bash許可など）
- **モデル指定**: `haiku` / `sonnet` / `opus` から選択
- **永続メモリ**: 会話をまたいだ知見の蓄積（`user` / `project` / `local`）

## このデモに含まれるサブエージェント

| エージェント | 用途 | モデル | ツール |
|---|---|---|---|
| `code-improvement-scanner` | コードの可読性・パフォーマンス改善提案 | haiku | Read, Glob, Grep, Write, Edit, Web |
| `test-runner` | テスト実行と結果分析 | haiku | Bash, Read, Glob, Grep |
| `doc-generator` | docstring・型ヒントの生成 | haiku | Read, Write, Edit, Glob, Grep |

## セットアップ

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## デモの試し方

Claude Code でこのプロジェクトを開き、以下のプロンプトを試してください。

### 1. コード改善（自動委譲）

```
src/sample_app.py のコードを改善してほしい
```

`code-improvement-scanner` に自動委譲され、可読性・パフォーマンスの改善点がレポートされます。

### 2. テスト実行（自動委譲）

```
テストを実行して結果を報告して
```

`test-runner` に自動委譲され、pytest の実行結果が分析・報告されます。

### 3. ドキュメント生成（自動委譲）

```
src/sample_app.py のドキュメントを生成して
```

`doc-generator` に自動委譲され、docstring と型ヒントが追加されます。

### 4. 明示的な呼び出し（@メンション）

```
@agent-code-improvement-scanner src/sample_app.py の find_duplicates 関数を見て
```

### 5. エージェントメモリの確認

サブエージェント実行後、`.claude/agent-memory/` ディレクトリにメモリファイルが作成されます。次回の会話でサブエージェントが過去の知見を活用できるか確認してください。

## サブエージェント定義ファイルの構造

```markdown
---
name: agent-name
description: "エージェントの説明（Claudeが自動委譲の判断に使用）"
tools: Read, Glob, Grep          # 利用可能なツール
model: haiku                     # 使用モデル
memory: project                  # メモリスコープ
---

ここにシステムプロンプトを記述します。
このプロンプトがサブエージェントの振る舞いを定義します。
```

### 主要な frontmatter フィールド

| フィールド | 必須 | 説明 |
|---|---|---|
| `name` | Yes | 一意な識別子（小文字とハイフン） |
| `description` | Yes | 自動委譲の判断に使われる説明 |
| `tools` | No | 利用可能なツール（省略時は全ツール継承） |
| `disallowedTools` | No | 拒否するツール |
| `model` | No | `haiku` / `sonnet` / `opus` / `inherit`（デフォルト: `inherit`） |
| `memory` | No | `user` / `project` / `local` |
| `maxTurns` | No | 最大ターン数 |
| `permissionMode` | No | `default` / `acceptEdits` / `dontAsk` / `bypassPermissions` / `plan` |
| `hooks` | No | ライフサイクルフック |
| `background` | No | `true` でバックグラウンド実行 |
| `isolation` | No | `worktree` で git worktree で隔離実行 |

## プロジェクト構成

```
.
├── README.md
├── CLAUDE.md
├── .gitignore
├── requirements.txt
├── src/
│   └── sample_app.py            # デモ用サンプルコード（改善余地あり）
├── tests/
│   └── test_sample_app.py       # テスト（23件）
└── .claude/
    ├── agents/                  # カスタムサブエージェント定義
    │   ├── code-improvement-scanner.md
    │   ├── test-runner.md
    │   └── doc-generator.md
    └── agent-memory/            # エージェントメモリ（自動生成）
```
