# Seven 风格排版规范

> 公众号头图、文章配图、排版的统一规范。
> 所有图片产出为 HTML 文件，浏览器打开后点击下载按钮导出 PNG。

---

## 一、排版（Markdown → 公众号 HTML）

使用 md-formatter 排版工具，Seven 主题：

```bash
cd "$MD_FORMATTER_DIR"
python3 md2wechat_formatter.py [文章路径] --theme seven --font-size medium -o [输出HTML路径]
```

> `$MD_FORMATTER_DIR` 需在 `local/.env` 或环境变量中配置。

产出 `_preview.html`，浏览器打开 → 全选复制 → 粘贴到公众号编辑器。

---

## 二、公众号头图（HTML 可下载）

### 尺寸

- 主头图：`900 x 383 px`（2.35:1），2x 导出 `1800 x 766`
- 次头图：从主图中心裁出 `200 x 200` 正方形

### 设计规范

- **背景**：炭灰暗底 `#333333`，带微弱径向渐变纹理
- **主标题**：不超过 15 字，净白 `#FAFAFA`，72px，font-weight 900，居中
- **副标题**：20px，`rgba(255,255,255,0.5)`，主标题下方
- **产品名/关键词**：暖橙 `#FF8C42`，带暖橙边框框住，居中
- **品牌角标**：左上角 Seven logo + 文字
- **底部标签**：右下角，小字标签（工具名、特性），`rgba(255,255,255,0.35)`
- **装饰元素**：左右两侧可放低透明度（0.12）的主题相关 SVG 图标

### HTML 结构

```html
<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<style>
  * { margin: 0; padding: 0; box-sizing: border-box; }
  body { background: #111; display: flex; flex-direction: column; align-items: center; padding: 70px 20px 80px; }
  .cover { width: 900px; height: 383px; position: relative; overflow: hidden; border-radius: 8px; }
  .bg-dark { position: absolute; inset: 0; background: #333333; }
  .bg-dark::after {
    content: ''; position: absolute; inset: 0;
    background:
      radial-gradient(circle at 80% 15%, rgba(255,255,255,0.03) 0%, transparent 50%),
      radial-gradient(circle at 20% 85%, rgba(0,0,0,0.08) 0%, transparent 50%);
  }
  .content { position: absolute; inset: 0; display: flex; flex-direction: column; align-items: center; justify-content: center; z-index: 2; }

  .toolbar {
    position: fixed; top: 0; left: 0; right: 0; z-index: 100;
    background: rgba(17,17,17,0.95); backdrop-filter: blur(10px);
    border-bottom: 1px solid rgba(255,255,255,0.1);
    padding: 12px 20px; display: flex; align-items: center;
    justify-content: center; gap: 12px;
  }
  .toolbar .btn {
    background: #333333; color: #FAFAFA; border: none;
    padding: 10px 24px; border-radius: 8px; font-size: 14px;
    font-weight: 600; cursor: pointer;
  }
  .toolbar .btn.accent { background: #FF8C42; }
  .toolbar .btn:hover { opacity: 0.85; }
</style>
</head>
<body>

<div class="toolbar">
  <button class="btn accent" onclick="downloadCover('main')">下载头图 (900×383)</button>
  <button class="btn" onclick="downloadCover('secondary')">下载次图 (200×200)</button>
  <span id="progress" style="color:rgba(255,255,255,0.5);font-size:13px;"></span>
</div>

<div class="cover" id="cover-main">
  <div class="bg-dark"></div>
  <div class="content">
    <!-- 品牌角标（左上角） -->
    <!-- 主标题 + 副标题 + 产品名 -->
    <!-- 底部标签（右下角） -->
  </div>
</div>

<script src="https://cdn.jsdelivr.net/npm/html2canvas-pro@2.0.2/dist/html2canvas-pro.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/file-saver@2.0.5/dist/FileSaver.min.js"></script>
<script>
const SCALE = 2;
const progress = document.getElementById('progress');

function canvasToBlob(c) { return new Promise(r => c.toBlob(r, 'image/png')); }

async function downloadCover(type) {
  const cover = document.getElementById('cover-main');
  progress.textContent = '渲染中...';

  const canvas = await html2canvas(cover, {
    scale: SCALE, useCORS: true, backgroundColor: null,
    width: 900, height: 383, logging: false
  });

  if (type === 'main') {
    const blob = await canvasToBlob(canvas);
    saveAs(blob, '封面-900x383.png');
    progress.textContent = '头图已下载';
  } else {
    const crop = document.createElement('canvas');
    const size = 200 * SCALE;
    crop.width = size; crop.height = size;
    const ctx = crop.getContext('2d');
    const sx = (canvas.width - size) / 2;
    const sy = (canvas.height - size) / 2;
    ctx.drawImage(canvas, sx, sy, size, size, 0, 0, size, size);
    const blob = await canvasToBlob(crop);
    saveAs(blob, '封面-200x200.png');
    progress.textContent = '次图已下载';
  }
}
</script>
</body>
</html>
```

下载脚本：用 `html2canvas` 渲染 cover div，SCALE=2，主图直接导出，次图从中心裁正方形。CDN 脚本（html2canvas + FileSaver）必须在 `</body>` 前引入。

---

## 三、文章配图（HTML 可下载）

### 尺寸

- 宽度固定 `800px`，高度按内容 `380-500px`
- 导出 2x（`1600px` 宽）

### 设计规范

- **暗底页和浅底页交替出现**
- 暗底：`#333333` 背景，净白文字
- 浅底：`#FAFAFA` 背景，炭灰文字
- 每张图左上角品牌角标，右下角页码 `N/N`
- 每张图顶部有 section-tag 标签（英文大写，letter-spacing: 2px）
- 暖橙仅用于：强调数字、标签分类名、关键箭头

### 常用配图类型

| 类型 | 适用场景 | 布局 |
|------|---------|------|
| 流程图 | 展示 Pipeline / 工作流 | 横向箭头连接的卡片行 |
| 对比图 | A vs B | 左右双栏，暗/浅对比 |
| 链路图 | 从输入到产出的完整路径 | 横向大卡片 + 箭头 |
| 网格卡片 | 分类展示多个项目 | 3列 grid，炭灰小卡片 on 浅底 |
| 星级评分 | 适配度 / 推荐度 | 列表行，左侧星级右侧说明 |

### HTML 结构

```html
<body>

<div class="toolbar">
  <button class="btn accent" onclick="downloadAll()">全部下载 (ZIP)</button>
  <button class="btn" onclick="downloadOne()">下载当前</button>
  <span class="progress" id="progress"></span>
</div>

<div class="slide-label">配图 1 · 放在「xxx」之后</div>
<div class="slide" style="height:420px;">
  <div class="bg-dark"></div>  <!-- 或 bg-light -->
  <div class="brand light"></div>  <!-- 或 brand dark -->
  <div class="page-num light">1/N</div>
  <div class="content">
    <div class="section-tag on-dark">ENGLISH TAG</div>
    <div class="title-dark" style="font-size:22px;">中文标题</div>
    <!-- 具体内容 -->
  </div>
</div>

<script src="https://cdn.jsdelivr.net/npm/html2canvas-pro@2.0.2/dist/html2canvas-pro.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/jszip@3.10.1/dist/jszip.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/file-saver@2.0.5/dist/FileSaver.min.js"></script>
<script>
const SCALE = 2;
async function renderSlide(s) {
  return html2canvas(s, { scale: SCALE, useCORS: true, backgroundColor: null, width: 800, height: s.offsetHeight, logging: false });
}
function canvasToBlob(c) { return new Promise(r => c.toBlob(r, 'image/png')); }

async function downloadAll() {
  const slides = document.querySelectorAll('.slide');
  const progress = document.getElementById('progress');
  const zip = new JSZip();
  for (let i = 0; i < slides.length; i++) {
    progress.textContent = `渲染第 ${i+1}/${slides.length} 张...`;
    const canvas = await renderSlide(slides[i]);
    zip.file(`配图-${String(i+1).padStart(2,'0')}.png`, await canvasToBlob(canvas));
  }
  progress.textContent = '打包中...';
  saveAs(await zip.generateAsync({type:'blob'}), '配图-全部.zip');
  progress.textContent = `${slides.length} 张已下载`;
}

async function downloadOne() {
  const slides = document.querySelectorAll('.slide');
  const vc = window.innerHeight / 2;
  let idx = 0, min = Infinity;
  slides.forEach((s,i) => {
    const d = Math.abs(s.getBoundingClientRect().top + s.offsetHeight/2 - vc);
    if (d < min) { min = d; idx = i; }
  });
  const canvas = await renderSlide(slides[idx]);
  saveAs(await canvasToBlob(canvas), `配图-${String(idx+1).padStart(2,'0')}.png`);
}
</script>
</body>
```

下载脚本用 `html2canvas` 渲染每个 `.slide`，打包为 ZIP。每张图命名 `配图-序号-描述.png`。CDN 脚本（html2canvas + JSZip + FileSaver）必须在 `</body>` 前引入。

### 配图命名和位置标注

每张 `.slide` 上方必须有 `.slide-label` 标注：
```
配图 N · 放在「文章中的哪个小节」之后
```

---

## 四、视觉组件速查（暗底版）

### 品牌角标 SVG

```html
<svg viewBox="0 0 32 32" fill="none">
  <circle cx="16" cy="16" r="14" stroke="rgba(255,255,255,0.4)" stroke-width="1.8" fill="none"/>
  <text x="16" y="22" text-anchor="middle" font-family="system-ui,sans-serif" font-size="20" font-weight="800" fill="#FF8C42">7</text>
</svg>
```

浅底版：将 `rgba(255,255,255,0.4)` 替换为 `rgba(51,51,51,0.3)`。

### Section Tag

```html
<div style="display:inline-block;font-size:11px;font-weight:700;letter-spacing:2px;padding:4px 12px;border-radius:4px;background:rgba(255,255,255,0.08);color:rgba(255,255,255,0.5);">PIPELINE</div>
```

### 流程卡片

```html
<div style="width:110px;height:80px;border-radius:10px;background:rgba(255,140,66,0.15);display:flex;flex-direction:column;align-items:center;justify-content:center;border:1.5px solid rgba(255,140,66,0.3);">
  <div style="font-size:13px;font-weight:800;color:#FAFAFA;">标题</div>
  <div style="font-size:10px;color:rgba(255,255,255,0.4);margin-top:4px;">说明文字</div>
</div>
```

箭头：`<div style="color:rgba(255,255,255,0.25);font-size:20px;padding:0 8px;">→</div>`

### 大数字

```html
<div style="font-size:64px;font-weight:900;color:#FF8C42;">22</div>
<div style="font-size:22px;font-weight:800;color:#FAFAFA;">个 Skill</div>
```

### 信息行

```html
<div style="display:flex;align-items:center;gap:10px;margin-bottom:14px;">
  <div style="width:6px;height:6px;border-radius:50%;background:#FF8C42;flex-shrink:0;"></div>
  <div style="font-size:13px;color:rgba(255,255,255,0.8);">内容文字</div>
</div>
```

---

## 五、色板速查

| 名称 | 色值 | 用途 |
|------|------|------|
| 炭灰主色 | `#333333` | 暗底背景、正文 |
| 净白底 | `#FAFAFA` | 浅底背景 |
| 暖橙 | `#FF8C42` | 强调色（仅点睛：数字、箭头、标签名、边框） |
| 半透白 | `rgba(255,255,255,0.5)` | 暗底上的品牌名 |
| 半透灰 | `rgba(51,51,51,0.4)` | 浅底上的品牌名 |
| 中灰 | `#888888` | 次要文字 |
| 深灰 | `#2A2A2A` | 更深背景 |
| 淡橙底 | `#FFF3E8` | 特色卡片底 |

**比例法则**：炭灰 60% : 暖橙 10% : 净白 30%

---

## 六、CDN 依赖

所有下载功能用这三个库：

```html
<script src="https://cdn.jsdelivr.net/npm/html2canvas-pro@2.0.2/dist/html2canvas-pro.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/jszip@3.10.1/dist/jszip.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/file-saver@2.0.5/dist/FileSaver.min.js"></script>
```
