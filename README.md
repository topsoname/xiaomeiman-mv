# 小美满 · 第七张照片

[![女孩抱着相机站在海风里，镜头映着日出](docs/stills/title.jpg)](https://github.com/topsoname/xiaomeiman-mv/releases/tag/v1.0.0)

一台相机，六张沿途拍下的照片，还有一格留给自己。

**晨光 · 出画版**　｜　03:34.2　｜　60 fps　｜　12 个章节　｜　48 kHz 立体声

[下载 4K 有声 MV · 795 MiB](https://github.com/topsoname/xiaomeiman-mv/releases/download/v1.0.0/xiaomeiman-4k60.mp4)　·　[下载 1080p 有声 MV · 289 MiB](https://github.com/topsoname/xiaomeiman-mv/releases/download/v1.0.0/xiaomeiman-1080p60.mp4)　·　[校验文件](https://github.com/topsoname/xiaomeiman-mv/releases/download/v1.0.0/SHA256SUMS)

| 天亮时的海港 | 第七张照片 | 鲸背上的世界 |
| :---: | :---: | :---: |
| ![黑猫沿着海边跑过](docs/stills/harbor.jpg) | ![六张相片围着还没填上的位置](docs/stills/album.jpg) | ![白鲸从星光下的海里跃起](docs/stills/whale.jpg) |
| 00:04.97 | 01:33.33 | 02:46.92 |

## 从一帧开始

仓库包含这部动画的 Python 源码、原画、字体、时间线、三维投影数据和分段拟音。下载仓库后就能渲染画面。只想看完整影片，可直接下载上面的 MP4。

在 Windows 上用 64 位 Python 3.12 测试。建议先创建并激活虚拟环境，在仓库根目录运行以下命令。

```sh
python -m pip install -r requirements.txt
python render.py --check
python render.py --frame 686 --width 960
```

打开 `build/frame-00686.png` 就能看到片头。想看星座小狗由哪些图层组成，可用 `python render.py --locate 8570`。全片的章节位置可用 `python render.py --chapters` 查看。

## 渲染一段带环境声的动画

```sh
python audio/render.py --out build/fx.wav
python render.py --movie --draft --width 960 --start 744 --stop 942 --audio build/fx.wav --out build/shutter.mp4
```

这一段里，女孩举起相机，海面逐渐填满取景框。帧号从 0 起算，包含起始帧，不含结束帧。传入从零时刻开始的整条混音，渲染器会按画面截取声音。输出文件已经存在时，请换一个文件名。

**想自己合成全片**　见[渲染指南](docs/rendering.md)，包括 4K 输出、局部重渲染、声音同步和显卡要求。原始歌曲文件需要自行提供。片中用到的海风、翻页、快门等声音可以在[音效工程](audio/)里单独调整。

## 从画面找源码

| 画面 | 帧号 | 从这里看起 |
| --- | ---: | --- |
| 花心对准光圈 | 37 | [光圈与对焦标记](renderer/lagoon26/focusdial.py) |
| 镜头里的海变成眼前的海 | 962 | [晨光和浪面](renderer/lagoon26/sunink53.py) · [远处的灯塔](renderer/lagoon26/daybreak211_pass.py) |
| 电车沿着海岸过弯 | 2819 | [车厢与反光](renderer/lagoon26/brassline26.py) |
| 星点连成小狗 | 8570 | [星光沿着轮廓亮起](renderer/lagoon26/bluecoat178_scene.py) · [弯月的反光](renderer/lagoon26/firefly209_pass.py) |
| 前三分钟回到一张照片里 | 11938 | [相片的翻动](renderer/snapshots/r24m/yearbook.py) · [249 帧相纸](renderer/lagoon26/laterprint104.py) |
| 迎着海风张开双臂 | 12666 | [衣料的动作](renderer/lagoon26/linenwind44.py) |

## 创作与致谢

歌曲《小美满》，周深演唱。这是一部非官方动画 MV。画面由 Python、Skia、OpenGL 和 Blender 等工具制作，部分原画借助图像生成工具完成。环境声与拟音使用 OpenAI Sound 生成。

感谢真寻 Mahiro 分享的 [Claude 版 PV](https://www.bilibili.com/video/BV186pc65E68/) 与[制作流程](https://github.com/Nyankomintsu/world-execute-me-lyric-mv)，以及西西弗斯的风车（MisakaZentai）的[溟月版 PV](https://www.bilibili.com/video/BV1xCai6aE9g/) 与[制作工程](https://github.com/MisakaZentai/world-execute-me-dsh-pv)带来的分镜灵感。

歌曲、歌词及录音的权利归相应权利人所有。仓库没有单独分发原曲音频，也没有为第三方作品授予使用许可。随附字体的来源与许可见[字体说明](renderer/snapshots/r24m/type/)。
