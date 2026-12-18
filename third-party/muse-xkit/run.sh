#!/usr/bin/env bash
# muse-xkit 安全配置 wrapper（Brian 2026-12-18 批准安装时定的配置）
# 关掉：Tor 自动探测/重试、DDG 腿（经 Tor）、Startpage 腿（经 Tor+解 PoW）、
# SearXNG bash 自启、Nitter 动态主机名单拉取。
# 只留 FxEmbed + 内置 Nitter 实例 + Tavily/You/Exa 免 Key 搜索的普通 HTTPS 抓取。
# 用法：~/workspace/custom-skills/muse-xkit/run.sh <命令> [参数...]
# 例：  ~/workspace/custom-skills/muse-xkit/run.sh status
#       ~/workspace/custom-skills/muse-xkit/run.sh read https://x.com/.../status/...
#       ~/workspace/custom-skills/muse-xkit/run.sh search "关键词" --count 10
set -euo pipefail
DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
export XKIT_TOR_AUTOPROBE=0
export XKIT_DDG=0
export XKIT_STARTPAGE=0
export XKIT_SEARXNG_AUTOSTART=0
export XKIT_NITTER_REFRESH=0
exec python3 "$DIR/scripts/xkit.py" "$@"
