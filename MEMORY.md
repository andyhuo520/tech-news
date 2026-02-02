# MEMORY.md

_Updated: 2026-02-02_

## User Preferences
- **Name**: 神佬
- **Timezone**: Asia/Shanghai
- **UI Preferences**: Does NOT want Markdown symbols (*, #) in messages; prefers plain text formatting
- **Communication**: Direct, no corporate speak; appreciates concise communication

## Key Configurations

### Claude Code + PipeLLM
- PipeLLM API Key: `pipe-b2bac76fb059d149917a928b1e033f7fc493114e2ea70a9fbf96293a79bf6079`
- Config location: `~/.claude/settings.json`
- Models configured: Haiku, Sonnet, Opus via PipeLLM

### Feishu Plugin
- **Plugin Source**: github.com/m1heng/clawdbot-feishu
- **Render Mode**: Set to `"card"` for Markdown card rendering
- Config file: `~/.openclaw/openclaw.json`
- Feishu app credentials configured
- User prefers card rendering for better formatting

### OpenClaw Browser
- Browser profile: `openclaw` (managed Chrome)
- CDP port: 18800
- Sometimes unstable, may need `openclaw gateway restart`

## Things to Remember
- OpenClaw skills ≠ Claude Code skills - different systems
- Claude Code Skills are for programming/development
- OpenClaw Skills are for daily automation tools
- Feishu supports Markdown cards via `renderMode: "card"` configuration
- Browser automation requires Chrome, not Safari

## Today's Learnings
- Feishu plugin can render Markdown cards when `renderMode` is set to "card"
- User prefers plain text over Markdown symbols in messages
- Claude Code can be configured to use PipeLLM for Claude API access
- Airfare queries need JavaScript rendering, direct web_fetch doesn't work
