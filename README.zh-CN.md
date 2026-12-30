# 技能集

[English](README.md) · **中文**

这是 Comet815 实际做事时用的方法和技能。它们不是先有一套分类再填出来的；每一条都来自一件必须做对的事：开工前在入口理清，执行时分片，做完让没参与产出的人去核，说出口的数字有人数过。

共同的方法论在：[中文（定稿）](docs/methodology.zh-CN.md) · [English](docs/methodology.en.md)。方法论全文双语；中英文有出入时，以中文为准。

## 这里有什么

`skills/` 下每个目录是一项技能：一份 `SKILL.md`，开头是机器可读的 YAML frontmatter（`name`、`description`），后面是正文。技能保持各自的写作语言；全文双语的是方法论。

| 技能 | 做什么 | 署名 | 授权 |
|---|---|---|---|
| [`joe-workflow`](skills/joe-workflow/SKILL.md) | 理清、执行、验收：给委托工作用的双轨工作流。低风险、可逆的走轻轨；重活按全套入口理清。 | Comet815（自家原创） | MIT |
| [`enough-trigger`](skills/enough-trigger/SKILL.md) | 够用 · Enough Trigger（E.T.）：给写代码的代理设的三道拦——动手前、写作中、交付前。校验、明确要求和留证的成本不归它砍。 | Comet815（自家原创） | MIT |
| [`agent-toothbrush`](skills/agent-toothbrush/SKILL.md) | agent牙刷：给中文稿子去 AI 味。查出套路句，分出轻重，只在白名单内改写，再复测。 | Comet815（自家原创） | MIT |
| [`ito-code`](skills/ito-code/SKILL.md) | ito code（糸）：用前端代码一帧一帧出片。方法之外带一个[可运行完整包](skills/ito-code/README.md)：模板、渲染脚本、示例、验收清单。 | Comet815（自家原创） | MIT |
| [`verify-live-claims`](skills/verify-live-claims/SKILL.md) | 会变的或转述来的事实，先自己去实时原始出处核对再开口；够不着的标未核。 | Comet815（自家原创） | MIT |
| [`delegated-submission-integrity`](skills/delegated-submission-integrity/SKILL.md) | 把批准过的包冻成一份；经别人或工具提交时只交这一份，事后拿目标系统的实际记录对照，再报已提交。 | Comet815（自家原创） | MIT |
| [`multi-surface-string-sweep`](skills/multi-surface-string-sweep/SKILL.md) | 要删掉或改名一个字符串，先列全它可能出现的所有表面，逐处改完再搜一遍，数清还剩几处。 | Comet815（自家原创） | MIT |
| [`untrusted-attachment-inspection`](skills/untrusted-attachment-inspection/SKILL.md) | 陌生附件只下载、不打开；在隔离环境里离线当文本看，先报告它是什么，别让它进使用者的正常环境。 | Comet815（自家原创） | MIT |
| [`pixel-art-sprite-frames`](skills/pixel-art-sprite-frames/SKILL.md) | 产出或验收像素精灵帧：只准整数倍缩放，确实逐帧看图、对量出来的几何，项目自己的像素口径留作设置。 | Comet815（自家原创） | MIT |

九项都是 Comet815 自家内容，在 Joe 主持下由自家团队（包括 AI 协作伙伴）起草、复核和定稿，不是第三方技能文本的译本或改写。仓内不随附任何上游技能。

## 授权

本仓原创内容采用 MIT 许可证，© 2026 Comet815。完整条款见 [LICENSE](LICENSE)。下面致谢的第三方项目不在本仓内，其内容、名称与许可仍归各自作者。

## 启发与出处

这里只列启发过我们的上游项目。仓内不含它们的说明文本、模板、代码、示例、规则名录或实测数字。

- [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) — MIT。它先问「要不要做」的克制思路启发了 `enough-trigger`。够用是按我们自己的三个拦截时点重写的原创文本，没有复刻上游的规则或措辞。
- [sarpstar/cinecode](https://github.com/sarpstar/cinecode) — MIT。与 `ito-code` 同属「用代码做片子」的大方向。这里的方法和可运行包由我们自己的流水线和交付记录写成，没有收录上游的文本、模板或实现。
- [larashero3-dotcom/lieflat-less-ai-tone](https://github.com/larashero3-dotcom/lieflat-less-ai-tone) — CC BY-NC 4.0。只启发了 `agent-toothbrush` 的功能方向：检查、分级、改写、复测。它的正文、示例、实测数字、分类和规则命名都没有搬进本仓，上游本身也不在本仓内。

## 相关工作：AuditX

AuditX 把同一个问题用在代码审查上：一个结论能不能由生产者之外的人独立核过？本仓与公开的 AuditX 工具同属一个团队，但是彼此独立的项目。

- [auditx-verifier](https://github.com/Comet815/auditx-verifier) — 给带签名和哈希链的审查账本做独立复核的验证器。
- [auditx-ocr-bridge](https://github.com/Comet815/auditx-ocr-bridge) — 把 OCR 审查输出接成可复核的审查账本事件。
