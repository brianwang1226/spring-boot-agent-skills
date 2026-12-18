# muse-xkit（第三方附赠技能，备份用）

> 这不是本仓作者的原创技能。原作者 **Jonnyhlkw**，MIT 许可证（见同目录 `LICENSE`），原仓：https://github.com/Jonnyhlkw/muse-xkit
> 这里打包一份是为了 Muse 重置后一键装回，不出售。更新请优先去原仓拉最新版。

免登录读 X：不用 API Key、不用 Cookie，读帖子、评论、账号主页、关键词搜索、趋势榜。Python 3 标准库 + curl，无第三方依赖。

## 恢复安装（Muse 重置后）

```bash
# 方式一：从原仓装最新版（推荐）
git clone https://github.com/Jonnyhlkw/muse-xkit.git ~/workspace/custom-skills/muse-xkit

# 方式二：用本目录这份备份
cp -r third-party/muse-xkit ~/workspace/custom-skills/muse-xkit
```

装好后把本目录的 `run.sh` 和 `SKILL.md`（含安全配置说明）一并放进 `~/workspace/custom-skills/muse-xkit/`，然后：

```bash
chmod +x ~/workspace/custom-skills/muse-xkit/run.sh
~/workspace/custom-skills/muse-xkit/run.sh status
```

## 安全配置（必读）

不要直接跑 `python3 scripts/xkit.py`，统一用 `run.sh` wrapper 调用。它注入：

```bash
XKIT_TOR_AUTOPROBE=0 XKIT_DDG=0 XKIT_STARTPAGE=0 XKIT_SEARXNG_AUTOSTART=0 XKIT_NITTER_REFRESH=0
```

关掉 Tor 换电路、DuckDuckGo/Startpage 腿（经 Tor、解人机验证）、SearXNG bash 自启、Nitter 动态主机名单拉取，只留 FxEmbed + 内置 Nitter 实例 + Tavily/You/Exa 免 Key 搜索的普通 HTTPS 抓取。

- 不要设 `XKIT_WEIR_CMD` / `XKIT_SYNDICATION_CMD` / `XKIT_KEENABLE` / `XKIT_AIMLAPI_API_KEY`。
- Grok 腿无开关：本机无 grok CLI 时自动跳过；若装了 grok CLI 并登录，search 全空时会静默花订阅额度，需把 `scripts/xkit.py` 约 4134 行 `if grok_authed():` 改为 `if False:`。

## 用法

```bash
~/workspace/custom-skills/muse-xkit/run.sh read https://x.com/<user>/status/<id>
~/workspace/custom-skills/muse-xkit/run.sh comments <url> --count 20
~/workspace/custom-skills/muse-xkit/run.sh search "关键词" --count 10
~/workspace/custom-skills/muse-xkit/run.sh scrape <handle> --count 20
~/workspace/custom-skills/muse-xkit/run.sh trends
```

完整命令见 `SKILL.md`，上游说明见 `UPSTREAM-README.md`。
