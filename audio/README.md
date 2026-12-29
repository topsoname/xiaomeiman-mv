# 第七张照片 · 环境声与拟音

[48 个立体声 WAV](clips/) 覆盖 [113 个画面同步点](cues.csv)。这些声音取自出画版混音前的纯音效轨，包含潮声、海鸥、快门、电车、猫呼噜和翻页等声音。目录中没有歌曲、人声或伴奏。相互重叠的声音保留为同一片段。

## 试听或还原

在项目根目录执行。校验只在内存中运行。写出 WAV 时，脚本会创建所需目录并保留已有文件。

```sh
python -m pip install -r audio/requirements.txt
python audio/render.py --verify
python audio/render.py --out build/fx.wav
```

`--verify` 检查片段数、同步点及其所属区间，并校验整条纯音效轨的原始浮点数据。导出的 `fx.wav` 从影片零时刻开始，拖到剪辑时间线的起点即可对齐。

## 加入自己的本地歌曲

将下方的 `my-song.wav` 换成你有权使用的本地音频文件。脚本只读取显式指定的音频，从零时刻起混音。默认歌曲增益为 −2.35 dB，音效增益为 0 dB。

```sh
python audio/render.py --music "my-song.wav" --out build/mix.wav
```

- 若歌曲长度不同，加 `--fit` 可在尾部截短或补静音。它保留原速和起点。不同剪辑或片头留白仍需自行对齐。
- 若混音峰值超过满刻度，脚本会在写入前停止。可用 `--music-db -4 --fx-db -2` 调低电平。
- 输出为 48 kHz、32 位浮点、双声道 WAV，每声道 10,281,647 个采样。画面共 12,852 帧，60 fps，声音保留了画面末尾之后的 47 个采样，约 0.98 毫秒。

## 调整片段

[clips.csv](clips.csv) 决定每段声音的位置和音量。[cues.csv](cues.csv) 是原画面的同步点索引，改动索引不会改变混音。

| 表格 | 字段 | 含义 |
| --- | --- | --- |
| clips.csv | `file`、`label` | 片段文件名与中文说明 |
| clips.csv | `start_sample` | 左右声道共同的起始采样，从 0 计数。每帧 800 个采样 |
| clips.csv | `gain_db` | 该片段的增益，0 保持原电平 |
| cues.csv | `time`、`cue`、`file` | 分秒与毫秒、动作说明、所在片段 |
| cues.csv | `spot_sample`、`frame_60fps` | 同步点在整片中的采样位置及最近的画面帧，均从 0 计数 |

例如，手指顺过猫毛的声音位于 [25-fur.wav](clips/25-fur.wav)。在 `clips.csv` 把该行的 `gain_db` 改为 `-3`，再用新文件名导出，就能试听轻 3 dB 的版本。将 `start_sample` 增加 800 则会推迟一帧。编辑后波形会变化，原版校验仅用于核对未改动的工程。
