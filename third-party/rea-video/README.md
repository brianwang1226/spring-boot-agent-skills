# rea-video (third-party backup)

Third-party skill, not original work, not for sale. Backup for restoring Brian's Muse setup after a reset.

- Upstream: https://github.com/JuneYaooo/rea-video
- Author: JuneYaooo
- License: Apache-2.0 (see LICENSE in this folder and in the zip)
- Pinned commit: f306951
- Contents: `rea-video-backup.zip` = SKILL.md + references/ + rea_video/ package + pyproject.toml + LICENSE/NOTICE/README + scripts/install_skill.sh + run.sh + INSTALL-NOTE.md (docs/ examples and .venv excluded)

## Restore

```bash
mkdir -p ~/workspace/custom-skills/rea-video
cd ~/workspace/custom-skills/rea-video
unzip /path/to/rea-video-backup.zip
python3 -m venv .venv
.venv/bin/pip install ".[ocr]"
.venv/bin/pip uninstall -y opencv-python
.venv/bin/pip install --force-reinstall --no-deps "opencv-python-headless>=4.8,<5"
./run.sh --help
```

Needs ffmpeg and Python >= 3.10. First decompose downloads stem/face models (~216 MB) to `~/.cache/rea-video/models`. VLM is optional; Brian's setup does not configure a VLM key (agent reviews frames itself).
