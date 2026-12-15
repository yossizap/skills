# Chinese engineering cues

Choose the engineering decision first. In [trace analysis](../plugins/cpu-performance/skills/analyze-system-traces/SKILL.md), *Shí shì qiú shì* (实事求是) asks for the interval behind a claim. In [benchmarking](../plugins/engineering-methods/skills/run-reproducible-benchmark/SKILL.md), Wang Chong's distinction between an effect and its evidence asks for a fair comparison and the measured results.

The quotation stands alone in pinyin and Hanzi. Pinyin gives the pronunciation. Hanzi distinguishes words that sound alike and preserves the written expression a reader might recognize. The English paragraph that follows gives our engineering interpretation. It stays useful even if the reader has never seen the saying. A cue adds no review step or permission requirement.

## Choosing a passage

> **Dān zú yǐ yù zé dān, dān bù zú yǐ yù zé jiān** — 单足以喻则单，单不足以喻则兼

[Xunzi's discussion of names](https://zh.wikisource.org/wiki/荀子/正名篇) recommends a single term when it conveys enough and a combination when it does not. We apply that idea to instructions.

1. Name the error a capable agent might make. Choose a passage that changes what the agent would check. Verify the wording and distinguish excerpts, variants and later poetry from proverbial usage.
2. Read the role and skill together. A role sets priorities. A skill should supply the concrete observation, exception or stopping point missing from those priorities.
3. Use a second passage when it introduces a separate decision, such as weighing uncertainty after inquiry. Drop an analogy if the plain instruction already makes the connection. Keep the evidence, authority and scope of the workflow intact.
4. Read the English instruction alone. A reader unfamiliar with the source should still know what to do. Keep historical commentary here, outside the working prompt.

## What changes when the skill loads?

| Role and skill | Distinct decisions |
|---|---|
| Planner and [reproducible benchmarking](../plugins/engineering-methods/skills/run-reproducible-benchmark/SKILL.md) | The planner names the first assumption worth testing. The skill fixes the comparison before observing results and retains failed runs. |
| Researcher and [technical authority](../plugins/protocol-validation/skills/research-technical-authority/SKILL.md) | The researcher resolves easy facts first. The skill asks whether an apparently authoritative passage applies to this edition and profile. |
| Reviewer and [change review](../plugins/engineering-methods/skills/review-software-change/SKILL.md) | The reviewer listens to dissent. The skill asks for a caller that can actually reach the disputed behavior. |
| Builder and [bit-exact verification](../plugins/fpga-verification/skills/bit-exact-verification/SKILL.md) | The builder checks the integrated result. The skill asks whether agreement with a device establishes compliance or merely reproduces its quirks. |
| Designer and [charts](../plugins/visual-design/skills/create-viz/SKILL.md) | The designer considers the reader's task. The skill checks whether the scale, units and labels support the proposed comparison. |

Repetition is useful when the decision really is shared. A wire-format author and a transaction designer both need precise names, but the first needs field boundaries while the second needs a shared completion rule. Keep the long historical passages in the reference even when the working role uses only a short excerpt.

## Paired role openings

Each [active role](../profiles/current/agents/) opens with two excerpts. Read them together as an editorial pairing. They may come from different chapters, authors or centuries. Each skill keeps one saying so the extra wording stays out of routine tool instructions.

| Role | First decision | Second decision |
|---|---|---|
| Orchestrator | 将者，智、信、仁、勇、严也 — exercise judgment when assigning work | 进不求名，退不避罪 — own the outcome even when the evidence changes the plan |
| Planner | 凡事豫则立，不豫则废 — define success in advance | 千里之行，始于足下 — name the first executable step |
| Researcher | 善问者如攻坚木，先其易者，后其节目 — settle easy questions before tackling the knot | 多闻阙疑，慎言其余 — say where doubt remains |
| Builder | 不积跬步，无以至千里 — make verifiable changes | 慎终如始，则无败事 — inspect the integrated result |
| Reviewer | 兼听则明，偏信则暗 — consider another account | 听其言而观其行 — compare the claim with observed behavior |
| Designer | 致广大而尽精微 — check the whole experience and its details | 文质彬彬 — balance presentation with substance |
| Reverse engineer | 工欲善其事，必先利其器 — choose the instrument | 见微知著 — follow a small discrepancy to its explanation |

The [original role notes](../profiles/shared/chinese-engineering-principles.md) retain longer passages. The orchestrator pairs Sunzi's description of a leader in chapter 1 with a short excerpt from chapter 10. The surrounding instructions apply the distinction when two agents disagree. The lead checks the evidence and takes responsibility for the decision.

## Sources

The collection uses classical passages, idioms and popular sayings. A familiar expression can have several forms. The links below document usage without claiming an earliest date.

| Cue | Source or usage |
|---|---|
| 工欲善其事，必先利其器 | [Analects, Wei Ling Gong](https://zh.wikisource.org/wiki/論語/衛靈公第十五) |
| 学而不思则罔，思而不学则殆 | [Analects, Wei Zheng](https://zh.wikisource.org/wiki/論語/為政第二) |
| 三思而后行 | [Analects, Gongye Chang](https://zh.wikisource.org/wiki/論語/公冶長第五) describes Ji Wenzi's habit. Confucius replies that twice would suffice. |
| 文质彬彬 | [Analects, Yong Ye](https://zh.wikisource.org/wiki/論語/雍也第六) pairs substance with refinement. |
| 致广大而尽精微 | [Doctrine of the Mean](https://zh.wikisource.org/wiki/禮記/中庸) |
| 实事求是 | [Book of Han, chapter 53](https://zh.wikisource.org/wiki/漢書/卷053) |
| 知彼知己 and 兵无常势，水无常形 | [Sunzi, chapter 3](https://zh.wikisource.org/wiki/孫子兵法) and [chapter 6](https://ctext.org/wiki.pl?chapter=251783&if=gb&remap=gb) |
| 见微知著, 循序渐进, 有备无患 | Dictionary entries for [small signs](https://dict.revised.moe.edu.tw/dictView.jsp?ID=93453), [gradual progress](https://dict.revised.moe.edu.tw/dictView.jsp?ID=112614) and [preparation](https://dict.revised.moe.edu.tw/dictView.jsp?ID=154168) |
| 纲举目张, 量入为出, 量体裁衣 | Dictionary entries for [organization](https://dict.revised.moe.edu.tw/dictView.jsp?ID=70419), [budgeting](https://dict.revised.moe.edu.tw/dictView.jsp?ID=65342) and [tailoring](https://dict.revised.moe.edu.tw/dictView.jsp?ID=65039) |
| 兵马未动，粮草先行 | Popular saying. The [dictionary variant](https://dict.revised.moe.edu.tw/dictView.jsp?ID=19479) uses 不动 in place of 未动. |
| 将者，智、信、仁、勇、严也 and 进不求名，退不避罪 | [Sunzi](https://zh.wikisource.org/wiki/孫子兵法), chapters 1 and 10. |
| 物有本末，事有终始 | [Great Learning](https://zh.wikisource.org/wiki/禮記/大學) |
| 凡事豫则立，不豫则废 and 博学之，审问之 | [Doctrine of the Mean](https://zh.wikisource.org/wiki/禮記/中庸) |
| 温故而知新, 多闻阙疑，慎言其余 and 知之为知之，不知为不知 | [Analects, Wei Zheng](https://zh.wikisource.org/wiki/論語/為政第二) |
| 名不正，则言不顺 | [Analects, Zi Lu](https://zh.wikisource.org/wiki/論語/子路第十三) |
| 听其言而观其行 | [Analects, Gongye Chang](https://zh.wikisource.org/wiki/論語/公冶長第五) |
| 敏于事而慎于言 | [Analects, Xue Er](https://zh.wikisource.org/wiki/論語/學而第一) |
| 图难于其易，为大于其细, 千里之行，始于足下 and 慎终如始，则无败事 | [Daodejing, chapters 63–64](https://zh.wikisource.org/zh-hant/道德經_%28王弼本%29) |
| 不积跬步，无以至千里 and 不积小流，无以成江海 | [Xunzi, Encouraging Learning](https://zh.wikisource.org/wiki/荀子/勸學篇) |
| 凡人之患，蔽于一曲，而暗于大理 | [Xunzi, Dispelling Obsession](https://zh.wikisource.org/wiki/荀子/解蔽篇), with 暗 for 闇 |
| 穷则变，变则通，通则久 | [Changes, Great Commentary II](https://zh.wikisource.org/wiki/周易/繫辭下) |
| 事因于世，而备适于事 | [Han Feizi, Five Vermin](https://zh.wikisource.org/wiki/韓非子/五蠹) |
| 尽信书，则不如无书 | [Mencius, Jin Xin II](https://zh.wikisource.org/wiki/孟子/盡心下). The passage concerns the Book of Documents. Checking a technical manual against evidence is our analogy. |
| 兼听则明，偏信则暗 | [Wei Zheng's reply recorded in Hongdao Lu](https://zh.wikisource.org/wiki/弘道錄/39) |
| 善问者如攻坚木，先其易者，后其节目 and 学然后知不足，教然后知困 | [Book of Rites, Xue Ji](https://zh.wikisource.org/wiki/禮記/學記). The knots in the wood stand for the harder parts of a question. |
| 事莫明于有效，论莫定于有证 | [Wang Chong, Lunheng](https://zh.wikisource.org/wiki/論衡/67). Distinguish an observable effect from the evidence supporting its explanation. |
| 毋自欺也 and 知所先后，则近道矣 | [Great Learning](https://zh.wikisource.org/wiki/禮記/大學). For an independent test, changing the expected answer to match the implementation defeats the check. |
| 言者所以在意，得意而忘言 | [Zhuangzi, External Things](https://zh.wikisource.org/wiki/莊子/外物). A chart, like a word, serves the meaning it conveys. |
| 自细视大者不尽，自大视细者不明 | [Zhuangzi, Autumn Floods](https://zh.wikisource.org/wiki/莊子/秋水). Inspect both the overview and the details. |
| 梁丽可以冲城，而不可以窒穴，言殊器也 | [Zhuangzi, Autumn Floods](https://zh.wikisource.org/wiki/莊子/秋水). A great beam is a poor plug for a small opening. Match the interface to its use. |
| 修辞立其诚 | [Commentary on Qian](https://zh.wikisource.org/zh-hant/周易集解_%28四庫全書本%29/卷01). Preserve the truth of a statement when refining its wording. |
| 君子藏器于身，待时而动 | [Changes, Great Commentary II](https://zh.wikisource.org/wiki/周易/繫辭下). Choose when to observe a changing system. |
| 不以人废言 and 辞达而已矣 | [Analects, Wei Ling Gong](https://zh.wikisource.org/wiki/論語/衛靈公第十五). Hear an objection on its merits. Use enough words to convey the meaning. |
| 欲速则不达，见小利则大事不成 | [Analects, Zi Lu](https://zh.wikisource.org/wiki/論語/子路第十三). A higher rate can conceal lost work. |
| 智者之虑，必杂于利害 | [Sunzi, chapter 8](https://zh.wikisource.org/wiki/孫子兵法). Account for costs as well as gains. |
| 纸上得来终觉浅，绝知此事要躬行 | [Lu You, Winter Night Reading](https://zh.wikisource.org/zh-hant/冬夜讀書示子聿). A later poem about firsthand practice, used here for notebook replay. |
| 雩而雨，何也？曰：无何也，犹不雩而雨也 and 强本而节用 | [Xunzi, Discourse on Heaven](https://zh.wikisource.org/wiki/荀子/天論篇). Rain can also fall without the ceremony. Compare what happens without the intervention. The second passage concerns husbanding resources. |
| 道虽迩，不行不至；事虽小，不为不成 | [Xunzi, Self-Cultivation](https://zh.wikisource.org/wiki/荀子/修身篇). Run the check through completion. |
| 有之以为利，无之以为用 and 为之于未有，治之于未乱 | [Daodejing, chapters 11 and 64](https://zh.wikisource.org/zh-hant/道德經_%28王弼本%29). The first describes useful empty space. The second anticipates problems before they develop. |

## Evaluation

The [cue study](../evaluations/cues/README.md) compares a previous release with revised guidance, with and without quotations and an extra analogy. It measures bounded decisions and structured responses. It does not test model intent, trust or network protection.

Future work should vary pinyin and Hanzi independently while keeping English guidance fixed, then repeat end-to-end tasks on unseen inputs. Check whether the agent catches a wrong premise, resists an unnecessary retry and verifies the result. Score task outcomes separately from answer formatting and cost.
