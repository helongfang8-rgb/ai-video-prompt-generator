# AI 视频提示词生产模板

## 快速导航菜单

| 编号 | 章节 |
| --- | --- |
| 01 | 项目基础信息 |
| 02 | 剧本解析与故事核 |
| 03 | 全片统一总控要求 |
| 04 | 角色资产提示词 |
| 05 | 道具资产提示词 |
| 06 | 场景资产提示词 |
| 07 | 视觉符号系统 |
| 08 | 故事板模块 |
| 09 | 镜头拆分表 |
| 10 | 每镜头关键帧 |
| 11 | 图生视频运动提示词 |
| 12 | 声音、字幕、屏幕文字与后期方案 |
| 13 | 工具适配表 |
| 14 | 失败修复表 |
| 15 | 文件命名规范与团队执行清单 |

## 00 新手执行路线图

本章节告诉第一次做 AI 视频的人应该按什么顺序执行。不要跳过资产阶段，先把角色、道具、场景固定住，再生成故事板、关键帧和视频。

| 步骤 | 目标 | 使用章节 | 推荐工具 | 复制哪段提示词 | 生成后保存命名 | 合格标准 | 失败后看哪里 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 生成角色参考图 | 04 角色资产提示词 | 即梦 / Liblib / ComfyUI | 角色中文优化提示词复制区 | C01_delivery_rider_ref_v01.png | 正面、侧面、背面同一人，服装发型一致 | 14 失败修复表 |
| 2 | 生成道具参考图 | 05 道具资产提示词 | 即梦 / Liblib | 道具中文优化提示词复制区 | P01_old_lamp_ref_v01.png | 道具结构清楚，材质和比例稳定 | 14 失败修复表 |
| 3 | 生成场景和 Blocking 图 | 06 场景资产提示词 | 即梦 / ComfyUI | Blocking 空间布局图提示词复制区 | E01_bookstore_alley_blocking_v01.png | 位置、机位、灯光方向清楚 | 22 二次生成与失败修复卡 |
| 4 | 生成故事板 | 08 故事板模块 | 即梦 / AIXTV | 故事板总提示词复制区 | SB_8panel_v01.png | 8 格节奏清楚，箭头标注清楚，不追求精修 | 14 失败修复表 |
| 5 | 生成每镜头关键帧 | 10 每镜头关键帧 | 即梦 / Liblib / ComfyUI | 中文关键帧提示词复制区 | S01_keyframe_start_v01.png | 首帧、中间帧、尾帧能接起来 | 20 融合生图执行卡 |
| 6 | 融合人物、场景、道具 | 20 融合生图执行卡 | 即梦 / Liblib / ComfyUI | 中文融合提示词 | S01_fusion_keyframe_v01.png | 人物不变脸，道具不变形，场景方向一致 | 22 二次生成与失败修复卡 |
| 7 | 生成 4-6 秒视频 | 11 图生视频运动提示词 | 可灵 / Runway | 图生视频运动提示词复制区 | S01_i2v_v01.mp4 | 动作幅度可控，没有漂移和变脸 | 22 二次生成与失败修复卡 |
| 8 | 后期补文字声音 | 12 声音、字幕、屏幕文字与后期方案 | 剪映 / PR / 达芬奇 | 后期方案文字 | rain_lighthouse_edit_v01.prproj | 字幕、屏幕文字、音效都在后期添加 | 12 后期方案 |

## 01 项目基础信息

| 项目 | 内容 |
| --- | --- |
| 项目名称 | 雨夜灯塔 |
| 视频类型 | 城市温情短片 |
| 目标时长 | 60 秒 |
| 画幅比例 | 16:9 |
| 使用工具 | 即梦、可灵、Runway、剪映 |
| 输出语言 | 中文优化提示词 + English Prompt |
| 风格关键词 | 雨夜、暖光、现实主义、克制温情 |
| 核心目标 | 把微小善意拍成可执行的 AI 视频短片 |
| 主要交付内容 | 角色、道具、场景、故事板、镜头、关键帧、图生视频、声音后期、执行清单 |

## 02 剧本解析与故事核

一句话故事：暴雨夜，一盏书店台灯帮助迷路快递员完成一份迟到边缘的生日蛋糕配送。

故事核：城市里微小的善意，也能在关键时刻成为方向。

五段式拆解：开端为暴雨老街，触发为手机快没电，发展为书店灯光指路，高潮为蛋糕送达，余韵为雨停后灯光呼应。

## 03 全片统一总控要求

- 人物统一规则：快递员雨衣、配送包、蛋糕盒保持一致。
- 场景统一规则：老街、书店门口、老人家窗户保持空间方向一致。
- 道具统一规则：旧台灯和蛋糕盒作为核心道具，不改变形状和比例。
- 光线统一规则：冷雨夜环境光与书店暖灯形成对比。
- 文字和 Logo 规则：生成阶段不出现可读文字、品牌名、Logo、字幕。

负面词总控复制区：

```text
readable text, logo, watermark, subtitle, brand name, deformed hands, distorted face, changing outfit, changing prop shape, unstable environment, extra people, heavy motion blur, cartoon style
```

## 04 角色资产提示词

### C01 快递员

新手操作卡：

| 项目 | 内容 |
| --- | --- |
| 这一步要做什么 | 先生成快递员的稳定角色参考图，后续所有镜头都用它锁定人物 |
| 需要准备的素材 | 不需要上传素材，直接文生图即可 |
| 推荐工具 | 即梦 / Liblib / ComfyUI |
| 粘贴位置 | 图像生成工具的提示词输入框 |
| 生成数量建议 | 先生成 4 张，选脸型、服装、三视图最稳定的一张 |
| 保存命名 | C01_delivery_rider_ref_v01.png |
| 合格标准 | 正面、侧面、背面是同一个人，雨衣、配送包、发型、脸型一致 |

中文优化提示词复制区：

```text
生成 16:9 横版角色设定图，白色或浅灰背景，同一名 24 岁左右年轻快递员的正面、侧面、背面三视图，清瘦身材，湿透的深色雨衣，肩背配送包，手里抱着白色蛋糕盒，脸上有焦急但善良的表情。保持脸型、身材、服装、发型一致，真实比例，方便后续作为参考图。
```

English Prompt 复制区：

```text
Create a 16:9 horizontal character reference sheet on a white or light gray background, showing the same 24-year-old delivery rider in front, side, and back views. Slim body, soaked dark raincoat, delivery bag, holding a white cake box, anxious but kind expression. Keep face shape, body proportions, outfit, and hairstyle consistent, realistic proportions, suitable as a reference image for later video generation.
```

## 05 道具资产提示词

### P01 旧台灯

新手操作卡：

| 项目 | 内容 |
| --- | --- |
| 这一步要做什么 | 生成旧台灯道具参考图，后续书店门口、灯光特写和故事板都调用它 |
| 需要准备的素材 | 不需要上传素材 |
| 推荐工具 | 即梦 / Liblib |
| 粘贴位置 | 图像生成工具的提示词输入框 |
| 生成数量建议 | 先生成 4 张，选结构最清楚、比例最稳定的一张 |
| 保存命名 | P01_old_lamp_ref_v01.png |
| 合格标准 | 台灯正面、侧面、背面和局部特写清楚，没有文字和品牌 |

中文优化提示词复制区：

```text
生成 16:9 横版道具设定图，白色或浅灰背景，展示一盏旧式金属台灯的正面、侧面、背面和灯罩局部特写，暖黄色灯泡，金属表面有轻微磨损，尺寸约为成年人前臂长度，适合放在书店门口木桌上。清晰展示材质、结构和比例，方便后续作为参考图。
```

English Prompt 复制区：

```text
Create a 16:9 horizontal prop reference sheet on a white or light gray background, showing an old metal desk lamp from front, side, back, and close-up lampshade views. Warm yellow bulb, slightly worn metal surface, about the length of an adult forearm, suitable for a bookstore doorway table. Clearly show material, structure, and scale for later reference use.
```

## 06 场景资产提示词

### E01 雨夜老街书店门口

新手操作卡：

| 项目 | 内容 |
| --- | --- |
| 这一步要做什么 | 生成老街书店门口的主场景和 Blocking 图，锁定人物走位、台灯位置、灯光方向 |
| 需要准备的素材 | P01 旧台灯参考图可选 |
| 推荐工具 | 即梦 / ComfyUI |
| 粘贴位置 | 图像生成工具或布局图生成工具的提示词输入框 |
| 生成数量建议 | 主场景 4 张，Blocking 图 2 张 |
| 保存命名 | E01_bookstore_alley_ref_v01.png / E01_bookstore_alley_blocking_v01.png |
| 合格标准 | 巷口、书店门口、木桌、台灯、屋檐方向清楚，后续镜头能复用 |

Blocking 空间布局图提示词复制区：

```text
生成 16:9 横版 Blocking 空间布局图，俯视角展示雨夜老街巷口、书店门口木桌、旧台灯、屋檐、快递员躲雨位置、通往老人家的巷口方向。用简洁黑白线框和箭头标明人物走位、摄影机机位、灯光方向和固定道具位置，不要可读文字。
```

English Prompt 复制区：

```text
Create a 16:9 horizontal blocking layout diagram from a top-down view, showing the rainy old street alley, bookstore doorway table, old desk lamp, eaves, delivery rider waiting position, and alley direction toward the elderly person's home. Use clean black-and-white line structure and arrows for actor movement, camera positions, light direction, and fixed prop placement, with no readable text.
```

## 07 视觉符号系统

- 视觉母题：雨幕中的小光源。
- 重复出现的道具：旧台灯、白色蛋糕盒、窗内蜡烛。
- 颜色情绪规则：冷蓝雨夜代表迷路与焦虑，暖黄灯光代表方向与善意。
- 首尾呼应设计：开头是找不到路的雨夜，结尾是灯光仍然亮着的街角。

## 08 故事板模块

故事板总提示词复制区：

```text
生成 16:9 横版 8 格电影故事板，黑白粗糙铅笔线条，快速手势绘图，最小细节，强烈轮廓可读性，像早期视觉开发草图。每格包含镜头编号、景别标签、简短镜头说明、主体运动红色箭头、摄影机运动蓝色箭头、构图绿色标记、灯光橙色标记、声音或情绪紫色标记和黑色注释。故事板内容必须围绕暴雨、书店台灯、快递员、蛋糕送达和雨停呼应展开。
```

| 格数 | 景别 | 画面说明 | 彩色标注 |
| --- | --- | --- | --- |
| 01 | WS | 暴雨老街，快递员在远处跑入画面 | 红色箭头标主体奔跑，蓝色箭头标镜头轻推 |
| 02 | MS | 快递员躲在屋檐下看手机低电量 | 紫色标记强调焦虑 |
| 03 | CU | 旧台灯被打开，暖光亮起 | 橙色标记灯光方向 |

## 09 镜头拆分表

| 镜头编号 | 时长 | 画面目标 | 主体 | 场景 | 动作 | 情绪 | 景别 | 机位 | 焦段感 | 运镜 | 转场 | 对应资产 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| S01 | 5s | 建立困境 | 快递员 | 雨夜老街 | 抱着蛋糕跑进巷口 | 焦急 | WS | 平视 | 28mm | 慢推 | 雨声切入 | C01,E01,P02 |
| S02 | 4s | 发现方向 | 旧台灯 | 书店门口 | 台灯亮起照向雨幕 | 温暖 | CU | 低机位 | 50mm | 轻微推进 | 光线匹配 | P01,E01 |

## 10 每镜头关键帧

### S01

- 首帧画面：暴雨老街空镜，远处快递员刚进入画面。
- 中间帧画面：快递员抱紧蛋糕盒穿过雨幕。
- 尾帧画面：快递员停在书店屋檐下喘气。
- 使用角色参考：C01。
- 使用场景参考：E01。
- 使用道具参考：P02 蛋糕盒。

中文关键帧提示词复制区：

```text
使用 C01 同一快递员，暴雨夜老街巷口，快递员抱着白色蛋糕盒跑入画面，深色雨衣被雨水打湿，冷蓝环境光，街面反光，远景平视镜头，真实城市温情短片风格，无可读文字、无 Logo、无水印。
```

English Keyframe Prompt 复制区：

```text
Use C01 as the same delivery rider, rainy old street alley at night, the rider running into frame while holding a white cake box, dark raincoat soaked by rain, cold blue ambient light, wet reflective pavement, wide eye-level shot, realistic urban warm short film style, no readable text, no logo, no watermark.
```

## 11 图生视频运动提示词

### S01

本镜头操作卡：

| 项目 | 内容 |
| --- | --- |
| 先用哪张图 | 使用 S01 首帧或融合关键帧作为图生视频输入 |
| 粘贴哪段提示词 | 下面的中文优化提示词复制区 |
| 推荐工具 | 可灵 / Runway |
| 生成几个版本 | 先生成 3 个版本，选择人物不变脸、蛋糕盒不变形、雨夜空间不漂移的一版 |
| 保存命名 | S01_i2v_v01.mp4 |
| 合格标准 | 4-5 秒内完成从雨幕跑到屋檐下，动作自然，背景不乱变 |

中文优化提示词复制区：

```text
【固定不变】保持 C01 快递员的脸型、雨衣、配送包、蛋糕盒和 E01 老街布局一致。
【本镜头动作】快递员抱着蛋糕盒从远处跑到书店屋檐下，动作幅度中等，情绪焦急但克制。
【镜头语言】远景平视，28mm 焦段感，镜头缓慢向前推进，首帧为空巷雨幕，尾帧为快递员停下喘气。
【运动约束】只允许雨水、人物奔跑、衣摆和蛋糕盒轻微晃动，不允许变脸、换衣、蛋糕盒变形或场景布局改变。
【负面词】readable text, logo, watermark, subtitle, distorted face, deformed hands, changing outfit, changing prop shape, unstable background, extra people
```

English Prompt 复制区：

```text
Keep C01 rider's face, raincoat, delivery bag, cake box, and E01 old street layout consistent. The rider runs from the distance to the bookstore eaves while holding the cake box, medium movement, anxious but restrained emotion. Wide eye-level shot, 28mm lens feeling, slow push-in, starting with an empty rainy alley and ending with the rider stopping to breathe. Only rain, running body movement, coat edges, and slight cake box motion may move. Do not change face, outfit, cake box shape, or environment layout.
```

推荐工具：可灵 / Runway。推荐参数：16:9，4-5 秒，低到中等运动强度。失败时替代方案：降低动作幅度，改为关键帧到关键帧的轻跑动作。

## 12 声音、字幕、屏幕文字与后期方案

- 环境声：密集雨声、远处车辆经过声。
- Foley 声音：脚步踩水、雨衣摩擦、蛋糕盒轻碰。
- 情绪声音：台灯亮起时加入轻微暖色音效。
- 字幕方案：对白和提示文字全部后期添加。
- 屏幕文字：手机低电量界面后期合成。
- 后期添加建议：生成画面阶段保留空白屏幕和空白招牌。

## 13 工具适配表

| 工具 | 适配内容 |
| --- | --- |
| 即梦 | 角色、道具、场景、关键帧 |
| 可灵 | 图生视频、慢推、情绪动作 |
| AIXTV | 快速生成短片 Demo |
| Liblib | 稳定角色风格和参考图 |
| ComfyUI | IPAdapter、ControlNet、批量关键帧 |
| Runway | 镜头运动和质感补充 |
| 剪映/PR/达芬奇 | 字幕、音效、调色、剪辑、后期文字 |

## 14 失败修复表

| 问题 | 修复方案 |
| --- | --- |
| 人物变脸 | 上传 C01 参考图，减少面部运动，固定正面或侧面角度 |
| 道具变形 | 单独生成 P01/P02 道具参考图，并在每镜头提示词中锁定比例 |
| 场景乱变 | 使用 E01 Blocking 图，限制镜头只做慢推或静置 |
| 屏幕出现乱码 | 改为空白屏幕，所有文字后期添加 |
| 镜头运动太大 | 降低运动强度，拆成 4 秒短镜头 |

## 15 文件命名规范与团队执行清单

| 类型 | 命名规范 |
| --- | --- |
| 角色资产 | C01_delivery_rider_ref_v01.png |
| 道具资产 | P01_old_lamp_ref_v01.png |
| 场景资产 | E01_bookstore_alley_ref_v01.png |
| 故事板 | SB_8panel_v01.png |
| 关键帧 | S01_keyframe_start_v01.png |
| 图生视频 | S01_i2v_v01.mp4 |
| 音频 | A01_rain_ambience_v01.wav |
| 剪辑工程 | rain_lighthouse_edit_v01.prproj |

团队成员执行清单：先确认角色、道具、场景参考图，再生成故事板和关键帧，最后逐镜头生成视频并进入剪辑合成。

## 19 剧本视觉化改写

### S01 雨夜迷路

| 项目 | 内容 |
| --- | --- |
| 原剧情功能 | 建立暴雨、迷路、蛋糕即将迟到的困境 |
| 视觉化剧情句 | 快递员抱着白色蛋糕盒冲进老街，手机屏幕只保留空白低电量界面，雨水从帽檐滴到蛋糕盒边缘 |
| 表演动作 | 他停在屋檐下喘气，手指反复按亮手机，另一只手下意识把蛋糕盒抱得更紧 |
| 空间关系 | 快递员在书店屋檐前景，老街巷口在背景深处，旧台灯位于画面右侧木桌 |
| 情绪转折点 | 从焦急奔跑转为短暂停顿和无助 |
| 过渡衔接 | 手机暗下去后切到台灯开关被按下 |
| 可视化补充 | 冷蓝雨幕中只保留一处未亮起的暖色台灯作为视觉钩子 |

## 20 融合生图执行卡

### S01 关键帧融合

| 项目 | 内容 |
| --- | --- |
| 融图类型 | 人物 + 场景 + 道具 |
| 上传参考图 | C01 快递员三视图、E01 雨夜老街书店门口、P02 白色蛋糕盒 |
| 融合目标 | 生成快递员抱着蛋糕盒停在书店屋檐下的雨夜关键帧 |
| 权重建议 | 角色优先，其次场景布局，道具比例保持稳定 |
| 多角色位置 | 单人，人物位于画面左前景，书店门口和台灯在右中景 |
| 禁止变化 | 不改变脸型、雨衣颜色、蛋糕盒大小、书店门口方向 |
| 中文融合提示词 | 使用 C01 快递员、E01 雨夜老街、P02 白色蛋糕盒，人物站在书店屋檐下，抱紧蛋糕盒，冷蓝雨夜环境光，右侧旧台灯未亮，真实城市温情短片风格，无可读文字 |
| English Fusion Prompt | Use C01 delivery rider, E01 rainy old street, and P02 white cake box. The rider stands under the bookstore eaves, holding the cake box tightly, cold blue rainy night ambience, old lamp unlit on the right, realistic urban warm short film style, no readable text |

## 21 模型与工具适配卡

### S01

| 项目 | 内容 |
| --- | --- |
| 推荐生成方式 | 融合生图 + 图生视频 |
| 推荐工具 | 即梦生成关键帧，可灵生成 4-5 秒慢推视频 |
| 输入素材 | C01、E01、P02、S01 首帧关键帧 |
| 推荐参数 | 16:9，低到中等运动，保持人物和场景一致 |
| 不建议方式 | 纯文生视频 |
| 原因 | 纯文生视频容易导致人物服装、蛋糕盒比例和街巷布局漂移 |

## 22 二次生成与失败修复卡

### S01

| 问题 | 判断标准 | 修复动作 | 替代提示词 |
| --- | --- | --- | --- |
| 小脸不清 | 远景中五官糊成一团 | 改为中景或中近景，二次融合 C01 脸部参考 | 中近景，快递员停在屋檐下喘气，脸部清晰但表情克制 |
| 蛋糕盒变形 | 蛋糕盒变成长条或带文字 | 上传 P02 道具参考，增加“纯白方形蛋糕盒，无文字无 Logo” | 纯白方形蛋糕盒，尺寸稳定，无文字、无品牌、无图案 |
| 雨夜太赛博朋克 | 出现霓虹过强或科幻街景 | 降低霓虹词，改成现实老街、暖灯与冷雨对比 | 现实主义老街，克制暖光，非赛博朋克，非科幻 |
