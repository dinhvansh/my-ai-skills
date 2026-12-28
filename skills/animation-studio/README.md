# Animation Studio

From a trusted checkout of my-ai-skills, run these commands at the repository root with Git and Python 3.9+. GitHub ZIP downloads omit submodule contents.

```sh
git submodule update --init --depth 1 -- vendor/animation
python skills/animation-studio/install.py --check .agents/skills
python skills/animation-studio/install.py .agents/skills
```

Replace .agents/skills with the destination used by your agent, e.g. ~/.codex/skills, .claude/skills or your Antigravity skills directory. Use a fresh destination if any names collide. Check mode validates source names and conflicts without writing. Restart the agent after installation. The installer copies 24 folders including animation-studio. It does not run upstream scripts or install runtime dependencies. Review each skill before use. Video decoding may need FFmpeg, rea-video needs its CLI, browser checks need Playwright and rendering needs a Node.js project with Three.js and Remotion.

## Pinned sources

| Repository | Selected skills | License |
|---|---|---|
| [mromidev/claude-animated-shorts](https://github.com/mromidev/claude-animated-shorts/tree/e3b817b6afc6cd413466d43f11ba31209e034bbf) | cartoon-3d-short (root) | MIT |
| [CloudAI-X/threejs-skills](https://github.com/CloudAI-X/threejs-skills/tree/9dd1234d3a3bbc23be6d0d46bce63c2962b940c6) | 18 threejs-* folders | MIT |
| [bradautomates/claude-video](https://github.com/bradautomates/claude-video/tree/03ceb42f7fa2c4439aca01752118044baabffb8f) | watch | MIT |
| [JuneYaooo/rea-video](https://github.com/JuneYaooo/rea-video/tree/b851b628e8319adb444c7284b60b9937af54da3a) | rea-video | Apache-2.0 |
| [AustinZ21/cinematic-skills](https://github.com/AustinZ21/cinematic-skills/tree/0e5b3fe575740cd022d9ffdec7b7568684c885a5) | shot-director | MIT |
| [anthropics/skills](https://github.com/anthropics/skills/tree/719bc4d770751e89b8937629f83a2f87bcdef070) | webapp-testing | Apache-2.0 |

The animation template's reference frames are for study only. Keep the upstream notices and use original or authorized media for publication. Submodules include other upstream files. Only the listed skill directories are installed. Update pins deliberately and recheck the selected folders before committing.

## Ví dụ sử dụng

- Phân tích các video trong references theo từng cảnh, ghi mốc thời gian và cách di chuyển camera vào STYLE_BLUEPRINT.md. Nêu rõ phạm vi khung hình đã xem.
- Dựa vào kịch bản và voice.mp3, lập shots.json ở 30 fps cho một phim hoạt hình gốc dài 60 giây. Kiểm tra thời lượng trước khi dựng.
- Dựng bản xem trước dọc bằng Three.js và Remotion. Kiểm tra từng điểm cắt, phụ đề và độ khớp lời thoại trước khi xuất MP4.
