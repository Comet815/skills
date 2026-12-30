---
name: ito-code
description: ito code（糸）— making videos by rendering frontend code frame by frame. Drives a web page (HTML/CSS/JS, canvas or 3D) as the picture source, captures frames deterministically with a headless browser, and assembles them into video with separate audio tracks. Use when a video must be generated, templated, or batch-varied from code — demos, explainers, data-driven clips. Do not use for editing recorded footage, or when a one-off hand-made animation in a GUI editor is honestly faster.
---

# ito code（糸）

> 出处说明：本技能为自家原创，源自我们自己的代码出片流水线与交付记录；功能想法上与公开的代码视频项目同属一个方向，未拷贝其文本与实现（相关链接见仓库 README「启发与出处」）。外号：场记板。

代码是线，胶片也是线。这个技能把前端页面当片场：一帧一帧渲出来，再织成片。它换来的东西是手工剪辑给不了的——同一套骨架换一份配置就能出一份新片，而且每一帧都可复现、可验收。

## 一、铁律：确定性

1. **帧号驱动时间。** 画面在第 n 帧的样子，只由 n 决定：t = n ÷ fps。动画逻辑里禁止真实时钟（系统时间、定时器回调间隔、随机数裸奔——随机要播种）。同一份代码跑两遍，逐帧一致，做不到这条就不要往下走。
2. **帧数即时长。** 开工先定 fps 和总帧数，时长 = 总帧数 ÷ fps，一帧不差。交付前数帧数（或读成片元数据）验时长，报精确值，不报「约一分钟」。
3. **环境写死。** 视口尺寸、像素比、帧率写进配置；渲染用的字体要么装进环境、要么内嵌进页面——无头环境缺字体会回退，字形变了片子就不是你的了。批量跑之前先渲一帧静帧，验字形、构图、配色。

## 二、流水线形状

1. **配置驱动。** 一份片子一份 config：文案、配色、时长、素材路径全从 config 读。渲染骨架只写一次，换题材只换 config。
2. **逐帧落盘。** 无头浏览器打开页面，按帧号逐帧推进并截图，帧文件以帧号命名落盘。软件渲染（如无 GPU 时的 SwiftShader 类管线）下先验一帧再跑全程，依赖 GPU 特性的效果要提前确认表现一致。
3. **断点续渲。** 渲染是慢功夫（经验量级：每帧零点几秒，一分钟的片子以十分钟计）。中断后按帧号查缺，缺哪帧补哪帧，禁止推倒重跑。
4. **合成分离。** 帧序列用 ffmpeg 编码成片；音乐、配音是独立音轨，在合成阶段混入与对齐，不写死在渲染里。分辨率等参数按交付平台定，写进 config；编码质量用 ffmpeg 默认，脚本暂不提供码率配置项。

## 三、出片自检（交付前逐项过）

- [ ] 整片以正常速度看一遍，不快进——节奏问题只有这样看得出来。
- [ ] 抽三帧静帧看构图：主体位置、文字可读性、留白。静帧乱的，动起来更乱。
- [ ] 开头两秒内主体出现；前五秒能看出这片子讲什么。
- [ ] 屏上文字按手机屏幕尺寸验过可读；每段文字的停留时长够正常人读完。
- [ ] 一屏一个意思；流程类内容按 输入 → 处理 → 输出 → 验证 的段落走。
- [ ] 转场数量克制，每一种转场都说得出为什么需要它。
- [ ] 音量关系：旁白在上，音乐在下；音乐不抢戏。
- [ ] 时长已按帧数核实，与 config 一致。

## 四、什么时候别用它

- 素材是实拍 footage，要剪辑调色——那是剪辑软件的活。
- 一次性的、不复用的小动画，手工做比搭流水线快——先过一遍「够用」的三道拦再决定。
- 画面必须依赖真实物理或真人表演——代码渲的是可控世界，装不了真实。

## 五、随包工具（本目录）

本技能附带一个可直接跑的最小工具包，不依赖任何私有环境：

- `template/index.html` — 帧驱动页面骨架：画面只由帧号与注入的 config 决定，无真实时钟、无定时器、随机播种。换题材时改这份骨架或只换 config。
- `scripts/ito.py` — 捕获/合成/验收一条龙，Python 标准库实现。`render` 逐帧截图落盘（已存在的帧跳过，即断点续渲；`--force` 全量重渲，`--jobs` 并行捕获，结果不变）；`compose` 用 ffmpeg 编码，音轨为 ffmpeg 合成音（无第三方音频）；`verify` 用 ffprobe 数帧验时长；`hashes` 输出帧序列清单哈希，供两遍渲染逐帧一致性比对。
- `examples/sample-30s.json` — 30 秒样片 config（12 fps、960×540，共 360 帧）；`examples/short-3s.json` — 3 秒短样片，先拿它验确定性。

前置条件：Python 3.9+、ffmpeg 与 ffprobe 在 PATH 上、一个 Chromium 系浏览器（Chrome / Chromium / Edge，自动探测，探不到时设环境变量 `ITO_BROWSER` 指向其可执行文件）。字体用系统字体，不打包第三方字体文件。

用法：

```
python scripts/ito.py all --config examples/short-3s.json --workdir build-short --output build-short/film.mp4
python scripts/ito.py hashes --config examples/short-3s.json --workdir build-short
python scripts/ito.py all --config examples/sample-30s.json --workdir build-30s --output build-30s/film.mp4
```

验收顺序（先短后长）：静态审 → 干净目录从零装 → 短样片连渲两遍比 `hashes` 一致 → 删几帧验续渲只补缺帧且哈希不变 → 跑 30 秒样片，`verify` 数帧须等于 fps×30。逐项清单见 `ACCEPTANCE.md`。
