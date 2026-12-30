---
name: agent-toothbrush
description: agent牙刷 — a de-AI-flavour pass for Chinese prose. Detects the stock patterns that make generated Chinese text read as generated (formulaic openings, reversal rhetoric, empty parallelism, slogan endings), grades each finding, rewrites only inside a whitelist that protects facts, terms and the author's own phrases, then re-checks. Use when the user asks to polish Chinese writing, remove AI flavour, or review a draft before publication. Do not use on code, legal/contractual text where wording is fixed, or text the user wrote themselves and only wants proofread.
---

# agent牙刷

> 出处说明：本技能按功能清单自写，与同类上游保持最远距离——只借「检查、分级、改写、复测」这层功能结构，正文、示例与规则命名均为自家原创，未拷贝任何上游文本、示例或分级名录（上游链接见仓库 README「启发与出处」）。

AI 写的中文有一股稳定的味道：结构太齐、转折太勤、形容词成串、结尾必升华。读者说不出哪句错，就是一眼认出。这把牙刷干四件事：查、报、刷、验。

## 一、查：四类症状

逐段读，标出命中下面四类的地方（一段可多标）：

1. **骨架感**：开头先垫一段「随着……的发展」式背景；段落长度惊人地均匀；每段都以一句总结收尾，像课件提纲。
2. **转折癖**：靠「不是……而是……」「不在于……在于……」这类对举句式推进论证，一篇出现三次以上就是流水线味；还有动不动「值得注意的是」「需要指出的是」当前置提示。
3. **词藻通胀**：形容词和副词成串（璀璨、熠熠、深刻地、全面地）；抽象大词顶替具体说法（赋能、生态、格局、闭环满天飞，正文却没有一个具体数字和人名）；四字短语连成排比，气势有余，信息为零。
4. **收尾升华**：结尾突然拔高到时代、未来、征程的尺度，与正文谈的具体事情脱节；或者用一句口号式短句强行收束。

## 二、报：先分级，只报不抢改

把命中处按影响分三等，列成清单先给作者看：

- **刺眼**：整段命中或同一症状反复出现，读者第一眼就会出戏的。
- **有味**：单处命中，不细看看不出，但累积起来会腻的。
- **存疑**：可能是作者本人的风格，也可能是机器味——这类只报不动，等作者认领。

报告只写三件事：命中在哪、属于哪类、为什么像机器写的。不许在报告里顺手把改法写死，那是下一步的事。

## 三、刷：白名单内改写

改写只许动表达，不许动事实。白名单是边界：

- **可动**：句式（长句拆短、对举改直陈）、连接词、形容词密度、段落顺序里纯修辞的部分、收尾的尺度。
- **不动**：数字、日期、人名、机构名、专有名词、引文、作者明确说过要保留的原话。动了任何一项，这次刷洗作废，重来。
- **改法偏好**：直陈优先于对举；具体名词优先于抽象大词；一句说完就停，不补总结句；结尾落回正文谈的那件具体事，不升华。

## 四、验：复测与交回

- 改完通读一遍，按第一步的四类再查一次：旧症状消了没有，有没有刷出新症状（最常见的是把通胀刷成了干瘪——短句连成电报体，那是另一种机器味）。
- 把改动清单和原文对照交回：改了哪几处、各属哪类、事实项零改动。作者没点头的部分保持原样。
- 作者本人的怪癖和口头禅是风格，不是症状。刷牙刷的是垢，不是牙。
