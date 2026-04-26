# ow-assets

OW (Orbert Works) WebApp 共通ブランディング素材リポジトリ

## 用途

OW全12 WebApp + 1スプシのファビコン・ロゴ素材を統一管理。jsDelivr CDN経由で各 GAS WebApp から `setFaviconUrl()` で参照される。

## カテゴリ別 4色ファビコン

| カテゴリ | 主色 | アクセント | アイコン |
|---|---|---|---|
| **Executive** (経営層) | `#212121` (ow-dark) | `#FFAB40` (ow-gold) | 王冠 |
| **Operations** (現場) | `#FFAB40` (ow-gold) | `#212121` | 漏斗 |
| **Master** (参照系) | `#D98A1E` (ow-gold-deep) | `#F5E6B8` | DBシリンダ |
| **Dev** (監視系) | `#6E6E6E` (ow-gray-600) | `#FFAB40` | コードブラケット |

## ファイル一覧

各カテゴリにつき SVG (元) + 3サイズPNG (16/32/192) を提供:

```
favicon-executive.svg / .png / -16.png / -192.png
favicon-ops.svg / .png / -16.png / -192.png
favicon-master.svg / .png / -16.png / -192.png
favicon-dev.svg / .png / -16.png / -192.png
```

## CDN URL

```
https://cdn.jsdelivr.net/gh/orbert-works/ow-assets@main/favicon-<category>.png
```

例:
- Executive: `https://cdn.jsdelivr.net/gh/orbert-works/ow-assets@main/favicon-executive.png`
- Ops: `https://cdn.jsdelivr.net/gh/orbert-works/ow-assets@main/favicon-ops.png`
- Master: `https://cdn.jsdelivr.net/gh/orbert-works/ow-assets@main/favicon-master.png`
- Dev: `https://cdn.jsdelivr.net/gh/orbert-works/ow-assets@main/favicon-dev.png`

## バージョン管理

ファビコン更新時:
1. SVG編集
2. `python generate_pngs.py` で PNG再生成
3. git commit + push
4. jsDelivr CDN は `@main` 指定で常に最新を配信
5. ブラウザキャッシュをクリアしたい場合は git tag (例: `v20260426`) を打って `@v20260426` で参照

## 関連

- OW WebApp一覧: `business/hubspot/ow-gas-projects/_docs/WEBAPP_REGISTRY.md`
- OW共通テンプレ: `business/hubspot/ow-gas-projects/_templates/`
- OWブランド方針: memory `feedback_ow_branding.md`

## ライセンス

OW社内利用。商標・ブランドは OW (Orbert Works) に帰属。
