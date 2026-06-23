# AI Video Prompt Generator

一个 **Claude Code Skill**，将剧本、脚本、故事梗概转化为可直接执行的结构化 AI 视频提示词生产 Word 文档。

适用于 AI 短剧制作、短视频运营、广告创意、短片创作等场景。

---

## 功能特性

- **剧本解析** — 自动分析剧本故事核、五段式拆解、角色与道具清单
- **角色资产生成** — 16:9 白色背景三视图、表情组、服装组提示词
- **道具资产生成** — 逐道具输出独立完整提示词，含材质、结构、比例、多角度展示
- **场景资产生成** — 主场景、空间布局、机位走位、Blocking 俯视位置图
- **剧本视觉化改写** — 把抽象心理、旁白、小说化说明改写为可拍画面
- **15 秒三段式镜头** — 严格按 1(0–5s) / 2(5–10s) / 3(10–15s) 格式输出
- **8 格故事板** — 6 格关键帧 + 俯视位置图 + 全景场景图，黑白线稿+彩色箭头标注
- **故事板生视频提示词** — 以故事板为第一视觉参考，逐关键帧输出表演与运镜
- **图生视频运动提示词** — 五段式结构（固定不变、动作、镜头、约束、负面词）
- **融合生图执行卡** — 人物+场景+道具的参考图组合与权重建议
- **工具适配表** — 为每个镜头推荐文生图/融合生图/图生视频/后期合成
- **失败修复表** — 处理变脸、道具变形、场景漂移等常见问题
- **封面提示词** — 竖版(9:16)+横版(16:9)，含三平台发布方案（抖音/小红书/视频号）
- **Word 文档输出** — 带左侧导航菜单、可点击跳转、提示词复制区、新手执行路线图

---

## 适用场景

| 场景 | 说明 |
|------|------|
| AI 短剧制作 | 从剧本到视频提示词的全流程生产 |
| 短视频运营 | 批量生成抖音/小红书/视频号视频提示词 |
| 广告短片 | 60 秒/90 秒品牌故事片的 AI 视频提示词 |
| 分集电视剧 | 支持多集、完结剧本的逐集紧凑版输出 |
| 个人创作者 | 用 Claude Code 快速生成可执行的视频制作包 |

---

## 📁 目录结构

```
ai-video-prompt-generator/
├── SKILL.md                    # Skill 主定义（触发条件、角色定位、操作步骤）
├── README.md                   # 本文件
├── assets/                     # 模板资源
│   └── *.docx                  # Word 文档模板
├── examples/                   # 输入/输出样例
│   ├── sample_script.md        # 样例剧本
│   └── sample_output.md        # 对应输出文档示例
├── references/                 # 规则定义（被 SKILL.md 引用）
│   ├── 15s-shot-rules.md       # 15 秒三段式镜头规则
│   ├── full-package-rules.md   # 全量生产包默认路由
│   ├── fusion-image-rules.md   # 融合生图规则
│   ├── iteration-repair-rules.md
│   ├── model-adapter-rules.md  # 模型与工具适配规则
│   ├── output-document-structure.md
│   ├── prompt-rules.md         # 提示词编写规则
│   ├── quality-checklist.md    # 质量检查清单
│   ├── scene-prompt-prefix.md  # 场景提示词统一前缀
│   ├── script-visualization-rules.md
│   ├── storyboard-rules.md     # 故事板规则
│   └── storyboard-to-video-rules.md
└── scripts/
    └── generate_docx.py        # Markdown/JSON 转 Word 文档的 Python 脚本
```

---

## 使用方法

### 在 Claude Code 中调用

确保该 Skill 已安装到 `.claude/skills/` 目录后，在 Claude Code 中：

```
你有什么分析或生成的，请把剧本发给我，我来生成完整的 AI 视频提示词包
```

或直接说：

```
帮我分析这个剧本，生成 AI 视频提示词生产包
```

Claude Code 会自动加载本 Skill 并按预设规则输出结构化 Word 文档。

### 单独使用生成脚本

```bash
# Markdown 输入
python3 scripts/generate_docx.py \
  --input output.md \
  --project "项目名称" \
  --outdir ./output

# JSON 输入
python3 scripts/generate_docx.py \
  --input output.json \
  --project "项目名称" \
  --outdir ./output

# 附加选项
python3 scripts/generate_docx.py \
  --input output.md \
  --project "项目名称" \
  --outdir ./output \
  --bundle-dir "项目名称" \
  --keep-source \
  --pdf
```

### 脚本参数

| 参数 | 说明 |
|------|------|
| `--input` | 输入的 Markdown 或 JSON 文件路径（必填） |
| `--project` | 项目名称，用于文件名（必填） |
| `--outdir` | 输出目录（默认当前目录） |
| `--bundle-dir` | 创建以项目命名的文件夹存放最终产出 |
| `--keep-source` | 保留输入的源 Markdown/JSON 文件 |
| `--pdf` | 同时导出 PDF（需安装 LibreOffice） |

---

## 依赖项

| 依赖 | 用途 | 安装方式 |
|------|------|---------|
| **python-docx** | 生成 Word 文档 | `pip install python-docx` |
| **LibreOffice** (可选) | PDF 导出 | `brew install libreoffice` |

---

## 输出示例

生成的 Word 文档包含：

1. **快速导航菜单** — 左侧目录式导航，可点击跳转
2. **新手执行路线图** — 8 步从角色资产到后期剪辑的执行顺序
3. **角色/道具/场景资产提示词** — 带操作卡、中文+英文提示词
4. **8 格故事板** — 关键帧 + 位置图 + 全景图
5. **镜头拆分表 & 关键帧** — 逐镜头首帧/中间帧/尾帧
6. **图生视频运动提示词** — 五段式可复制提示词
7. **声音/字幕/后期方案**
8. **封面提示词与三平台发布方案**

---

## 许可

本项目仅供学习和个人使用。

## 作者

- **protectYourHair** (2607643583@qq.com)

---

> **提示**：该 Skill 已安装的用户会通过 `.claude/skills/` 的软链接自动同步更新。修改后执行 `git pull` 即可获取最新版本。
