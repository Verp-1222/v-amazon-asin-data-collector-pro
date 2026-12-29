# Listing 检查 Pro

**[V · Verp Skills](https://github.com/Verp-1222/v-amazon-asin-data-collector-pro)**  
作者 Verp · *Turn Experience into Intelligence.*

[中文](README.md) · [English](README.en.md)

Listing 检查 Pro — 确认站点和父子映射，父体记录排名和评分；逐子体核对价格、优惠券、库存与跟卖，按日期对比；生成变动简报和 HTML 看板，获准后才写飞书与安排推送

## 适用场景

适合多变体运营人员。不适合希望跳过「确认站点和父子映射，父体记录排名和评分」直接拿到可靠结论的人。

## 解决的问题与输出

逐子体核对价格、优惠券、库存与跟卖，按日期对比 → 生成变动简报和 HTML 看板，获准后才写飞书与安排推送

据作者统计，Listing 检查系列在小红书 Skill 平台已有 200+ 人使用。该数据涵盖早期版本。

## 实跑示例 · 三天的父子 ASIN 报告

![Python 读取模拟 CSV 后生成的中文看板](demo/report-zh.png)

这是在 Edge 打开 [Python 生成的报告](demo/report-zh.html) 后截取的画面。输入为模拟的美国站数据。下载仓库后双击 HTML 即可查看，不需要登录。

**今天先看哪个变体？** 6 月 18 日，父体大类排名从 1,460 升到 1,240，前进 220 位，评论增加 8 条。不能由此断定两个子体都表现良好。

- **绿色款先查库存。** 标价连续三天为 $27.99，库存从正常变为偏低。需要结合实际可售数量决定是否补货。
- **蓝色款再查促销。** 标价从 $26.99 降至 $24.99，新增 10% 优惠券。两款标价相差 $3.00，未假定所有买家都有领券资格。

## Python 数据连接器 · 本地 CSV 模式

[查看脚本](demo/demo.py) · [父体快照](demo/parent.csv) · [子体快照](demo/variants.csv)

在解压后的仓库根目录运行，使用 Python 3.10+ 标准库，无需安装其他依赖。

```sh
python demo/demo.py zh
```

打开 `demo/report-zh.html`。脚本每次都会重新生成同名报告。可将子体表最后一天 GREEN 的 price 改成 26.99，保存并重跑，刷新后价差应为 $2.00。

| 输入 | 一行代表什么 | 如何核对 |
| --- | --- | --- |
| parent.csv | 一个父体一天的排名、星级和评论 | 连续三天，排名数值越小越好 |
| variants.csv | 一个子体一天的标价、优惠券和库存 | 按父体、日期和子体匹配，缺行或重复会报错 |

离线脚本只支持示例结构（DEMO-P、BLUE、GREEN，美元标价，优惠券填百分数，库存填 OK 或 LOW）。它演示读取、校验、比较和输出，不连接 Amazon 或飞书。实际采集由 Skill 配合浏览器完成，推送需另行授权。

## 安装

下载并解压仓库 ZIP，将完整的 [zh/amazon-asin-data-collector-pro-zh](./zh/amazon-asin-data-collector-pro-zh/SKILL.md) 文件夹复制到个人技能目录 ~/.agents/skills/，重启 Codex。

需要支持 SKILL.md 的助手。 实时调研需要浏览器及站点访问权限。 飞书与定时功能需要额外连接和授权。

## 使用示例

> $amazon-asin-data-collector-pro-zh 用以下模拟信息演示相关环节，不联网。同一父体蓝色 $24.99，绿色 $27.99

预期要点 · 绿色贵 $3.00

## 工作流程

1. 确认站点和父子映射，父体记录排名和评分
2. 逐子体核对价格、优惠券、库存与跟卖，按日期对比
3. 生成变动简报和 HTML 看板，获准后才写飞书与安排推送

## 目录

`example.md` · `LICENSE.md` · `SKILL.md` · `workflow.md`

## 注意事项

仅使用有权处理的材料。示例已模拟，真实输出须人工复核，勿上传凭证或个人资料。

## 作者与许可

[Verp](https://github.com/Verp-1222) · [LICENSE](LICENSE.md) · 个人自用免费，团队部署与再分发须另获许可。
