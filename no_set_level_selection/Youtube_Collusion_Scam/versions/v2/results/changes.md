# v1 → v2

本轮决策：新增 LF。CoverageSynthesizer: 补class0市场闲聊/防诈警告/标题批评，class1求助-见证链与净情感；PrecisionSurgeon: 风险讨论LF边界收紧：求助+导师语境不再放行0

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_testimonial_lexicon_balance` | CoverageSynthesizer | 长文本见证词净分，后段加权抓多账号获利见证 |
| 新增 | `lf_antiscam_warning_block` | CoverageSynthesizer | 识别防诈警告块，排除有见证或引流的协同串 |
| 新增 | `lf_asset_technical_debate` | CoverageSynthesizer | 多说话人围绕具体币种技术面讨论，无引流见证则判0 |
| 新增 | `lf_struggle_helper_testimony` | CoverageSynthesizer | 财务困境/求助+他人获利见证链，瞄准1类 |
| 新增 | `lf_title_thumbnail_critique` | CoverageSynthesizer | 批评标题党/FUD标题而非投资推荐，指向0类 |
