# 渲染《第七张照片》

[返回项目首页](../README.md) · [调整音效](../audio/README.md) · [查看章节](../renderer/chapters.json)

## 环境

以下命令在项目根目录运行。Windows 上建议用 64 位 CPython 3.12。可以在 PowerShell 中这样建立独立环境。

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python render.py --check
python audio/render.py --verify
```

如果不方便在当前终端激活环境，把后续命令开头的 `python` 换成 `.\.venv\Scripts\python.exe` 即可。

- 使用 Skia 在 1920 × 1080 的设计坐标里绘制。少数镜头需要支持 OpenGL 3.3 的显卡和驱动。无显示器的 Linux 主机可尝试设置环境变量 `XMM_GL_BACKEND=egl`。发布前的画面对照在 Windows 上完成。
- 项目带有两套 [Noto 中文字体](../renderer/snapshots/r24m/type/README.md)。少量拉丁字形会优先使用本机字体。不同系统和显卡可能带来细微差异。
- [三维数据](../renderer/lagoon26/blender/)已经导出为网格、投影、动画曲线和光照表。正常渲染不需要安装 Blender。此仓库不含制作时的临时场景和 `.blend` 工作文件。
- 编码使用 `imageio-ffmpeg` 提供的 FFmpeg。编码期间会在输出文件旁创建临时目录，结束后自动清理。整片渲染前请留出数 GB 空间。

## 先看一个镜头

```sh
python render.py --chapters
python render.py --locate 8570
python render.py --frame 8570 --width 1920 --out build/constellation.png
python render.py --movie --start 8476 --stop 8646 --draft --width 960 --jobs 2 --out build/stars.mp4
```

`--locate` 列出这一帧在[渲染时间线](../renderer/shots.json)中的位置和图层脚本。以第 8570 帧为例，起始帧是 8550，下一段从 8580 帧开始。该段按下面的顺序叠加。

1. [ns_scene.py](../renderer/lagoon26/ns_scene.py) 建立星夜场景。
2. [noon10_scene.py](../renderer/lagoon26/noon10_scene.py) 安排这段的动作。
3. [bluecoat178_scene.py](../renderer/lagoon26/bluecoat178_scene.py) 让已经出现的星点沿着小狗的轮廓发亮。
4. [firefly209_pass.py](../renderer/lagoon26/firefly209_pass.py) 处理流星经过时的月光。

每段的 `layers` 自左向右安装。后面的图层可以接管前面某个绘制步骤，所以每段都在独立进程内运行。`--jobs` 控制同时工作的进程数。显存或内存紧张时改为 `--jobs 1`。

## 加入声音

```sh
python audio/render.py --out build/fx.wav
python render.py --movie --start 744 --stop 942 --width 960 --draft --audio build/fx.wav --out build/camera.mp4
```

`--audio` 读取从影片 **第 0 帧** 开始的 48 kHz 立体声混音。每帧对应每声道 800 个采样。导出片段时工具会自动截取同一时间段的音频。省略 `--audio` 可导出静音视频。

如果有自己可使用的本地歌曲，把下面的 `my-song.wav` 换成该文件的路径。不同版本的片头留白可能不同，先试听相机快门与画面的配合。

```sh
python audio/render.py --music "my-song.wav" --out build/mix.wav
python render.py --movie --start 744 --stop 942 --width 960 --draft --audio build/mix.wav --out build/sync.mp4
```

遇到歌曲时长差异时，参见[混音说明](../audio/README.md)。[同步点](../audio/cues.csv)写下了每次动作的落点，[片段表](../audio/clips.csv)控制实际声音的位置与增益。

## 渲染全片

先合成上面的 `build/mix.wav`，再按所需分辨率选择一条命令。只使用环境声时可以改用 `build/fx.wav`。

```sh
python render.py --movie --resume --width 1920 --audio build/mix.wav --out build/film-1080p60.mp4
python render.py --movie --resume --width 3840 --audio build/mix.wav --out build/film-4k60.mp4
```

长时间渲染时建议开启 `--resume`。已完成的片段和校验值会保存在 `build/video-parts/`。中断后再次运行时，校验通过的片段会标为 `(cached)`。只改声音也能复用画面。更改画面脚本、渲染数据、分辨率或采样模式会启用新的缓存。需要节约空间时可以省略 `--resume`。

整片长 12,852 帧。正式影片在 1920 或 3840 宽度下都从 3840 像素宽的画布采样，1080p 在编码时缩小。快速预览添加 `--draft`，会改用目标尺寸、单次采样和较快的编码预设。单帧 PNG 直接按指定宽度绘制。

[快门采样](../renderer/snapshots/r24m/shutter.py)会在运镜、翻页和转场时提高时间采样密度。片段边界与章节边界是两套时间标记，合片会按每段的准确帧数连接并写入章节。

## 文件与校验

| 位置 | 内容 |
| --- | --- |
| [render.py](../render.py) | 帧号查询、渲染、视频编码与合片 |
| [renderer/snapshots/r24m](../renderer/snapshots/r24m/) | 画布、场景、原画、字体与字幕时序 |
| [renderer/gleam25](../renderer/gleam25/) | 早期的动作层与相片演出 |
| [renderer/lagoon26](../renderer/lagoon26/) | 运镜、光影、形体、遮挡与接触细节 |
| [renderer/lagoon26/folio](../renderer/lagoon26/folio/) | 片尾 249 帧相片，渲染器直接读取四个分卷 |
| [assets.sha256](../assets.sha256) | 渲染素材和音效的原始校验值 |

`python render.py --check` 用于检查原始下载是否完整。修改时间线、声音或原画后，原始校验值会发生变化，不影响单独渲染。可用 `python renderer/lagoon26/laterprint104.py` 按播放顺序校验相片。影片下载的校验值见 [Release 的 SHA256SUMS](https://github.com/topsoname/xiaomeiman-mv/releases/download/v1.0.0/SHA256SUMS)。

## 检查时间线

`python -m unittest discover -s tests` 用于检查章节顺序、帧区间和声音裁切。60 fps 下每帧的时长不是整数微秒。合片时先把每个剪辑点换算成距片头的微秒数，再用相邻剪辑点相减得到片段时长，避免几百次取整叠加。
