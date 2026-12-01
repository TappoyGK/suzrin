# suzrin

[Suz](https://github.com/TappoyGK/suz)・[Rin](https://github.com/TappoyGK/rin)・[Ken](https://github.com/TappoyGK/ken) で共有する運用文書・GitHub テンプレート・仕様執筆基準・開発規約の正本リポジトリである。

共通の運用ルールを変更するときは、必ずこのリポジトリを先に更新し、`scripts/sync.py` で各リポジトリへ反映する。

## 構成

| ファイル | 役割 | 各リポジトリへの反映方法 |
|---|---|---|
| [CONTRIBUTING.md](CONTRIBUTING.md) | イシューの書き方と更新ルール | `scripts/sync.py` でコピー（Wiki URL を展開） |
| [.github/ISSUE_TEMPLATE.md](.github/ISSUE_TEMPLATE.md) | GitHub イシューテンプレート | `scripts/sync.py` でコピー |
| [.github/PULL_REQUEST_TEMPLATE.md](.github/PULL_REQUEST_TEMPLATE.md) | GitHub PR テンプレート | `scripts/sync.py` でコピー |
| [docs/pr.md](docs/pr.md) | 作業 PR・スタック・レビュー対応の手順 | `scripts/sync.py` でコピー |
| [docs/spec-writing-common.md](docs/spec-writing-common.md) | 仕様の執筆・レビュー基準（Suz / Rin 共通部） | 各リポジトリの `docs/spec-writing.md` から参照・組み込み |
| [docs/development-common.md](docs/development-common.md) | ソースの開発規約（Suz / Rin 共通部） | 各リポジトリの `docs/development.md` から参照・組み込み |
| [scripts/sync.py](scripts/sync.py) | 各リポジトリへの同期・差分検査スクリプト | 手動または CI から実行 |

## 各リポジトリへの同期

```sh
# 同期（コピー）
python3 scripts/sync.py --repo ken ../ken
python3 scripts/sync.py --repo rin ../rin
python3 scripts/sync.py --repo suz ../suz

# 差分検査（正本と一致していなければ終了コード 1）
python3 scripts/sync.py --repo ken --check ../ken
python3 scripts/sync.py --repo rin --check ../rin
python3 scripts/sync.py --repo suz --check ../suz
```

各リポジトリ固有の事項（`docs/releasing.md`、`docs/spec-writing.md` の正本一覧・規則 ID 接頭辞、`docs/development.md` のディレクトリ配置・固有ツールコマンド等）は、それぞれのリポジトリで管理する。

## 共通部の記述方針

`docs/spec-writing-common.md` と `docs/development-common.md` は、特定の言語に固有の語を避けて言語によらない語句で統一する（例：「言語構文」「不正な入力ソース」「設計文書」など）。リポジトリ固有の語・文書名・補足規則は、各リポジトリの `docs/spec-writing.md` / `docs/development.md` 側で読み替え・補足し、Suz・Rin の両方がこの共通部を参照する形に揃える。
