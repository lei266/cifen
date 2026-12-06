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

## 本地运行

```bash
python3 -m http.server 8000   # 打开 http://localhost:8000
```

## 迭代方法

见 [docs/GEPA.md](docs/GEPA.md)：按可学性评分表反思每一版，保留帕累托最优的改动。

## License

代码 MIT。词表数据沿用 ECDICT 的 MIT 许可。
