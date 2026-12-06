# 词分 · cifen

免费、开源的雅思核心词汇领读与自测页面。纯静态，可直接用 GitHub Pages 部署。

- **4,768 个词**：ECDICT 中标注 `ielts` 的词，去掉变形重复，按词频由高到低分成 40 词一个单元。
- **领读**：语速 0.7–1.2x、每词 1–3 遍、间隔 0–3 秒（3 秒留给跟读），主词后接常用变形。
- **自测**：先看词回想，再揭晓；没想起的本轮末尾重来，想起两次自动标「已会」。
- **遮挡**：一键遮中文 / 遮音标，点一下单个揭开。
- 英音 / 美音切换；每词一键打开 Cambridge Dictionary 原页。
- 进度只存在浏览器本地。

## 数据与许可（只用免费、合规的内容）

| 内容 | 来源 | 许可 |
|---|---|---|
| 词表、释义、音标、变形、柯林斯星级 | [ECDICT](https://github.com/skywind3000/ECDICT) | MIT |
| 真人发音 | [Free Dictionary API](https://dictionaryapi.dev/) 返回的 Wikimedia Commons 录音，运行时链接，不入库 | 各文件 CC 许可 |
| 备用发音 | 浏览器自带朗读（Web Speech API） | — |
| 剑桥词典 | 只做外链，不存储、不转载其音频 | — |

注意：ECDICT 的 `ielts` 标签不是官方词表（雅思没有官方词表）。音标为 ECDICT 原记法，部分为旧式符号。

## 精读台（reader/）

打开 `reader/` 或页面右上角「精读台 →」。一篇文章按 词 → 句 → 段 → 篇 精读：

- **语境习词**：先读，卡住再点词；点词出中文释义、音标和发音，可加入生词本或设为关键词（离线词典 24,779 词）。
- **每段**：关键词 ≤3（最多 5）、段落标题、简译 / 随笔、复述、语法应用、逻辑关系（叙述 / 描述 / 论述 / 分类 / 对比 / 因果）。
- **每节**：一两句总结；「导图」视图把你写的标题和关键词自动长成一棵树，复述全文后再对照参考图。
- **原音跟读**：有录音的读本，点「🎧 原音」从该段播放，0.75–1.25 倍速、单段循环、跟读自动滚动，空格键暂停。
- **生词**：领读（每词 1–3 遍，可留跟读间隔）和自测。
- **导入自己的材料**：粘贴正文即可；也可导入读本 JSON、录音、对齐文件和参考导图图片。全部只存在你的浏览器里，不上传。没有对齐文件时，播放录音并在每段开头点「📍 从这里开始」手动打点。
- 示例：霍布斯《利维坦》第 13 章（1651 年原文）配 LibriVox 朗读，14 段已逐段对齐。

### 用脚本准备读本和对齐录音

```bash
# txt / docx -> 读本 JSON（段落之间空一行，单独一行的短句当小节标题）
python3 scripts/reader_build.py text my.txt --id my-text --title "My text" --lang en -o my-text.json
# 录音按段对齐（本地运行，需要 ffmpeg 和 pip install faster-whisper numpy）
python3 scripts/reader_build.py align my-text.json part1.mp3 part2.mp3 -o my-text.audio.json
```

请只公开你有权分享的文本和录音；教材原文和课程录音通常不能公开再发布，留在本地导入即可。

### 精读台数据来源

| 内容 | 来源 | 许可 |
|---|---|---|
| 离线释义 `data/gloss.json` | ECDICT，`scripts/build_gloss.py` 生成 | MIT |
| 示例文本 | Thomas Hobbes, *Leviathan* (1651), Ch. XIII，[Project Gutenberg #3207](https://www.gutenberg.org/ebooks/3207) | 公有领域 |
| 示例录音 | [LibriVox: Leviathan, Books I and II](https://archive.org/details/leviathan_1_2_0802_librivox) 第 13 章，转为 40 kbps 单声道 | 公有领域 |

## 本地运行

```bash
python3 -m http.server 8000   # 打开 http://localhost:8000
```

## 迭代方法

见 [docs/GEPA.md](docs/GEPA.md)：按可学性评分表反思每一版，保留帕累托最优的改动。

## License

代码 MIT。词表数据沿用 ECDICT 的 MIT 许可。
