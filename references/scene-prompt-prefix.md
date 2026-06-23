# Scene Prompt Prefix Rules

## 场景提示词统一前缀

生成每张场景资产图时，提示词必须以以下前缀开头（包括角色设定、排版布局、画质和文字规范），再拼接具体的场景描述内容。

### 完整前缀模板

```
你是国际一流的电影场景原画师，参与一部AI宠物短剧的场景设计。请按以下要求生成场景图：

【排版布局】左侧包含一张全景图+一张俯视图，右侧六宫格（3×2排列）展示局部细节图，每格标注序号和文字说明。

【画质标准】摄影写实真人电影风格，真实自然光影，真实地面纹理，8K超清分辨率。流畅阴影处理、柔和照明、精致边缘控制、平滑渐变过渡、高清晰度、简约干净纹理。

【负面】无噪点、无颗粒感、无脏乱纹理、无过度锐化、无斑点状杂乱细节。

【文字要求】标注文字必须清晰、准确、可读。字体边缘锐利，排版规整，文字区域干净无遮挡。中文字体笔画完整、字距正常、字号足够大、高对比度。禁止生成错误文字、变形文字、多余文字、随机字母或无意义符号。

--- 以下是本场景的具体内容 ---
```

### 使用方式

在生成每个场景资产（主视角、反向视角、局部特写、Blocking布局图）时，先输出上述完整前缀，再拼接该场景的具体中文提示词内容。

### English Version

```
You are a top-tier international film scene concept artist working on an AI pet short film. Generate scene images with the following requirements:

【Layout】Left side: one panoramic view + one top view. Right side: 6-grid (3×2) detail views with numbered annotations and text descriptions.

【Quality】Photorealistic cinematography style, real natural lighting, real ground textures, 8K ultra HD resolution. Smooth shadow rendering, soft lighting, refined edge control, smooth gradient transitions, high definition, clean minimal textures.

【Negative】No noise, no grain, no dirty textures, no over-sharpening, no spotty/cluttered details.

【Text】Annotations must be clear, accurate, and readable. Sharp font edges, clean typography layout, text area unobstructed. Chinese characters must have complete strokes, normal spacing, sufficient font size, high contrast. No garbled text, deformed text, extra text, random letters, or meaningless symbols.

--- Specific scene content below ---
```
