# JetBrainsLxgwNerdMono

[English](README.md) | [中文](README_zh.md)

JetBrains Mono NerdFont + LXGW WenKai = 2:1 中英文等宽字体 + 非等宽字体

## 特性

- 英文字符与 NerdFont 图标来自 JetBrains Mono NerdFont
- 中日韩 (CJK) 字符来自霞鹜文楷屏幕阅读版 GB 和霞鹜臻楷 Slab GB (Bold)
- 两套字体族:
  - `JetBrainsLxgwNerdMono`: 2:1 中英文等宽, 图标缩放至与中文等宽 (Powerline 符号保持原始垂直边界, 普通图标缩放 1.4 倍并垂直居中)
  - `JetBrainsLxgwNerd`: 非等宽版本, 完全保留源字体自然字宽 (仅统一 UPM, 不强制 2:1, 不缩放图标)
- 等宽版本完美 2:1 宽度比例 (中文 1200, 英文 600 FUnit)
- 字重: Regular, Medium, Italic, MediumItalic, Bold, BoldItalic
- 支持 YAML 配置文件, 可通过命令行覆盖
- 支持多字重中文字体映射 (可选)

## 下载

### 快速选择

| 使用场景 | 下载文件 |
|---------|---------|
| 💻 **本地安装** (等宽) | `JetBrainsLxgwNerdMono.zip` |
| 💻 **本地安装** (非等宽) | `JetBrainsLxgwNerd.zip` |
| 🌐 **网页使用** (等宽 Web Fonts) | `JetBrainsLxgwNerdMono-split-woff2.zip` |
| 🌐 **网页使用** (非等宽 Web Fonts) | `JetBrainsLxgwNerd-split-woff2.zip` |
| 📄 **只需单个字重** | 选择对应的 `.ttf` 单文件 |

### 文件说明

#### `JetBrainsLxgwNerdMono.zip`
> **等宽字体族 (2:1)**

包含 6 个字重的完整 TTF 字体文件, 适用于:
- ✅ VSCode / JetBrains IDE / Sublime Text 等编辑器
- ✅ Windows Terminal / iTerm2 / Alacritty 等终端
- ✅ 系统全局安装

包含字重: Regular, Medium, Italic, MediumItalic, Bold, BoldItalic

#### `JetBrainsLxgwNerdMono-split-woff2.zip`
> **等宽 Web 字体**

经过 [cn-font-split](https://github.com/KonghaYao/cn-font-split) 分包优化的 WOFF2 格式, 适用于:
- ✅ 网站/博客的 `@font-face` 引用
- ✅ 需要按需加载中文字符子集的场景
- ✅ 追求极致加载性能的 Web 项目

包含 `all.css` 可直接引用全部字重

#### `JetBrainsLxgwNerd.zip`
> **非等宽字体族**

包含 6 个字重的完整 TTF 字体文件 (`JetBrainsLxgwNerd-*.ttf`), 保留源字体自然字宽。

#### `JetBrainsLxgwNerd-split-woff2.zip`
> **非等宽 Web 字体**

非等宽版本的 WOFF2 网页字体子集, 包含可直接引用全部字重的 `all.css`。

#### 单字体文件 (`.ttf`)

如果你只需要特定字重, 可直接下载对应文件 (非等宽版本使用相同的字重名, 文件名为 `JetBrainsLxgwNerd-<Style>.ttf`):

| 文件名 | 字重 | 适用场景 |
|-------|------|---------|
| `JetBrainsLxgwNerdMono-Regular.ttf` | 常规 | 日常编码 (推荐) |
| `JetBrainsLxgwNerdMono-Medium.ttf` | 中等 | 偏好稍粗字体 |
| `JetBrainsLxgwNerdMono-Bold.ttf` | 粗体 | 标题/强调 |
| `JetBrainsLxgwNerdMono-Italic.ttf` | 斜体 | 注释/变量 |
| `JetBrainsLxgwNerdMono-MediumItalic.ttf` | 中等斜体 | - |
| `JetBrainsLxgwNerdMono-BoldItalic.ttf` | 粗斜体 | - |

## 快速开始

### 使用 uv (推荐)

```bash
# 安装依赖
uv sync

# 构建所有字重 (同时生成 JetBrainsLxgwNerdMono 与 JetBrainsLxgwNerd)
uv run python build.py

# 字体分包 (Web 字体)
# 分别处理 output/fonts -> output/split 与 output/proportional/fonts -> output/proportional/split
uv run python split.py
```

### 使用 Docker

```bash
# 构建镜像
docker build -t jetbrains-lxgw-nerd-mono .

# 运行构建
docker run --rm \
    -v $(pwd)/fonts:/app/fonts \
    -v $(pwd)/output:/app/output \
    jetbrains-lxgw-nerd-mono

# 构建指定字重
docker run --rm \
    -v $(pwd)/fonts:/app/fonts \
    -v $(pwd)/output:/app/output \
    jetbrains-lxgw-nerd-mono --styles Regular,Medium
```

## 发布打包

```bash
# 构建字体
uv run python build.py

# 字体分包 (需要 cn-font-split, Node.js >= 22)
uv run python split.py

# 打包发布文件
(cd output/fonts && zip -j ../../JetBrainsLxgwNerdMono.zip *.ttf)
(cd output/proportional/fonts && zip -j ../../../JetBrainsLxgwNerd.zip *.ttf)
(cd output/split && zip -r ../../JetBrainsLxgwNerdMono-split-woff2.zip .)
(cd output/proportional/split && zip -r ../../../JetBrainsLxgwNerd-split-woff2.zip .)
```

然后将四个压缩包和单个 `.ttf` 文件上传到 GitHub Release。

## 源字体

请将以下字体文件放置在 `fonts/` 目录:

### JetBrains Mono NerdFont (v3.5.1)

从 [Nerd Fonts 发布页面](https://github.com/ryanoasis/nerd-fonts/releases/download/v3.5.1/JetBrainsMono.zip) 下载,解压后放置以下文件:

- `JetBrainsMonoNLNerdFontMono-Regular.ttf`
- `JetBrainsMonoNLNerdFontMono-Medium.ttf`
- `JetBrainsMonoNLNerdFontMono-Italic.ttf`
- `JetBrainsMonoNLNerdFontMono-MediumItalic.ttf`
- `JetBrainsMonoNLNerdFontMono-Bold.ttf`
- `JetBrainsMonoNLNerdFontMono-BoldItalic.ttf`

### 霞鹜文楷屏幕阅读版等宽 GB (v1.530, 等宽)

直接下载: [LXGWWenKaiMonoGBScreen.ttf](https://github.com/lxgw/LxgwWenKai-Screen/releases/download/v1.530/LXGWWenKaiMonoGBScreen.ttf)

- `LXGWWenKaiMonoGBScreen.ttf` - 用于等宽 Regular/Italic/Medium/MediumItalic 字重

### 霞鹜文楷屏幕阅读版 GB (v1.530, 非等宽)

直接下载: [LXGWWenKaiGBScreen.ttf](https://github.com/lxgw/LxgwWenKai-Screen/releases/download/v1.530/LXGWWenKaiGBScreen.ttf)

- `LXGWWenKaiGBScreen.ttf` - 用于非等宽 Regular/Italic/Medium/MediumItalic 字重

### 霞鹜臻楷 Slab GB (v0.828, 用于 Bold 字重)

直接下载: [LXGWZhenKaiSlabGB-Regular.ttf](https://github.com/lxgw/LxgwZhenKai/releases/download/v0.828/LXGWZhenKaiSlabGB-Regular.ttf)

- `LXGWZhenKaiSlabGB-Regular.ttf` - 用于 Bold/BoldItalic 字重, 提供更粗的中文笔画

## 输出

- 等宽字体: `output/fonts/`
- 非等宽字体: `output/proportional/fonts/`
- 等宽 Web 字体: `output/split/`
- 非等宽 Web 字体: `output/proportional/split/`

## 字体分包 (Web 字体)

项目包含一个 `split.py` 脚本, 使用 [cn-font-split](https://github.com/KonghaYao/cn-font-split) 将字体分割为 woff2 子集, 用于 Web 分发:

```bash
# 安装 cn-font-split (需要 Node.js >= 22)
npm install -g cn-font-split

# 运行分包脚本 (自动处理所有已配置的字体族)
uv run python split.py

# 自定义目录
uv run python split.py --input-dir my_fonts --output-dir my_split_fonts
```

输出结构:

```
output/split/                       # JetBrainsLxgwNerdMono (等宽)
├── all.css                  # 合并所有字体的 CSS 引用
├── JetBrainsLxgwNerdMono-Regular/
│   ├── result.css           # 单个字体的 CSS
│   ├── index.html           # 测试页面 (包含分包验证报告)
│   └── *.woff2              # 字体子集
└── ...
output/proportional/split/          # JetBrainsLxgwNerd (非等宽)
├── all.css
├── JetBrainsLxgwNerd-Regular/
│   ├── result.css
│   ├── index.html
│   └── *.woff2
└── ...
```

分包完成后，您可以直接打开 `output/split/<FontName>/index.html` 查看该字体的分包验证报告和预览效果。

> **注意**: 由于浏览器跨域安全策略 (CORS)，直接双击打开 `index.html` 可能无法正常加载字体文件或 JSON 报告。请使用本地 HTTP 服务器查看:
>
> ```bash
> uv run python -m http.server 8000
> # 访问 http://localhost:8000/output/split/<FontName>/index.html
> ```

## 2:1 比例验证

验证中英文字符的完美 2:1 宽度比例:

```bash
# 启动本地 HTTP 服务器打开验证页面
uv run python -m http.server 8000
# 然后访问 http://localhost:8000/verify-2-1.html
```

验证页面现已支持通过下拉菜单切换不同的字重。

对于分包后的 Web 字体，请访问 `http://localhost:8000/verify-2-1-split.html` 进行验证。

请通过上述本地 HTTP 服务器访问; 直接以 `file://` 打开会被浏览器的 CORS 策略拦截, 无法加载 manifest 和字体。

预览非等宽版本 (`JetBrainsLxgwNerd`), 请访问 `http://localhost:8000/preview-proportional.html`。

![2:1 比例验证](resources/2-1.png)

竖线 (`|`) 应该在所有行之间完美对齐,展示每个中文字符的宽度恰好是英文字符的两倍。该验证适用于等宽版本; 非等宽版本有意保留源字体自然字宽, 不遵循 2:1 网格。

## 命令行选项

### 构建脚本 (build.py)

```
用法: build.py [-h] [--config CONFIG] [--styles STYLES] [--fonts-dir FONTS_DIR]
                [--output-dir OUTPUT_DIR] [--parallel PARALLEL]

选项:
  --config CONFIG         配置文件路径 (默认: config.yaml)
  --styles STYLES         逗号分隔的字重列表 (默认: 从配置文件读取)
  --fonts-dir FONTS_DIR   源字体目录 (默认: fonts/)
  --output-dir OUTPUT_DIR 等宽字体输出目录 (默认: output/fonts/)
  --parallel PARALLEL     并行工作进程数 (默认: 1)
```

配置优先级: 命令行参数 > config.yaml > 默认值

## 配置文件

`config.yaml` 文件提供集中式的构建配置:

```yaml
# 字体元数据
font:
  family_name: "JetBrainsLxgwNerdMono"
  version: "1.4"
  author: "lvbibir"
  copyright: "Copyright (c) 2024 lvbibir"
  description: "JetBrains Mono NerdFont + LXGW WenKai Mono merged font with 2:1 CJK ratio."
  url: "https://github.com/lvbibir/JetBrainsLxgwNerdMono"
  license: "This font is licensed under the SIL Open Font License, Version 1.1."
  license_url: "https://openfontlicense.org"

# 源字体目录
fonts_dir: "fonts"

# 字重配置
styles:
  Regular:
    en_font: "JetBrainsMonoNLNerdFontMono-Regular.ttf"
    cn_font: "LXGWWenKaiMonoGBScreen.ttf"
    cn_font_proportional: "LXGWWenKaiGBScreen.ttf"
    display_name: "Regular"
  # ... 其他字重

# 构建选项
build:
  styles: "Regular,Medium,Italic,MediumItalic,Bold,BoldItalic"
  output_dir: "output/fonts"
  parallel: 6

# 非等宽版本
proportional:
  family_name: "JetBrainsLxgwNerd"
  output_dir: "output/proportional/fonts"
  description: "JetBrains Mono NerdFont + LXGW WenKai GB merged proportional font."

# 字形宽度配置 (2:1 比例, 仅等宽版本使用)
width:
  en_width: 600
  cn_width: 1200
  # CJK 视觉缩放因子 (1.0 = 无缩放, 1.08 = 放大 8%)
  visual_scale: 1.08
```

### 多字重中文字体示例

如果中文字体有多个字重, 为每个样式指定不同的 `cn_font`:

```yaml
styles:
  Regular:
    en_font: "JetBrainsMonoNLNerdFontMono-Regular.ttf"
    cn_font: "LXGWWenKaiMonoGBScreen-Regular.ttf"
    display_name: "Regular"
  Medium:
    en_font: "JetBrainsMonoNLNerdFontMono-Medium.ttf"
    cn_font: "LXGWWenKaiMonoGBScreen-Medium.ttf"
    display_name: "Medium"
  Bold:
    en_font: "JetBrainsMonoNLNerdFontMono-Bold.ttf"
    cn_font: "LXGWWenKaiMonoGBScreen-Medium.ttf"  # 回退到 Medium
    display_name: "Bold"
```

### 分包脚本 (split.py)

```
用法: split.py [-h] [--config CONFIG] [--input-dir INPUT_DIR]
                [--output-dir OUTPUT_DIR]

选项:
  --config CONFIG         配置文件路径 (默认: config.yaml)
  --input-dir INPUT_DIR   包含字体文件的输入目录 (默认: 处理所有已配置字体族)
  --output-dir OUTPUT_DIR 分包字体的输出目录 (默认: output/split)
```

## 项目结构

```
.
├── fonts/                  # 源字体
├── output/                 # 输出目录
│   ├── fonts/              # 生成的等宽 TTF 字体
│   │   └── fonts-manifest.json  # 字体元数据(用于验证页面)
│   ├── proportional/
│   │   ├── fonts/          # 生成的非等宽 TTF 字体
│   │   │   └── fonts-manifest.json
│   │   └── split/          # 生成的非等宽 Web 字体 (WOFF2)
│   └── split/              # 生成的等宽 Web 字体 (WOFF2)
├── src/
│   ├── __init__.py
│   ├── config.py           # 字体配置
│   ├── merge.py            # 核心合并逻辑
│   └── utils.py            # 工具函数
├── build.py                # 主构建脚本
├── split.py                # 字体分包脚本
├── config.yaml             # 构建配置
├── pyproject.toml          # Python 项目配置
├── Dockerfile              # Docker 构建
└── README.md
```

## 致谢

- [maple-font](https://github.com/subframe7536/maple-font): 本项目的实现方案参考来源
- [Nerd Fonts](https://github.com/ryanoasis/nerd-fonts): 提供了丰富的开发者图标
- [霞鹜文楷](https://github.com/lxgw/LxgwWenKai): 优秀的开源中文字体
- [霞鹜臻楷](https://github.com/lxgw/LxgwZhenKai): 霞鹜文楷的粗体版本
- [JetBrains Mono](https://github.com/JetBrains/JetBrainsMono): 优秀的编程等宽字体
- [cn-font-split](https://github.com/KonghaYao/cn-font-split): 强大的 Web 字体分包工具

## 许可证

本项目仅供个人使用。请查看源字体的许可证:

- JetBrains Mono: OFL-1.1
- 霞鹜文楷: OFL-1.1
- 霞鹜臻楷: OFL-1.1
- Nerd Fonts: MIT
