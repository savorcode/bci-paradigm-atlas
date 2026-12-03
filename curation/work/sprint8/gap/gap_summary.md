# Sprint 8 gap analysis (2026-12-03)

Goal D of the December plan: at least 600 concrete paradigms under the unchanged inclusion criteria (methodology §2). Starting point: 308 classes, 469 concrete paradigms (main after PR #16).

## Sources screened

1. **Sprint 7 leftover candidates**: 30 of the 54 qualified candidates in `curation/work/sprint7/gap/gap_candidates.csv` had not been built (24 were built in sprint 7). All 30 were re-checked against the inclusion criteria and built as classes, with the first source found for each (one, PER-SCENE, overlaps PER-BODY/PER-CAT in design but has its own category-selective region and literature).
2. **Classic task inventory by family**: the 308 class names were listed per family and compared with the standard task inventories used in cognitive neuroscience textbooks and task-based meta-analyses (Cognitive Atlas task list, BrainMap paradigm classes, OpenNeuro/BIDS task names, Neurosynth high-frequency task terms). Gaps were kept only when (a) the task has a human neural-recording literature with an identifiable earliest source, (b) it elicits a marker already in the registry (or one with a filed request), and (c) it is not a parameter variant of an existing class under the four numbering criteria (D-057/D-058). 49 further classes were added this way.
3. **Sibling configurations of existing classes**: for 31 existing classes, a second or further standard configuration that differs by at least one of the four criteria (condition set, stimulus/coding, trial structure, feedback) and has its own earliest source was added as a sibling concrete paradigm (45 siblings). Recording-modality-only differences were not split (variant rule, D-057).

## Result

- New classes: 79 (perception 33, language 7, emotion 7, social 7, memory 6, control 4, error 4, state 4, stimulation 4, motor 1, imagery 1, steady_state 1).
- New concrete paradigms: 133 = 79 class standard configurations + 9 second configurations within new classes + 45 siblings in existing classes.
- Totals after sprint 8: 387 classes, 602 valid concrete paradigms (perception 131, motor 65, memory 63, control 61, language 52, error 41, social 41, emotion 40, state 33, steady_state 30, stimulation 26, imagery 19).
- Every first source has a DOI and was checked against OpenAlex (Crossref for three DOIs that OpenAlex did not serve): 129 confirmed, 4 corrected (two wrong DOIs, one wrong DOI suffix, one title), 5 with an online-first year earlier than the print year recorded (print year kept, D-072 clause 4).

## Not added (and why)

- Tasks whose only neural read-out is peripheral (MEP after TMS, EMG, skin conductance): excluded by the recording-modality criterion.
- Pharmacological challenges other than alcohol and ketamine, hypoxia, caffeine: no earliest human recording source could be identified with confidence in this round; candidates for January.
- Nonword repetition, digit-symbol substitution, Cambridge gamble task, emotional Go/NoGo, tool localiser, auditory lexical decision: either a parameter variant of an existing class (emotional Go/NoGo, tool localiser) or no confident earliest neural source (the others). Listed in `proposals.csv` for a later search.

## Siblings added

CTL-CPT-004, CTL-NUM-004, CTL-PDM-003, CTL-PDM-004, CTL-SST-002, CTL-STR-003, CTL-VBC-002, CTL-WCST-002, EMO-FACE-003, ERR-ADAPT-003, ERR-GAM-004, ERR-PROTO-003, IMG-ROT-002, LAN-N400-003, LAN-N400-004, LAN-SL-002, MEM-DMS-002, MEM-FR-003, MEM-ON-003, MEM-PA-003, MEM-SWM-002, MEM-SWM-003, MOT-ME-006, MOT-MI-013, MOT-MI-014, MOT-SACC-003, PER-AAD-002, PER-BOI-002, PER-BR-003, PER-CAT-002, PER-CVA-003, PER-FACE-002, PER-LEP-002, PER-LEP-003, PER-MASK-002, PER-MMN-004, PER-MSI-003, PER-NAT-002, PER-ODD-010, PER-ODD-011, PER-ODD-012, SSR-ASSR-003, SSR-FPVS-002, SSR-SSVEP-009, SSR-SWEEP-002

## New classes

| id | en | zh | first source |
|---|---|---|---|
| PER-INTMOD | Intermodal selective attention | 跨感觉通道选择性注意 | Woods DL et al. 1992 |
| PER-TIMING | Interval timing (duration reproduction and bisection) | 时距加工（时距复现与二分） | Macar F et al. 1999 |
| PER-SCENE | Scene perception (scene-selective localiser) | 场景知觉（场景选择性定位） | Epstein R et al. 1998 |
| PER-PLAC | Placebo analgesia and expectancy modulation of pain | 安慰剂镇痛与期望对疼痛的调节 | Wager TD et al. 2004 |
| PER-REGTR | Emergence of auditory regularity | 听觉规律性的出现 | Barascud N et al. 2016 |
| PER-FIGGR | Figure-ground and texture segregation | 图形–背景与纹理分割 | Bach M et al. 1992 |
| PER-CLOS | Perceptual closure (fragmented images) | 知觉闭合（碎片图像） | Doniger GM et al. 2000 |
| PER-LINEB | Line bisection and landmark judgement | 线段二分与地标判断 | Fink GR et al. 2000 |
| PER-GAPD | Gap detection (auditory temporal resolution) | 间隙检测（听觉时间分辨率） | Michalewski HJ et al. 2005 |
| PER-PITCH | Pitch perception (missing fundamental and iterated rippled noise) | 音高知觉（缺失基频与迭代波纹噪声） | Krumbholz K et al. 2003 |
| PER-TGI | Thermal grill illusion | 热栅错觉 | Craig AD et al. 1996 |
| PER-THERM | Innocuous thermal stimulation | 无害温度刺激 | Craig AD et al. 2000 |
| PER-BLADR | Bladder filling and micturition control | 膀胱充盈与排尿控制 | Blok BF et al. 1997 |
| PER-VILL | Geometric visual illusions (Müller-Lyer) | 几何视错觉（Müller-Lyer） | Weidner R et al. 2007 |
| PER-CONTI | Contour integration | 轮廓整合 | Altmann CF et al. 2003 |
| PER-VECT | Optic-flow self-motion perception (vection) | 光流自身运动知觉（视觉诱导自身运动） | Kleinschmidt A et al. 2002 |
| PER-MAE | Motion aftereffect | 运动后效 | Tootell RB et al. 1995 |
| PER-AMOT | Apparent motion | 似动 | Muckli L et al. 2002 |
| PER-STEREO | Stereoscopic depth perception | 立体视深度知觉 | Backus BT et al. 2001 |
| PER-COLOR | Colour perception (colour localiser) | 颜色知觉（颜色定位） | Zeki S et al. 1991 |
| PER-MOTLOC | Visual motion localiser (moving vs stationary dots) | 视觉运动定位（运动与静止点） | Zeki S et al. 1991 |
| PER-ORIDISC | Orientation discrimination and perceptual learning | 方向辨别与知觉学习 | Pourtois G et al. 2008 |
| PER-ORIDEC | Orientation decoding from visual cortex | 从视皮层解码方向 | Kamitani Y et al. 2005 |
| PER-CRF | Contrast response function of visual cortex | 视皮层对比度响应函数 | Boynton GM et al. 1999 |
| PER-SPCHLOC | Speech versus non-speech sound contrast | 言语与非言语声音对比 | Binder JR et al. 2000 |
| PER-LIPR | Silent lip-reading (visual speech) | 无声唇读（视觉言语） | Calvert GA et al. 1997 |
| PER-ECHO | Human echolocation | 人类回声定位 | Thaler L et al. 2011 |
| PER-SENSUB | Visual-to-auditory sensory substitution | 视觉到听觉的感觉替代 | Amedi A et al. 2007 |
| PER-HAPT | Haptic object recognition | 触觉物体识别 | Amedi A et al. 2001 |
| PER-TEXT | Tactile texture (roughness) perception | 触觉纹理（粗糙度）知觉 | Kitada R et al. 2005 |
| PER-ITCH | Experimental itch (histamine) | 实验性瘙痒（组胺） | Drzezga A et al. 2001 |
| PER-VISC | Visceral (rectal) distension pain | 内脏（直肠）扩张痛 | Silverman DH et al. 1997 |
| PER-FLAVOR | Flavour integration (taste and retronasal odour) | 风味整合（味觉与鼻后嗅觉） | Small DM et al. 2004 |
| CTL-HRULE | Hierarchical rule learning | 层级规则学习 | Badre D et al. 2010 |
| CTL-CURIO | Curiosity and information seeking | 好奇心与信息寻求 | Kang MJ et al. 2009 |
| CTL-ENUM | Enumeration (subitizing versus counting) | 计数（感数与数数） | Ester EF et al. 2012 |
| CTL-HAYL | Hayling sentence completion | Hayling 句子补全 | Nathaniel-James DA et al. 1997 |
| ERR-EYEBL | Eyeblink conditioning | 眨眼条件化 | Logan CG et al. 1995 |
| ERR-AVOID | Avoidance learning | 回避学习 | Kim H et al. 2006 |
| ERR-DEVAL | Outcome devaluation (goal-directed versus habitual action) | 结果贬值（目标导向与习惯化动作） | Valentin VV et al. 2007 |
| ERR-PIT | Pavlovian-instrumental transfer | 巴甫洛夫–工具性迁移 | Talmi D et al. 2008 |
| MEM-RECJ | Recency judgement (temporal order memory) | 新近性判断（时间顺序记忆） | Konishi S et al. 2002 |
| MEM-MISINF | Misinformation effect (false memory from post-event information) | 误导信息效应（事后信息造成的错误记忆） | Okado Y et al. 2005 |
| MEM-TEST | Retrieval practice (testing effect) | 提取练习（测试效应） | Wing EA et al. 2013 |
| MEM-RSPAN | Running memory span (working memory updating) | 运行记忆广度（工作记忆更新） | Salmon E et al. 1996 |
| MEM-PHON | Phonological loop (letter rehearsal and rhyme judgement) | 语音环路（字母复述与押韵判断） | Paulesu E et al. 1993 |
| MEM-EMOENC | Emotional memory enhancement at encoding | 编码时的情绪记忆增强 | Cahill L et al. 1996 |
| LAN-SPIN | Speech perception in noise | 噪声中的言语知觉 | Binder JR et al. 2004 |
| LAN-FIG | Figurative language comprehension (metaphor and idiom) | 比喻语言理解（隐喻与习语） | Pynte J et al. 1996 |
| LAN-BRAIL | Braille reading | 盲文阅读 | Sadato N et al. 1996 |
| LAN-SHADOW | Speech shadowing | 言语跟读 | Peschke C et al. 2009 |
| LAN-TONE | Lexical tone perception | 声调知觉 | Gandour J et al. 2000 |
| LAN-SPROD | Sentence production from pictures | 看图句子产生 | Indefrey P et al. 2001 |
| LAN-SING | Overt singing versus speaking | 出声歌唱与说话 | Özdemir E et al. 2006 |
| EMO-AEST | Aesthetic judgement | 审美判断 | Kawabata H et al. 2004 |
| EMO-AGGR | Reactive aggression (provocation paradigms) | 反应性攻击（挑衅范式） | Krämer UM et al. 2007 |
| EMO-CHILL | Music-evoked chills | 音乐诱发的战栗 | Blood AJ et al. 2001 |
| EMO-CONS | Musical consonance and dissonance | 音乐协和与不协和 | Blood AJ et al. 1999 |
| EMO-ODOR | Odour valence and intensity | 气味效价与强度 | Anderson AK et al. 2003 |
| EMO-BABY | Baby schema (infant face cuteness) | 婴儿图式（婴儿面孔可爱度） | Glocker ML et al. 2009 |
| EMO-LOVE | Romantic attachment (viewing a loved person) | 浪漫依恋（观看所爱之人） | Bartels A et al. 2000 |
| SOC-TRAIT | Facial trait judgement (trustworthiness) | 面孔特质判断（可信度） | Winston JS et al. 2002 |
| SOC-MPG | Competitive strategic games (matching pennies, rock-paper-scissors) | 竞争性策略博弈（猜硬币、石头剪刀布） | Gallagher HL et al. 2002 |
| SOC-OBSL | Observational learning from others' choices | 观察他人选择的学习 | Burke CJ et al. 2010 |
| SOC-AGENCY | Sense of agency (self- versus other-caused action feedback) | 主体感（自我与他人引起的动作反馈） | Farrer C et al. 2002 |
| SOC-STORY | Speaker-listener neural coupling during storytelling | 讲故事时的说者–听者神经耦合 | Stephens GJ et al. 2010 |
| SOC-HIER | Social hierarchy (status) processing | 社会等级（地位）加工 | Zink CF et al. 2008 |
| SOC-ADVICE | Advice taking and social reliability learning | 采纳建议与社会可靠性学习 | Behrens TE et al. 2008 |
| STA-EXER | Acute exercise and brain activity | 急性运动与脑活动 | Yanagisawa H et al. 2010 |
| STA-LUCID | Lucid dreaming with pre-agreed signals | 带预先约定信号的清醒梦 | LaBerge SP et al. 1981 |
| STA-ALC | Acute alcohol administration | 急性酒精给药 | Gilman JM et al. 2008 |
| STA-KET | Ketamine administration | 氯胺酮给药 | Deakin JF et al. 2008 |
| STM-CALOR | Caloric vestibular stimulation | 冷热前庭刺激 | Bottini G et al. 1994 |
| STM-CIEP | Electrically evoked auditory responses in cochlear implant users | 人工耳蜗使用者的电诱发听觉响应 | Abbas PJ et al. 1991 |
| STM-LIGHT | Light exposure (non-visual effects of light) | 光照暴露（光的非视觉效应） | Vandewalle G et al. 2006 |
| STM-ACUP | Acupuncture stimulation | 针刺刺激 | Wu MT et al. 1999 |
| MOT-PANT | Tool-use pantomime (praxis) | 工具使用的哑剧动作（实践能力） | Choi SH et al. 2001 |
| IMG-EMO | Script-driven emotional imagery | 脚本引导的情绪想象 | Rauch SL et al. 1996 |
| SSR-AV40 | 40-Hz audiovisual sensory stimulation | 40 Hz 视听感觉刺激 | He Q et al. 2021 |
