# ai-video-replica (third-party backup)

Third-party skill, not original work, not for sale. Backup for restoring Brian's Muse setup after a reset.

- Upstream: https://github.com/hiwise/qm-muse-skill (skills/ai-video-replica)
- Author: hiwise
- License: MIT (see LICENSE in this folder)
- Pinned commit: 3544c4f
- Contents: SKILL.md only (pure workflow spec, no scripts). The upstream repo's volcengine-doubao skill (paid API) was intentionally NOT installed or backed up.

## Restore

```bash
mkdir -p ~/workspace/custom-skills/ai-video-replica
cp SKILL.md ~/workspace/custom-skills/ai-video-replica/
```

Needs the agent's own video generation tool plus ffmpeg/ffprobe. Pairs with rea-video (breakdown) in ../rea-video/.
