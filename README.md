# fanfan cover

给微信公众号和 X 长文章做高清封面。可单独安装，支持中文、英文和中英混排。需要能制作和查看图片、读取本地文件并运行 Python 的智能体。

## 安装

[下载 ZIP](https://github.com/edccyf-web/fanfanbot/archive/refs/heads/main.zip) · [查看技能规则](./fanfan-cover/SKILL.md)

在 Codex 里直接发送下面这句话。

> 请使用 skill-installer 安装 https://github.com/edccyf-web/fanfanbot/tree/main/fanfan-cover ，只安装 fanfan-cover，并检查 Python 3 和 Pillow 是否可用。

也可以解压 ZIP，将内层包含 SKILL.md 的 fanfan-cover 文件夹复制到用户主目录的 .agents/skills/ 下。已有同名版本时先备份，避免重复安装。重启 Codex 后调用。

尺寸校验依赖 Pillow。如未安装，在智能体使用的 Python 环境里运行以下命令。

```sh
python3 -m pip install Pillow
```

## 使用

附上文章，发送「用 $fanfan-cover 给这篇文章做公众号和 X 封面，保留原题」。

| 用途 | 输出像素 |
| --- | --- |
| 公众号横版 | 2350 × 1000 |
| 公众号方形 | 1600 × 1600 |
| X 文章 | 2500 × 1000 |

每张独立构图。设计时对比字体小样，检查中英字重、字距、基线和断行，再看原图与手机缩略图。脚本负责尺寸与局部差异检查，审美由设计智能体看图复核。

## 可选参考

可直接提供品牌原稿或 Pinterest 画板链接。长期使用可把自己的完整画板网址单独写入 ~/.config/fanfan-cover/board.txt。查看画板需要可用的浏览器或连接器与相应访问权限。未配置时可用文章和附件设计。无需安装 FAGI 套件。

安装包不含私人画板、品牌原稿、字体或第三方图片。请使用有权使用的素材。此技能仅制作文件，不会自动发布文章。
