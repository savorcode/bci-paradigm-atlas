# 覆盖度报告

> 由 `scripts/coverage_report.py` 生成（2026-12-03），数据来自 `paradigms/`、`knowledge/markers/`、`taxonomy/` 与 `curation/candidates.csv`（包归属）。请勿手工修改本文件，重新运行脚本即可。

## 1. 总数

| 项目 | 数量 |
|---|---|
| 范式文件（具体范式，不含 deprecated） | 602 |
| status: deprecated 的范式文件（并入其他具体范式，序号不复用） | 1（SSR-SSVEP-006） |
| 范式类（paradigms/_classes.yaml） | 387 |
| 有 `protocol` 的具体范式 | 602 |
| 标记物文件 | 133 |
| 范式–标记物关联（elicits） | 915 |
| 每个范式的平均标记物数 | 1.52 |
| 变体 | 43 |
| first_source 为 TBD 的范式 | 9（1.5%） |
| 出处已核实（verified: true）的 first_source | 0 |
| status: reviewed 的范式 | 0 |
| 未被任何范式使用的标记物 | 0 |

## 2. 分布

### 2.1 范式族

| 取值 | 范式数 | 占比 |
|---|---|---|
| perception（感知与注意） | 131 | 21.8% |
| motor（运动执行与想象） | 65 | 10.8% |
| steady_state（稳态响应） | 30 | 5.0% |
| error（错误监测与反馈） | 41 | 6.8% |
| language（语言） | 52 | 8.6% |
| memory（记忆） | 63 | 10.5% |
| emotion（情绪与情感） | 40 | 6.6% |
| control（认知控制） | 61 | 10.1% |
| imagery（心理意象与心理任务） | 19 | 3.2% |
| social（社会认知） | 41 | 6.8% |
| state（脑状态（静息、睡眠、警觉）） | 33 | 5.5% |
| stimulation（刺激诱发） | 26 | 4.3% |

### 2.2 工作包

| 取值 | 范式数 | 占比 |
|---|---|---|
| A（包 A） | 161 | 26.7% |
| B（包 B） | 110 | 18.3% |
| C（包 C） | 102 | 16.9% |
| D（包 D） | 115 | 19.1% |
| E（包 E） | 114 | 18.9% |

### 2.3 记录模态

一个范式可有多个记录模态，占比按范式数计算，合计可超过 100%。

| 取值 | 范式数 | 占比 |
|---|---|---|
| EEG（脑电图） | 436 | 72.4% |
| MEG（脑磁图） | 78 | 13.0% |
| fNIRS（功能近红外光谱） | 30 | 5.0% |
| fMRI（功能磁共振成像） | 322 | 53.5% |
| ECoG（皮层脑电） | 25 | 4.2% |
| sEEG（立体定向脑电） | 6 | 1.0% |
| intracortical（皮层内微电极记录） | 11 | 1.8% |
| fUS（功能超声） | 0 | 0.0% |
| PET（正电子发射断层成像） | 33 | 5.5% |
| other（其他） | 3 | 0.5% |

### 2.4 刺激模态

一个范式可有多个刺激模态。

| 取值 | 范式数 | 占比 |
|---|---|---|
| visual（视觉） | 440 | 73.1% |
| auditory（听觉） | 158 | 26.2% |
| somatosensory（体感 / 触觉） | 46 | 7.6% |
| olfactory（嗅觉） | 5 | 0.8% |
| gustatory（味觉） | 5 | 0.8% |
| electrical_stimulation（电刺激） | 24 | 4.0% |
| magnetic_stimulation（磁刺激） | 6 | 1.0% |
| ultrasound_stimulation（超声刺激） | 1 | 0.2% |
| motor_execution（运动执行） | 76 | 12.6% |
| mental_imagery（心理想象（运动、视觉、听觉、言语）） | 38 | 6.3% |
| cognitive_task（无外部刺激的认知任务） | 27 | 4.5% |
| resting_state（静息态） | 7 | 1.2% |
| naturalistic（自然场景（影片、叙事、游戏）） | 15 | 2.5% |
| optical_stimulation（组织光刺激（经颅光生物调节；不含视觉光刺激）） | 1 | 0.2% |
| pharmacological（药物给予（麻醉药、精神活性药物）） | 4 | 0.7% |

### 2.5 BCI 类别

| 取值 | 范式数 | 占比 |
|---|---|---|
| active（主动） | 67 | 11.1% |
| reactive（反应式） | 32 | 5.3% |
| passive（被动） | 53 | 8.8% |
| none（非 BCI） | 493 | 81.9% |

### 2.6 标记物类型

| 类型 | 标记物数 | 范式–标记物关联数 |
|---|---|---|
| erp_component（事件相关电位 / 磁场成分） | 66 | 321 |
| oscillatory（节律调制（ERD/ERS、功率、相位）） | 19 | 177 |
| steady_state（稳态诱发响应） | 12 | 37 |
| hemodynamic（血流动力学响应（BOLD、HbO/HbR）） | 26 | 340 |
| single_unit（单 / 多神经元放电） | 1 | 7 |
| field_potential（局部场电位或高 gamma 活动） | 2 | 18 |
| connectivity（功能连接模式） | 6 | 14 |
| peripheral_physiology（外周生理响应（反射肌电、皮电、心率）） | 1 | 1 |

### 2.7 包 × 族

| 包 | 族 | 范式数 | TBD |
|---|---|---|---|
| A | perception | 131 | 0 |
| A | steady_state | 30 | 1 |
| B | imagery | 19 | 0 |
| B | motor | 65 | 0 |
| B | stimulation | 26 | 0 |
| C | control | 61 | 4 |
| C | error | 41 | 3 |
| D | language | 52 | 0 |
| D | memory | 63 | 1 |
| E | emotion | 40 | 0 |
| E | social | 41 | 0 |
| E | state | 33 | 0 |

## 3. first_source 为 TBD 的范式

共 9 个。

| 包 | ID | 名称 | 族 |
|---|---|---|---|
| A | SSR-SWEEP-001 | 扫描 VEP（视敏度评估） | steady_state |
| C | CTL-FLK-002 | Flanker 任务（箭头版） | control |
| C | CTL-SIM-002 | Simon 任务（视觉版） | control |
| C | CTL-STR-002 | Stroop 任务（单试次计算机化颜色词） | control |
| C | CTL-SW-003 | 自主任务切换 | control |
| C | ERR-AAF-001 | 音高偏移听觉反馈（言语运动误差） | error |
| C | ERR-ERRP-003 | P300 拼写器反馈错误电位 | error |
| C | ERR-GAM-002 | 门选择猜测任务（doors task） | error |
| D | MEM-PA-001 | 配对联想学习 | memory |

## 4. 被 ≥3 个范式使用的标记物

共 84 个。

| 标记物 | 类型 | 范式数 | 涉及族数 | 范式 |
|---|---|---|---|---|
| MK.SMR_ERD | oscillatory | 52 | 6 | EMO-FRUST-002, IMG-CMD-001, IMG-CMD-002, IMG-SAO-001, IMG-SAO-002, IMG-TACT-001, MOT-ATT-001, MOT-ATT-002, MOT-ATT-003, MOT-ATT-004, MOT-ATT-005, MOT-BIMAN-001, MOT-CURSOR-001, MOT-CURSOR-002, MOT-FORCE-001, MOT-GRASP-001, MOT-GRASP-003, MOT-GRASP-004, MOT-KMI-001, MOT-KMI-002, MOT-ME-001, MOT-ME-002, MOT-ME-003, MOT-ME-004, MOT-ME-005, MOT-ME-006, MOT-MI-001, MOT-MI-002, MOT-MI-003, MOT-MI-004, MOT-MI-005, MOT-MI-006, MOT-MI-007, MOT-MI-008, MOT-MI-009, MOT-MI-010, MOT-MI-011, MOT-MI-012, MOT-MI-014, MOT-MSL-001, MOT-MVF-001, MOT-OBS-001, MOT-PASS-001, MOT-SMS-001, MOT-SRT-001, MOT-SWAL-001, MOT-SWAL-002, SOC-IMIT-001, SOC-JA-001, STA-GAME-001, STA-NF-001, STM-PHTMS-001 |
| MK.P3b | erp_component | 47 | 9 | CTL-ANT-001, CTL-ANT-002, CTL-CPT-001, CTL-CPT-002, CTL-CPT-004, CTL-DT-001, CTL-WCST-001, EMO-CREAC-001, EMO-MID-002, ERR-ADAPT-002, ERR-CHGPT-001, ERR-CHGPT-002, MEM-CIT-001, MEM-CIT-002, MEM-NBK-001, MEM-NBK-002, MOT-BRAKE-001, PER-AB-001, PER-BR-003, PER-IB-001, PER-IDEAF-001, PER-IDEAF-002, PER-LG-001, PER-MASK-001, PER-MASK-002, PER-MUSAT-001, PER-NAVON-001, PER-ODD-001, PER-ODD-002, PER-ODD-003, PER-ODD-004, PER-ODD-005, PER-ODD-006, PER-ODD-007, PER-ODD-008, PER-ODD-009, PER-ODD-010, PER-ODD-011, PER-ODD-012, PER-TACT-001, SOC-CYB-001, SOC-NAME-001, SOC-NAME-002, SOC-SELF-001, STA-MW-001, STA-MW-002, STM-TAVNS-001 |
| MK.BOLD_striatum_reward | hemodynamic | 37 | 6 | CTL-AMBIG-001, CTL-CURIO-001, CTL-CURIO-002, CTL-DD-001, CTL-MIXG-001, CTL-PDM-004, EMO-AGGR-001, EMO-BABY-001, EMO-CHILL-001, EMO-CREAC-001, EMO-HUMOR-001, EMO-LOVE-001, EMO-MID-001, EMO-MID-002, ERR-APC-001, ERR-AVOID-001, ERR-DEVAL-002, ERR-GAM-004, ERR-INST-001, ERR-PCL-001, ERR-PIT-001, ERR-PRL-001, ERR-PROTO-003, ERR-TS-001, ERR-TS-002, MEM-RMEM-001, SOC-ADVICE-001, SOC-CONF-001, SOC-GAZE-002, SOC-HIER-001, SOC-OBSL-001, SOC-PGG-001, SOC-PGG-002, SOC-TRUST-001, SOC-TRUST-002, SOC-TRUST-003, STA-ALC-001 |
| MK.alpha_posterior | oscillatory | 33 | 7 | CTL-AUT-001, CTL-CPT-004, CTL-RAT-001, CTL-SART-001, IMG-ROT-001, IMG-VIS-001, MEM-CSPAN-001, MEM-CSPAN-002, MEM-CSPAN-003, MEM-DF-001, MEM-DF-002, MEM-DMS-001, MEM-NBK-001, MEM-NBK-002, MEM-SB-001, PER-INTMOD-001, SOC-VPT-001, STA-DRV-001, STA-DRV-002, STA-ENG-001, STA-FAT-001, STA-GAME-001, STA-LUCID-001, STA-MATB-001, STA-MED-001, STA-MW-001, STA-MW-002, STA-NF-001, STA-PSY-001, STA-PVT-001, STA-REST-001, STA-REST-002, STM-PBM-001 |
| MK.BOLD_dlPFC | hemodynamic | 24 | 7 | CTL-BART-001, CTL-HRULE-001, CTL-PDM-003, CTL-RNG-001, CTL-TOL-001, CTL-VBC-002, CTL-WASON-001, CTL-WCST-001, CTL-WCST-002, ERR-CAUS-001, ERR-PROTO-003, MEM-DF-001, MEM-DMS-002, MEM-FR-003, MEM-RECJ-001, MEM-RSPAN-001, MEM-SWM-002, MEM-SWM-003, PER-PLAC-001, SOC-DECEP-001, SOC-OBSL-001, SOC-TPP-001, STA-KET-001, STM-LIGHT-001 |
| MK.FRN | erp_component | 24 | 4 | CTL-BART-001, CTL-IGT-001, EMO-MID-001, EMO-MID-002, ERR-ADAPT-001, ERR-ADAPT-002, ERR-BANDIT-001, ERR-GAM-001, ERR-GAM-002, ERR-GAM-003, ERR-GAM-004, ERR-INST-001, ERR-PRL-001, ERR-PRT-001, ERR-PSEL-001, ERR-TE-001, ERR-TS-001, ERR-TS-002, SOC-CONF-001, SOC-PGG-001, SOC-PGG-002, SOC-TRUST-001, SOC-TRUST-002, SOC-UG-001 |
| MK.BOLD_frontoparietal | hemodynamic | 23 | 7 | CTL-BEADS-001, CTL-NUM-001, CTL-NUM-004, CTL-RAVEN-001, CTL-SYLL-001, ERR-AWARE-003, IMG-ROT-001, IMG-ROT-002, MEM-DMS-002, MEM-NBK-001, MEM-NBK-002, MEM-NBK-003, MEM-NBK-004, MEM-PR-001, MEM-RSPAN-001, MEM-SWM-001, MEM-SWM-003, MEM-VTWM-001, MOT-SACC-002, PER-LINEB-001, PER-MOT-001, PER-VILL-001, STM-LIGHT-001 |
| MK.frontal_midline_theta | oscillatory | 23 | 6 | CTL-DT-001, CTL-RAVEN-001, CTL-SW-001, CTL-SW-002, CTL-SW-003, EMO-FC-003, ERR-OGNG-001, ERR-PSEL-001, IMG-MA-001, IMG-MA-002, MEM-CSPAN-002, MEM-CSPAN-003, MEM-DS-001, MEM-DS-002, MEM-FR-003, MEM-NAV-001, MEM-NBK-001, MEM-NBK-002, MEM-SB-001, STA-FAT-001, STA-GAME-001, STA-MATB-001, STA-MED-001 |
| MK.BOLD_anterior_insula | hemodynamic | 21 | 6 | CTL-BEADS-001, CTL-CURIO-002, EMO-AGGR-001, EMO-CHILL-001, EMO-FRUST-001, EMO-LOVE-001, EMO-THREAT-001, MOT-SWAL-001, PER-BLADR-001, PER-FLAVOR-001, PER-ITCH-001, PER-PLAC-001, PER-TGI-001, PER-TONIC-001, PER-VISC-001, SOC-AGENCY-001, SOC-DECEP-001, SOC-PAIN-001, SOC-PAIN-002, SOC-UG-001, STM-ACUP-001 |
| MK.BOLD_hippocampus | hemodynamic | 21 | 6 | CTL-CURIO-001, ERR-EYEBL-001, LAN-SL-002, MEM-AI-001, MEM-EFT-001, MEM-MISINF-001, MEM-MST-001, MEM-MST-002, MEM-NAV-001, MEM-NAV-002, MEM-NAV-003, MEM-PA-001, MEM-PA-002, MEM-PA-003, MEM-RMEM-001, MEM-SME-001, MEM-TEST-001, MEM-TMR-002, MEM-TNT-001, PER-CTXC-001, STM-ACUP-002 |
| MK.BOLD_visual_cortex | hemodynamic | 21 | 5 | ERR-PROTO-001, ERR-PROTO-002, IMG-VIS-001, LAN-BRAIL-001, MEM-PR-001, PER-AMOT-001, PER-BR-001, PER-COLOR-001, PER-CONTI-001, PER-CRF-001, PER-ECHO-001, PER-MAE-001, PER-MOTLOC-001, PER-NAT-001, PER-NAT-002, PER-ORIDEC-001, PER-RET-001, PER-RET-002, PER-STEREO-001, PER-VECT-001, PER-VILL-001 |
| MK.BOLD_amygdala | hemodynamic | 20 | 8 | CTL-AMBIG-001, EMO-AUTO-001, EMO-FACE-001, EMO-FACE-002, EMO-FACE-003, EMO-FC-001, EMO-FC-002, EMO-FC-003, EMO-IAPS-001, EMO-ODOR-001, EMO-REG-002, EMO-THREAT-001, ERR-PIT-001, IMG-EMO-001, MEM-EMOENC-001, SOC-HIER-001, SOC-TRAIT-001, STA-ALC-001, STA-NF-002, STM-ACUP-002 |
| MK.BOLD_category_selective | hemodynamic | 19 | 6 | CTL-PDM-003, EMO-BABY-001, IMG-VIS-001, IMG-VIS-002, LAN-SL-002, LAN-VWFA-001, MEM-CFMT-001, MEM-RIF-001, MEM-RPRIM-001, PER-BODY-001, PER-CAT-001, PER-CAT-002, PER-CLOS-001, PER-CONTI-001, PER-FACE-001, PER-FACE-002, PER-HAPT-001, PER-SCENE-001, PER-SENSUB-001 |
| MK.BOLD_dACC | hemodynamic | 18 | 5 | CTL-EFF-001, CTL-FORAGE-001, CTL-MSIT-001, CTL-STR-003, EMO-AGGR-001, EMO-CREAC-002, PER-BLADR-001, PER-ITCH-001, PER-PLAC-001, PER-TGI-001, PER-VISC-001, SOC-ADVICE-001, SOC-CONF-001, SOC-CYB-001, SOC-DECEP-001, SOC-SFB-001, STA-HYPN-001, STA-KET-001 |
| MK.BOLD_language_network | hemodynamic | 18 | 4 | LAN-FIG-002, LAN-LOC-001, LAN-LOC-002, LAN-PHA-001, LAN-PN-001, LAN-PN-002, LAN-RA-001, LAN-SC-001, LAN-SC-002, LAN-SEMD-001, LAN-SHADOW-001, LAN-SPIN-001, LAN-SPROD-001, LAN-TONE-001, LAN-VG-001, MEM-PHON-001, PER-SPCHLOC-001, SOC-STORY-001 |
| MK.BOLD_motor_network | hemodynamic | 17 | 6 | CTL-PDM-004, ERR-ADAPT-003, ERR-EYEBL-001, IMG-CMD-001, IMG-CMD-003, IMG-ROT-002, LAN-SHADOW-001, LAN-SING-001, MOT-ME-001, MOT-ME-004, MOT-MI-013, MOT-MIRR-001, MOT-MSL-001, MOT-PANT-001, MOT-SMS-001, MOT-SWAL-001, STM-VIB-001 |
| MK.N1_auditory | erp_component | 17 | 5 | ERR-AAF-001, LAN-SIS-001, LAN-SIS-002, MOT-IB-001, MOT-SATT-001, PER-AAD-001, PER-AAD-002, PER-ACC-001, PER-AEP-001, PER-AMASK-001, PER-GAPD-001, PER-IDEAF-001, PER-IDEAF-002, PER-INTMOD-001, PER-PITCH-001, STA-PROBE-001, STA-PROBE-002 |
| MK.high_gamma | field_potential | 17 | 4 | IMG-AUD-001, IMG-SPI-001, IMG-SPI-002, IMG-SPI-003, LAN-OVS-001, LAN-OVS-002, LAN-OVS-003, LAN-PCAT-001, LAN-PN-001, LAN-SIS-001, MEM-FR-001, MOT-GRASP-001, MOT-GRASP-002, MOT-ME-001, MOT-ME-002, MOT-REACH-001, MOT-TRACK-001 |
| MK.N400 | erp_component | 16 | 4 | EMO-APRIME-001, LAN-DISC-001, LAN-FIG-001, LAN-GEST-001, LAN-LDT-001, LAN-N400-001, LAN-N400-002, LAN-N400-003, LAN-N400-004, LAN-NWL-001, LAN-PN-002, LAN-PRIME-001, LAN-PRIME-002, LAN-SC-001, MEM-RPRIM-001, SOC-IAT-001 |
| MK.SSVEP | steady_state | 15 | 2 | PER-BR-002, PER-FBA-001, PER-FBA-002, PER-SURR-001, SSR-AV40-001, SSR-SSVEP-001, SSR-SSVEP-002, SSR-SSVEP-003, SSR-SSVEP-004, SSR-SSVEP-005, SSR-SSVEP-007, SSR-SSVEP-008, SSR-SSVEP-009, SSR-SWEEP-001, SSR-SWEEP-002 |
| MK.BOLD_vmPFC_value | hemodynamic | 14 | 5 | CTL-DD-001, CTL-IGT-001, CTL-MIXG-001, CTL-VBC-001, CTL-VBC-002, CTL-WCST-002, EMO-AEST-001, EMO-CONS-001, ERR-AVOID-001, ERR-DEVAL-001, ERR-DEVAL-002, PER-FLAVOR-001, SOC-DICT-001, SOC-DICT-002 |
| MK.HbO_prefrontal | hemodynamic | 14 | 6 | CTL-TMT-001, CTL-TOL-001, CTL-WCST-001, EMO-STRESS-001, EMO-STRESS-002, IMG-MA-001, LAN-VF-001, LAN-VF-002, LAN-VF-003, MEM-NBK-001, MEM-NBK-002, STA-EXER-001, STA-MATB-001, STA-RESP-002 |
| MK.LPP | erp_component | 14 | 3 | EMO-APRIME-001, EMO-CREAC-001, EMO-EST-001, EMO-FC-001, EMO-FC-002, EMO-IAPS-001, EMO-REG-001, EMO-REG-002, EMO-SOUND-001, EMO-WORD-001, MEM-SRE-001, SOC-IAT-001, SOC-PAIN-001, SOC-PAIN-002 |
| MK.BOLD_auditory_cortex | hemodynamic | 11 | 3 | IMG-AUD-001, IMG-AUD-002, LAN-SING-001, LAN-SPIN-001, PER-AUDLOC-001, PER-ECHO-001, PER-LIPR-001, PER-PITCH-002, PER-SPCHLOC-001, PER-TON-001, PER-VOICE-001 |
| MK.BOLD_mPFC | hemodynamic | 11 | 3 | IMG-EMO-001, MEM-AI-001, MEM-EFT-001, MEM-SRE-001, MEM-TEST-001, SOC-ADVICE-001, SOC-ANIM-001, SOC-HIER-001, SOC-MORAL-001, SOC-MPG-001, SOC-RME-001 |
| MK.MMN | erp_component | 11 | 2 | LAN-PCAT-001, LAN-PHA-001, PER-AMASK-001, PER-LG-001, PER-MMN-001, PER-MMN-002, PER-MMN-003, PER-MMN-004, PER-REGTR-001, PER-SMMN-001, PER-STREAM-001 |
| MK.N2_frontocentral | erp_component | 11 | 5 | CTL-FLK-001, CTL-FLK-002, CTL-GNG-001, CTL-NEGP-001, CTL-SIM-001, CTL-SIM-002, EMO-EST-001, LAN-SWITCH-001, LAN-SWITCH-002, MEM-TNT-001, SOC-WIT-001 |
| MK.N170 | erp_component | 10 | 5 | EMO-FACE-001, LAN-VWFA-001, MEM-CFMT-001, PER-BODY-001, PER-CAT-001, PER-FACE-001, PER-ODD-010, SOC-BIO-001, SOC-GAZE-001, SOC-SELF-001 |
| MK.low_freq_kinematics | oscillatory | 9 | 1 | MOT-ATT-003, MOT-GRASP-003, MOT-HW-002, MOT-ME-005, MOT-MI-003, MOT-REACH-001, MOT-REACH-002, MOT-TRACK-001, MOT-TRACK-002 |
| MK.slow_wave | oscillatory | 9 | 2 | MEM-TMR-001, MEM-TMR-002, STA-ANES-001, STA-CLAS-001, STA-DREAM-001, STA-RESP-001, STA-SD-001, STA-SLP-001, STA-SLP-002 |
| MK.N1_visual | erp_component | 8 | 2 | CTL-ANT-001, CTL-ANT-002, PER-CROWD-001, PER-CROWD-002, PER-CUE-001, PER-CUE-002, PER-IC-001, PER-INTMOD-001 |
| MK.P2_auditory | erp_component | 8 | 5 | EMO-SOUND-001, ERR-AAF-001, MOT-SATT-001, PER-ACC-001, PER-AEP-001, PER-GAPD-001, STA-PROBE-001, STA-PROBE-002 |
| MK.frontal_alpha_asymmetry | oscillatory | 8 | 1 | EMO-AAT-001, EMO-AAT-002, EMO-FILM-001, EMO-FILM-002, EMO-FILM-003, EMO-FILM-004, EMO-STRESS-001, EMO-STRESS-002 |
| MK.BOLD_frontopolar | hemodynamic | 7 | 3 | CTL-ANAL-001, CTL-HRULE-001, ERR-BANDIT-001, MEM-META-001, MEM-META-002, MEM-PM-001, MEM-PM-002 |
| MK.CNV | erp_component | 7 | 2 | CTL-ANT-001, CTL-ANT-002, CTL-CNV-001, CTL-CPT-002, PER-GAZSEL-001, PER-TIMING-001, PER-TIMING-002 |
| MK.ErrP | erp_component | 7 | 1 | ERR-ADAPT-001, ERR-ERRP-001, ERR-ERRP-002, ERR-ERRP-003, ERR-ERRP-004, ERR-OBS-001, ERR-VRPE-001 |
| MK.LRP | erp_component | 7 | 2 | CTL-FLK-002, CTL-MRP-001, CTL-NUM-002, CTL-SIM-001, CTL-SIM-002, MOT-RT-001, MOT-SRT-001 |
| MK.MRCP | erp_component | 7 | 1 | MOT-BRAKE-001, MOT-IB-001, MOT-KMI-001, MOT-LIBET-001, MOT-MRCP-001, MOT-MRCP-002, MOT-MRCP-003 |
| MK.motor_cortical_spiking | single_unit | 7 | 2 | LAN-OVS-003, MOT-ATT-001, MOT-CURSOR-001, MOT-CURSOR-003, MOT-GRASP-001, MOT-HW-001, MOT-REACH-001 |
| MK.BOLD_TPJ | hemodynamic | 6 | 1 | SOC-ANIM-001, SOC-IMIT-001, SOC-RME-001, SOC-TOM-001, SOC-TOM-002, SOC-VPT-001 |
| MK.BOLD_left_IFG | hemodynamic | 6 | 3 | CTL-HAYL-001, LAN-FIG-002, LAN-SPROD-001, LAN-TONE-001, MEM-PHON-001, MEM-RPT-001 |
| MK.P1_visual | erp_component | 6 | 3 | EMO-DOT-001, PER-BR-003, PER-CUE-001, PER-CUE-002, PER-ORIDISC-001, SOC-GAZE-001 |
| MK.affective_band_power | oscillatory | 6 | 1 | EMO-AUTO-001, EMO-FILM-001, EMO-FILM-002, EMO-FILM-003, EMO-FILM-004, EMO-FRUST-002 |
| MK.ASSR | steady_state | 5 | 1 | SSR-ASSR-001, SSR-ASSR-002, SSR-ASSR-003, SSR-AV40-001, SSR-BINB-001 |
| MK.BOLD_oculomotor | hemodynamic | 5 | 3 | CTL-AS-001, MEM-SWM-002, MOT-PURS-001, MOT-SACC-001, MOT-SACC-002 |
| MK.BOLD_pSTS | hemodynamic | 5 | 2 | PER-LIPR-001, SOC-BIO-001, SOC-GAZE-001, SOC-GAZE-002, SOC-TRAIT-001 |
| MK.BOLD_premotor_parietal | hemodynamic | 5 | 3 | MOT-OBS-001, MOT-PANT-001, PER-BOI-001, PER-BOI-002, SOC-AGENCY-001 |
| MK.BOLD_stimulated_region | hemodynamic | 5 | 1 | STM-ACUP-001, STM-TDCS-001, STM-TI-001, STM-TMSFMRI-001, STM-TUS-001 |
| MK.CDA | erp_component | 5 | 3 | CTL-ENUM-001, MEM-CD-001, MEM-CD-002, MEM-CD-003, PER-MOT-001 |
| MK.DMN_connectivity | connectivity | 5 | 2 | CTL-CPT-003, STA-HYPN-001, STA-MW-001, STA-PSY-001, STA-REST-001 |
| MK.Pe | erp_component | 5 | 2 | CTL-CONF-001, CTL-FLK-001, CTL-FLK-002, ERR-AWARE-001, ERR-AWARE-002 |
| MK.alpha_lateralization | oscillatory | 5 | 2 | MEM-RC-001, MEM-SWM-002, PER-CVA-001, PER-CVA-002, PER-CVA-003 |
| MK.gamma_power | oscillatory | 5 | 3 | MEM-DMS-001, PER-TONIC-001, PER-TONIC-002, STA-LUCID-001, STA-LUCID-002 |
| MK.sleep_spindle | oscillatory | 5 | 2 | MEM-TMR-001, MEM-TMR-002, STA-CLAS-001, STA-SLP-001, STA-SLP-002 |
| MK.BOLD_parahippocampal | hemodynamic | 4 | 3 | EMO-CONS-001, IMG-CMD-001, IMG-CMD-003, MOT-MI-013 |
| MK.Dm | erp_component | 4 | 1 | MEM-FR-001, MEM-FR-002, MEM-PA-001, MEM-SME-001 |
| MK.FN400 | erp_component | 4 | 1 | MEM-DRM-001, MEM-ON-001, MEM-ON-002, MEM-ON-003 |
| MK.LEP | erp_component | 4 | 1 | PER-LEP-001, PER-LEP-002, PER-LEP-003, PER-PLAC-002 |
| MK.N2_posterior | erp_component | 4 | 2 | PER-CLOS-001, PER-FIGGR-001, PER-NAVON-001, SOC-BIO-001 |
| MK.N2pc | erp_component | 4 | 3 | CTL-ENUM-001, EMO-DOT-001, PER-CTXC-001, PER-VS-001 |
| MK.NoGo_P3 | erp_component | 4 | 1 | CTL-GNG-001, CTL-SART-001, CTL-SST-001, CTL-SST-002 |
| MK.P3a | erp_component | 4 | 3 | EMO-STARTLE-001, PER-ODD-002, STA-PROBE-001, STA-PROBE-002 |
| MK.P600 | erp_component | 4 | 1 | LAN-AGL-001, LAN-P600-001, LAN-P600-002, LAN-SC-001 |
| MK.TEP | erp_component | 4 | 1 | STM-PAS-001, STM-RTMS-001, STM-RTMS-002, STM-TEP-001 |
| MK.VAN | erp_component | 4 | 1 | PER-CB-001, PER-IB-001, PER-MASK-001, PER-MASK-002 |
| MK.parietal_old_new | erp_component | 4 | 1 | MEM-DRM-001, MEM-ON-001, MEM-ON-002, MEM-ON-003 |
| MK.presaccadic_potential | erp_component | 4 | 2 | CTL-AS-001, MOT-SACC-001, MOT-SACC-002, MOT-SACC-003 |
| MK.speech_envelope_tracking | oscillatory | 4 | 2 | LAN-NAT-001, LAN-SPIN-002, PER-AAD-001, PER-MUSAT-002 |
| MK.theta_drowsiness | oscillatory | 4 | 1 | STA-DRV-001, STA-DRV-002, STA-PVT-001, STA-SD-001 |
| MK.AV_interaction_ERP | erp_component | 3 | 1 | PER-MSI-001, PER-MSI-002, PER-MSI-003 |
| MK.BOLD_posterior_insula | hemodynamic | 3 | 2 | EMO-TOUCH-001, PER-TEXT-001, PER-THERM-001 |
| MK.BOLD_vestibular_cortex | hemodynamic | 3 | 2 | PER-VECT-001, STM-CALOR-001, STM-GVS-001 |
| MK.EPN | erp_component | 3 | 1 | EMO-FACE-001, EMO-IAPS-001, EMO-WORD-001 |
| MK.ERN | erp_component | 3 | 2 | CTL-FLK-001, CTL-FLK-002, ERR-AWARE-002 |
| MK.ISC | connectivity | 3 | 3 | PER-NAT-001, SOC-STORY-001, STA-ENG-001 |
| MK.N140_somatosensory | erp_component | 3 | 2 | PER-TACT-001, STM-TACEP-001, STM-TACEP-002 |
| MK.N450 | erp_component | 3 | 1 | CTL-STR-001, CTL-STR-002, CTL-STR-003 |
| MK.SEP_N20 | erp_component | 3 | 1 | STM-PAS-001, STM-SEP-001, STM-TUS-001 |
| MK.SSSEP | steady_state | 3 | 2 | MEM-VTWM-001, SSR-SSSEP-001, SSR-SSSEP-002 |
| MK.cVEP | steady_state | 3 | 1 | SSR-CVEP-001, SSR-CVEP-002, SSR-CVEP-003 |
| MK.hippocampal_theta | oscillatory | 3 | 1 | MEM-NAV-001, MEM-NAV-003, MEM-PA-001 |
| MK.interbrain_synchrony | connectivity | 3 | 1 | SOC-DIAL-001, SOC-EYE-001, SOC-JA-001 |
| MK.oERN | erp_component | 3 | 1 | ERR-OBS-001, ERR-OBS-002, ERR-OBS-003 |
| MK.tES_power_aftereffect | oscillatory | 3 | 1 | STM-TACS-001, STM-TDCS-001, STM-TRNS-001 |

## 5. 每个标记物的范式数

### 5.1 分布

| 使用该标记物的范式数 | 标记物数 |
|---|---|
| 1 | 30 |
| 2 | 19 |
| 3 | 15 |
| 4 | 15 |
| 5 | 11 |
| 6 | 4 |
| 7 | 6 |
| 8 | 3 |
| 9 | 2 |
| 10 | 1 |
| 11 | 4 |
| 14 | 3 |
| 15 | 1 |
| 16 | 1 |
| 17 | 3 |
| 18 | 2 |
| 19 | 1 |
| 20 | 1 |
| 21 | 3 |
| 23 | 2 |
| 24 | 2 |
| 33 | 1 |
| 37 | 1 |
| 47 | 1 |
| 52 | 1 |

### 5.2 全表

| 标记物 | 类型 | 范式数 | 范式 |
|---|---|---|---|
| MK.ABR | erp_component | 2 | PER-ABR-001, STM-CIEP-001 |
| MK.ASSR | steady_state | 5 | SSR-ASSR-001, SSR-ASSR-002, SSR-ASSR-003, SSR-AV40-001, SSR-BINB-001 |
| MK.AV_interaction_ERP | erp_component | 3 | PER-MSI-001, PER-MSI-002, PER-MSI-003 |
| MK.BOLD_TPJ | hemodynamic | 6 | SOC-ANIM-001, SOC-IMIT-001, SOC-RME-001, SOC-TOM-001, SOC-TOM-002, SOC-VPT-001 |
| MK.BOLD_amygdala | hemodynamic | 20 | CTL-AMBIG-001, EMO-AUTO-001, EMO-FACE-001, EMO-FACE-002, EMO-FACE-003, EMO-FC-001, EMO-FC-002, EMO-FC-003, EMO-IAPS-001, EMO-ODOR-001, EMO-REG-002, EMO-THREAT-001, ERR-PIT-001, IMG-EMO-001, MEM-EMOENC-001, SOC-HIER-001, SOC-TRAIT-001, STA-ALC-001, STA-NF-002, STM-ACUP-002 |
| MK.BOLD_anterior_insula | hemodynamic | 21 | CTL-BEADS-001, CTL-CURIO-002, EMO-AGGR-001, EMO-CHILL-001, EMO-FRUST-001, EMO-LOVE-001, EMO-THREAT-001, MOT-SWAL-001, PER-BLADR-001, PER-FLAVOR-001, PER-ITCH-001, PER-PLAC-001, PER-TGI-001, PER-TONIC-001, PER-VISC-001, SOC-AGENCY-001, SOC-DECEP-001, SOC-PAIN-001, SOC-PAIN-002, SOC-UG-001, STM-ACUP-001 |
| MK.BOLD_auditory_cortex | hemodynamic | 11 | IMG-AUD-001, IMG-AUD-002, LAN-SING-001, LAN-SPIN-001, PER-AUDLOC-001, PER-ECHO-001, PER-LIPR-001, PER-PITCH-002, PER-SPCHLOC-001, PER-TON-001, PER-VOICE-001 |
| MK.BOLD_category_selective | hemodynamic | 19 | CTL-PDM-003, EMO-BABY-001, IMG-VIS-001, IMG-VIS-002, LAN-SL-002, LAN-VWFA-001, MEM-CFMT-001, MEM-RIF-001, MEM-RPRIM-001, PER-BODY-001, PER-CAT-001, PER-CAT-002, PER-CLOS-001, PER-CONTI-001, PER-FACE-001, PER-FACE-002, PER-HAPT-001, PER-SCENE-001, PER-SENSUB-001 |
| MK.BOLD_dACC | hemodynamic | 18 | CTL-EFF-001, CTL-FORAGE-001, CTL-MSIT-001, CTL-STR-003, EMO-AGGR-001, EMO-CREAC-002, PER-BLADR-001, PER-ITCH-001, PER-PLAC-001, PER-TGI-001, PER-VISC-001, SOC-ADVICE-001, SOC-CONF-001, SOC-CYB-001, SOC-DECEP-001, SOC-SFB-001, STA-HYPN-001, STA-KET-001 |
| MK.BOLD_dlPFC | hemodynamic | 24 | CTL-BART-001, CTL-HRULE-001, CTL-PDM-003, CTL-RNG-001, CTL-TOL-001, CTL-VBC-002, CTL-WASON-001, CTL-WCST-001, CTL-WCST-002, ERR-CAUS-001, ERR-PROTO-003, MEM-DF-001, MEM-DMS-002, MEM-FR-003, MEM-RECJ-001, MEM-RSPAN-001, MEM-SWM-002, MEM-SWM-003, PER-PLAC-001, SOC-DECEP-001, SOC-OBSL-001, SOC-TPP-001, STA-KET-001, STM-LIGHT-001 |
| MK.BOLD_frontoparietal | hemodynamic | 23 | CTL-BEADS-001, CTL-NUM-001, CTL-NUM-004, CTL-RAVEN-001, CTL-SYLL-001, ERR-AWARE-003, IMG-ROT-001, IMG-ROT-002, MEM-DMS-002, MEM-NBK-001, MEM-NBK-002, MEM-NBK-003, MEM-NBK-004, MEM-PR-001, MEM-RSPAN-001, MEM-SWM-001, MEM-SWM-003, MEM-VTWM-001, MOT-SACC-002, PER-LINEB-001, PER-MOT-001, PER-VILL-001, STM-LIGHT-001 |
| MK.BOLD_frontopolar | hemodynamic | 7 | CTL-ANAL-001, CTL-HRULE-001, ERR-BANDIT-001, MEM-META-001, MEM-META-002, MEM-PM-001, MEM-PM-002 |
| MK.BOLD_hippocampus | hemodynamic | 21 | CTL-CURIO-001, ERR-EYEBL-001, LAN-SL-002, MEM-AI-001, MEM-EFT-001, MEM-MISINF-001, MEM-MST-001, MEM-MST-002, MEM-NAV-001, MEM-NAV-002, MEM-NAV-003, MEM-PA-001, MEM-PA-002, MEM-PA-003, MEM-RMEM-001, MEM-SME-001, MEM-TEST-001, MEM-TMR-002, MEM-TNT-001, PER-CTXC-001, STM-ACUP-002 |
| MK.BOLD_language_network | hemodynamic | 18 | LAN-FIG-002, LAN-LOC-001, LAN-LOC-002, LAN-PHA-001, LAN-PN-001, LAN-PN-002, LAN-RA-001, LAN-SC-001, LAN-SC-002, LAN-SEMD-001, LAN-SHADOW-001, LAN-SPIN-001, LAN-SPROD-001, LAN-TONE-001, LAN-VG-001, MEM-PHON-001, PER-SPCHLOC-001, SOC-STORY-001 |
| MK.BOLD_left_IFG | hemodynamic | 6 | CTL-HAYL-001, LAN-FIG-002, LAN-SPROD-001, LAN-TONE-001, MEM-PHON-001, MEM-RPT-001 |
| MK.BOLD_mPFC | hemodynamic | 11 | IMG-EMO-001, MEM-AI-001, MEM-EFT-001, MEM-SRE-001, MEM-TEST-001, SOC-ADVICE-001, SOC-ANIM-001, SOC-HIER-001, SOC-MORAL-001, SOC-MPG-001, SOC-RME-001 |
| MK.BOLD_motor_network | hemodynamic | 17 | CTL-PDM-004, ERR-ADAPT-003, ERR-EYEBL-001, IMG-CMD-001, IMG-CMD-003, IMG-ROT-002, LAN-SHADOW-001, LAN-SING-001, MOT-ME-001, MOT-ME-004, MOT-MI-013, MOT-MIRR-001, MOT-MSL-001, MOT-PANT-001, MOT-SMS-001, MOT-SWAL-001, STM-VIB-001 |
| MK.BOLD_oculomotor | hemodynamic | 5 | CTL-AS-001, MEM-SWM-002, MOT-PURS-001, MOT-SACC-001, MOT-SACC-002 |
| MK.BOLD_olfactory_cortex | hemodynamic | 2 | EMO-ODOR-001, IMG-OLF-001 |
| MK.BOLD_pSTS | hemodynamic | 5 | PER-LIPR-001, SOC-BIO-001, SOC-GAZE-001, SOC-GAZE-002, SOC-TRAIT-001 |
| MK.BOLD_parahippocampal | hemodynamic | 4 | EMO-CONS-001, IMG-CMD-001, IMG-CMD-003, MOT-MI-013 |
| MK.BOLD_posterior_insula | hemodynamic | 3 | EMO-TOUCH-001, PER-TEXT-001, PER-THERM-001 |
| MK.BOLD_premotor_parietal | hemodynamic | 5 | MOT-OBS-001, MOT-PANT-001, PER-BOI-001, PER-BOI-002, SOC-AGENCY-001 |
| MK.BOLD_stimulated_region | hemodynamic | 5 | STM-ACUP-001, STM-TDCS-001, STM-TI-001, STM-TMSFMRI-001, STM-TUS-001 |
| MK.BOLD_striatum_reward | hemodynamic | 37 | CTL-AMBIG-001, CTL-CURIO-001, CTL-CURIO-002, CTL-DD-001, CTL-MIXG-001, CTL-PDM-004, EMO-AGGR-001, EMO-BABY-001, EMO-CHILL-001, EMO-CREAC-001, EMO-HUMOR-001, EMO-LOVE-001, EMO-MID-001, EMO-MID-002, ERR-APC-001, ERR-AVOID-001, ERR-DEVAL-002, ERR-GAM-004, ERR-INST-001, ERR-PCL-001, ERR-PIT-001, ERR-PRL-001, ERR-PROTO-003, ERR-TS-001, ERR-TS-002, MEM-RMEM-001, SOC-ADVICE-001, SOC-CONF-001, SOC-GAZE-002, SOC-HIER-001, SOC-OBSL-001, SOC-PGG-001, SOC-PGG-002, SOC-TRUST-001, SOC-TRUST-002, SOC-TRUST-003, STA-ALC-001 |
| MK.BOLD_vestibular_cortex | hemodynamic | 3 | PER-VECT-001, STM-CALOR-001, STM-GVS-001 |
| MK.BOLD_visual_cortex | hemodynamic | 21 | ERR-PROTO-001, ERR-PROTO-002, IMG-VIS-001, LAN-BRAIL-001, MEM-PR-001, PER-AMOT-001, PER-BR-001, PER-COLOR-001, PER-CONTI-001, PER-CRF-001, PER-ECHO-001, PER-MAE-001, PER-MOTLOC-001, PER-NAT-001, PER-NAT-002, PER-ORIDEC-001, PER-RET-001, PER-RET-002, PER-STEREO-001, PER-VECT-001, PER-VILL-001 |
| MK.BOLD_vmPFC_value | hemodynamic | 14 | CTL-DD-001, CTL-IGT-001, CTL-MIXG-001, CTL-VBC-001, CTL-VBC-002, CTL-WCST-002, EMO-AEST-001, EMO-CONS-001, ERR-AVOID-001, ERR-DEVAL-001, ERR-DEVAL-002, PER-FLAVOR-001, SOC-DICT-001, SOC-DICT-002 |
| MK.CCEP | erp_component | 1 | STM-CCEP-001 |
| MK.CDA | erp_component | 5 | CTL-ENUM-001, MEM-CD-001, MEM-CD-002, MEM-CD-003, PER-MOT-001 |
| MK.CNV | erp_component | 7 | CTL-ANT-001, CTL-ANT-002, CTL-CNV-001, CTL-CPT-002, PER-GAZSEL-001, PER-TIMING-001, PER-TIMING-002 |
| MK.CPP | erp_component | 2 | CTL-PDM-001, CTL-PDM-002 |
| MK.CPS | erp_component | 2 | LAN-CPS-001, LAN-CPS-002 |
| MK.DBS_cortical_EP | erp_component | 1 | STM-DBSEP-001 |
| MK.DMN_connectivity | connectivity | 5 | CTL-CPT-003, STA-HYPN-001, STA-MW-001, STA-PSY-001, STA-REST-001 |
| MK.Dm | erp_component | 4 | MEM-FR-001, MEM-FR-002, MEM-PA-001, MEM-SME-001 |
| MK.EPN | erp_component | 3 | EMO-FACE-001, EMO-IAPS-001, EMO-WORD-001 |
| MK.ERAN | erp_component | 2 | LAN-AGL-001, LAN-MUS-001 |
| MK.ERN | erp_component | 3 | CTL-FLK-001, CTL-FLK-002, ERR-AWARE-002 |
| MK.ERNA | field_potential | 1 | STM-DBSEP-001 |
| MK.ErrP | erp_component | 7 | ERR-ADAPT-001, ERR-ERRP-001, ERR-ERRP-002, ERR-ERRP-003, ERR-ERRP-004, ERR-OBS-001, ERR-VRPE-001 |
| MK.FFR | steady_state | 2 | SSR-FFR-001, SSR-FFR-002 |
| MK.FN400 | erp_component | 4 | MEM-DRM-001, MEM-ON-001, MEM-ON-002, MEM-ON-003 |
| MK.FPAS_oddball | steady_state | 1 | SSR-FPAS-001 |
| MK.FPVS_oddball | steady_state | 2 | SSR-FPVS-001, SSR-FPVS-002 |
| MK.FRN | erp_component | 24 | CTL-BART-001, CTL-IGT-001, EMO-MID-001, EMO-MID-002, ERR-ADAPT-001, ERR-ADAPT-002, ERR-BANDIT-001, ERR-GAM-001, ERR-GAM-002, ERR-GAM-003, ERR-GAM-004, ERR-INST-001, ERR-PRL-001, ERR-PRT-001, ERR-PSEL-001, ERR-TE-001, ERR-TS-001, ERR-TS-002, SOC-CONF-001, SOC-PGG-001, SOC-PGG-002, SOC-TRUST-001, SOC-TRUST-002, SOC-UG-001 |
| MK.FRP | erp_component | 2 | LAN-READ-001, PER-GAZSEL-001 |
| MK.GEP | erp_component | 1 | PER-GEP-001 |
| MK.HEP | erp_component | 2 | PER-HBD-001, PER-HBD-002 |
| MK.HbO_prefrontal | hemodynamic | 14 | CTL-TMT-001, CTL-TOL-001, CTL-WCST-001, EMO-STRESS-001, EMO-STRESS-002, IMG-MA-001, LAN-VF-001, LAN-VF-002, LAN-VF-003, MEM-NBK-001, MEM-NBK-002, STA-EXER-001, STA-MATB-001, STA-RESP-002 |
| MK.ISC | connectivity | 3 | PER-NAT-001, SOC-STORY-001, STA-ENG-001 |
| MK.LEP | erp_component | 4 | PER-LEP-001, PER-LEP-002, PER-LEP-003, PER-PLAC-002 |
| MK.LPP | erp_component | 14 | EMO-APRIME-001, EMO-CREAC-001, EMO-EST-001, EMO-FC-001, EMO-FC-002, EMO-IAPS-001, EMO-REG-001, EMO-REG-002, EMO-SOUND-001, EMO-WORD-001, MEM-SRE-001, SOC-IAT-001, SOC-PAIN-001, SOC-PAIN-002 |
| MK.LRP | erp_component | 7 | CTL-FLK-002, CTL-MRP-001, CTL-NUM-002, CTL-SIM-001, CTL-SIM-002, MOT-RT-001, MOT-SRT-001 |
| MK.MLR | erp_component | 1 | PER-MLR-001 |
| MK.MMN | erp_component | 11 | LAN-PCAT-001, LAN-PHA-001, PER-AMASK-001, PER-LG-001, PER-MMN-001, PER-MMN-002, PER-MMN-003, PER-MMN-004, PER-REGTR-001, PER-SMMN-001, PER-STREAM-001 |
| MK.MRCP | erp_component | 7 | MOT-BRAKE-001, MOT-IB-001, MOT-KMI-001, MOT-LIBET-001, MOT-MRCP-001, MOT-MRCP-002, MOT-MRCP-003 |
| MK.N140_somatosensory | erp_component | 3 | PER-TACT-001, STM-TACEP-001, STM-TACEP-002 |
| MK.N170 | erp_component | 10 | EMO-FACE-001, LAN-VWFA-001, MEM-CFMT-001, PER-BODY-001, PER-CAT-001, PER-FACE-001, PER-ODD-010, SOC-BIO-001, SOC-GAZE-001, SOC-SELF-001 |
| MK.N1_auditory | erp_component | 17 | ERR-AAF-001, LAN-SIS-001, LAN-SIS-002, MOT-IB-001, MOT-SATT-001, PER-AAD-001, PER-AAD-002, PER-ACC-001, PER-AEP-001, PER-AMASK-001, PER-GAPD-001, PER-IDEAF-001, PER-IDEAF-002, PER-INTMOD-001, PER-PITCH-001, STA-PROBE-001, STA-PROBE-002 |
| MK.N1_visual | erp_component | 8 | CTL-ANT-001, CTL-ANT-002, PER-CROWD-001, PER-CROWD-002, PER-CUE-001, PER-CUE-002, PER-IC-001, PER-INTMOD-001 |
| MK.N2_frontocentral | erp_component | 11 | CTL-FLK-001, CTL-FLK-002, CTL-GNG-001, CTL-NEGP-001, CTL-SIM-001, CTL-SIM-002, EMO-EST-001, LAN-SWITCH-001, LAN-SWITCH-002, MEM-TNT-001, SOC-WIT-001 |
| MK.N2_posterior | erp_component | 4 | PER-CLOS-001, PER-FIGGR-001, PER-NAVON-001, SOC-BIO-001 |
| MK.N2pc | erp_component | 4 | CTL-ENUM-001, EMO-DOT-001, PER-CTXC-001, PER-VS-001 |
| MK.N300_prospective | erp_component | 1 | MEM-PM-001 |
| MK.N400 | erp_component | 16 | EMO-APRIME-001, LAN-DISC-001, LAN-FIG-001, LAN-GEST-001, LAN-LDT-001, LAN-N400-001, LAN-N400-002, LAN-N400-003, LAN-N400-004, LAN-NWL-001, LAN-PN-002, LAN-PRIME-001, LAN-PRIME-002, LAN-SC-001, MEM-RPRIM-001, SOC-IAT-001 |
| MK.N450 | erp_component | 3 | CTL-STR-001, CTL-STR-002, CTL-STR-003 |
| MK.NoGo_P3 | erp_component | 4 | CTL-GNG-001, CTL-SART-001, CTL-SST-001, CTL-SST-002 |
| MK.OERP | erp_component | 1 | PER-OLF-001 |
| MK.ORN | erp_component | 1 | PER-ORN-001 |
| MK.P100_PRVEP | erp_component | 1 | PER-PRVEP-001 |
| MK.P1_visual | erp_component | 6 | EMO-DOT-001, PER-BR-003, PER-CUE-001, PER-CUE-002, PER-ORIDISC-001, SOC-GAZE-001 |
| MK.P2_auditory | erp_component | 8 | EMO-SOUND-001, ERR-AAF-001, MOT-SATT-001, PER-ACC-001, PER-AEP-001, PER-GAPD-001, STA-PROBE-001, STA-PROBE-002 |
| MK.P2_visual | erp_component | 2 | SOC-RACE-001, SOC-WIT-001 |
| MK.P2p_numerical_distance | erp_component | 2 | CTL-NUM-001, CTL-NUM-003 |
| MK.P3a | erp_component | 4 | EMO-STARTLE-001, PER-ODD-002, STA-PROBE-001, STA-PROBE-002 |
| MK.P3b | erp_component | 47 | CTL-ANT-001, CTL-ANT-002, CTL-CPT-001, CTL-CPT-002, CTL-CPT-004, CTL-DT-001, CTL-WCST-001, EMO-CREAC-001, EMO-MID-002, ERR-ADAPT-002, ERR-CHGPT-001, ERR-CHGPT-002, MEM-CIT-001, MEM-CIT-002, MEM-NBK-001, MEM-NBK-002, MOT-BRAKE-001, PER-AB-001, PER-BR-003, PER-IB-001, PER-IDEAF-001, PER-IDEAF-002, PER-LG-001, PER-MASK-001, PER-MASK-002, PER-MUSAT-001, PER-NAVON-001, PER-ODD-001, PER-ODD-002, PER-ODD-003, PER-ODD-004, PER-ODD-005, PER-ODD-006, PER-ODD-007, PER-ODD-008, PER-ODD-009, PER-ODD-010, PER-ODD-011, PER-ODD-012, PER-TACT-001, SOC-CYB-001, SOC-NAME-001, SOC-NAME-002, SOC-SELF-001, STA-MW-001, STA-MW-002, STM-TAVNS-001 |
| MK.P50_gating | erp_component | 1 | PER-GATE-001 |
| MK.P600 | erp_component | 4 | LAN-AGL-001, LAN-P600-001, LAN-P600-002, LAN-SC-001 |
| MK.Pd | erp_component | 1 | PER-ADDS-001 |
| MK.Pe | erp_component | 5 | CTL-CONF-001, CTL-FLK-001, CTL-FLK-002, ERR-AWARE-001, ERR-AWARE-002 |
| MK.RREP | erp_component | 1 | PER-RREP-001 |
| MK.SCP | erp_component | 2 | STA-SCP-001, STA-SCP-002 |
| MK.SEP_N20 | erp_component | 3 | STM-PAS-001, STM-SEP-001, STM-TUS-001 |
| MK.SMR_ERD | oscillatory | 52 | EMO-FRUST-002, IMG-CMD-001, IMG-CMD-002, IMG-SAO-001, IMG-SAO-002, IMG-TACT-001, MOT-ATT-001, MOT-ATT-002, MOT-ATT-003, MOT-ATT-004, MOT-ATT-005, MOT-BIMAN-001, MOT-CURSOR-001, MOT-CURSOR-002, MOT-FORCE-001, MOT-GRASP-001, MOT-GRASP-003, MOT-GRASP-004, MOT-KMI-001, MOT-KMI-002, MOT-ME-001, MOT-ME-002, MOT-ME-003, MOT-ME-004, MOT-ME-005, MOT-ME-006, MOT-MI-001, MOT-MI-002, MOT-MI-003, MOT-MI-004, MOT-MI-005, MOT-MI-006, MOT-MI-007, MOT-MI-008, MOT-MI-009, MOT-MI-010, MOT-MI-011, MOT-MI-012, MOT-MI-014, MOT-MSL-001, MOT-MVF-001, MOT-OBS-001, MOT-PASS-001, MOT-SMS-001, MOT-SRT-001, MOT-SWAL-001, MOT-SWAL-002, SOC-IMIT-001, SOC-JA-001, STA-GAME-001, STA-NF-001, STM-PHTMS-001 |
| MK.SPN | erp_component | 1 | PER-SPN-001 |
| MK.SSEP_beat | steady_state | 1 | SSR-BEAT-001 |
| MK.SSEP_nociceptive | steady_state | 1 | SSR-NSSEP-001 |
| MK.SSMVEP | steady_state | 1 | SSR-SSMVEP-001 |
| MK.SSSEP | steady_state | 3 | MEM-VTWM-001, SSR-SSSEP-001, SSR-SSSEP-002 |
| MK.SSVEP | steady_state | 15 | PER-BR-002, PER-FBA-001, PER-FBA-002, PER-SURR-001, SSR-AV40-001, SSR-SSVEP-001, SSR-SSVEP-002, SSR-SSVEP-003, SSR-SSVEP-004, SSR-SSVEP-005, SSR-SSVEP-007, SSR-SSVEP-008, SSR-SSVEP-009, SSR-SWEEP-001, SSR-SWEEP-002 |
| MK.TEP | erp_component | 4 | STM-PAS-001, STM-RTMS-001, STM-RTMS-002, STM-TEP-001 |
| MK.VAN | erp_component | 4 | PER-CB-001, PER-IB-001, PER-MASK-001, PER-MASK-002 |
| MK.affective_band_power | oscillatory | 6 | EMO-AUTO-001, EMO-FILM-001, EMO-FILM-002, EMO-FILM-003, EMO-FILM-004, EMO-FRUST-002 |
| MK.alpha_lateralization | oscillatory | 5 | MEM-RC-001, MEM-SWM-002, PER-CVA-001, PER-CVA-002, PER-CVA-003 |
| MK.alpha_posterior | oscillatory | 33 | CTL-AUT-001, CTL-CPT-004, CTL-RAT-001, CTL-SART-001, IMG-ROT-001, IMG-VIS-001, MEM-CSPAN-001, MEM-CSPAN-002, MEM-CSPAN-003, MEM-DF-001, MEM-DF-002, MEM-DMS-001, MEM-NBK-001, MEM-NBK-002, MEM-SB-001, PER-INTMOD-001, SOC-VPT-001, STA-DRV-001, STA-DRV-002, STA-ENG-001, STA-FAT-001, STA-GAME-001, STA-LUCID-001, STA-MATB-001, STA-MED-001, STA-MW-001, STA-MW-002, STA-NF-001, STA-PSY-001, STA-PVT-001, STA-REST-001, STA-REST-002, STM-PBM-001 |
| MK.auditory_spatial_ERP | erp_component | 1 | PER-AUDLOC-001 |
| MK.cVEP | steady_state | 3 | SSR-CVEP-001, SSR-CVEP-002, SSR-CVEP-003 |
| MK.corticokinematic_coherence | connectivity | 1 | MOT-PASS-001 |
| MK.corticomuscular_coherence | connectivity | 1 | MOT-FORCE-001 |
| MK.flash_VEP | erp_component | 1 | PER-FVEP-001 |
| MK.frontal_alpha_anesthesia | oscillatory | 1 | STA-ANES-001 |
| MK.frontal_alpha_asymmetry | oscillatory | 8 | EMO-AAT-001, EMO-AAT-002, EMO-FILM-001, EMO-FILM-002, EMO-FILM-003, EMO-FILM-004, EMO-STRESS-001, EMO-STRESS-002 |
| MK.frontal_midline_theta | oscillatory | 23 | CTL-DT-001, CTL-RAVEN-001, CTL-SW-001, CTL-SW-002, CTL-SW-003, EMO-FC-003, ERR-OGNG-001, ERR-PSEL-001, IMG-MA-001, IMG-MA-002, MEM-CSPAN-002, MEM-CSPAN-003, MEM-DS-001, MEM-DS-002, MEM-FR-003, MEM-NAV-001, MEM-NBK-001, MEM-NBK-002, MEM-SB-001, STA-FAT-001, STA-GAME-001, STA-MATB-001, STA-MED-001 |
| MK.gamma_power | oscillatory | 5 | MEM-DMS-001, PER-TONIC-001, PER-TONIC-002, STA-LUCID-001, STA-LUCID-002 |
| MK.high_gamma | field_potential | 17 | IMG-AUD-001, IMG-SPI-001, IMG-SPI-002, IMG-SPI-003, LAN-OVS-001, LAN-OVS-002, LAN-OVS-003, LAN-PCAT-001, LAN-PN-001, LAN-SIS-001, MEM-FR-001, MOT-GRASP-001, MOT-GRASP-002, MOT-ME-001, MOT-ME-002, MOT-REACH-001, MOT-TRACK-001 |
| MK.hippocampal_theta | oscillatory | 3 | MEM-NAV-001, MEM-NAV-003, MEM-PA-001 |
| MK.interbrain_synchrony | connectivity | 3 | SOC-DIAL-001, SOC-EYE-001, SOC-JA-001 |
| MK.interhemispheric_coherence | connectivity | 1 | MOT-BIMAN-001 |
| MK.intermodulation | steady_state | 1 | SSR-IM-001 |
| MK.left_anterior_negativity | erp_component | 1 | LAN-P600-001 |
| MK.linguistic_structure_tracking | steady_state | 2 | LAN-HIER-001, LAN-SL-001 |
| MK.low_freq_kinematics | oscillatory | 9 | MOT-ATT-003, MOT-GRASP-003, MOT-HW-002, MOT-ME-005, MOT-MI-003, MOT-REACH-001, MOT-REACH-002, MOT-TRACK-001, MOT-TRACK-002 |
| MK.mVEP | erp_component | 2 | PER-MVEP-001, PER-MVEP-002 |
| MK.motor_cortical_spiking | single_unit | 7 | LAN-OVS-003, MOT-ATT-001, MOT-CURSOR-001, MOT-CURSOR-003, MOT-GRASP-001, MOT-HW-001, MOT-REACH-001 |
| MK.oERN | erp_component | 3 | ERR-OBS-001, ERR-OBS-002, ERR-OBS-003 |
| MK.omission_response | erp_component | 2 | PER-OMIT-001, PER-OMIT-002 |
| MK.oscillatory_entrainment | oscillatory | 2 | SSR-RVS-001, STM-TACS-001 |
| MK.parietal_old_new | erp_component | 4 | MEM-DRM-001, MEM-ON-001, MEM-ON-002, MEM-ON-003 |
| MK.perturbation_N1 | erp_component | 1 | MOT-PERT-001 |
| MK.presaccadic_potential | erp_component | 4 | CTL-AS-001, MOT-SACC-001, MOT-SACC-002, MOT-SACC-003 |
| MK.prestimulus_alpha_phase | oscillatory | 2 | PER-TIME-001, PER-TIME-002 |
| MK.rIFG_beta | oscillatory | 2 | CTL-SST-001, CTL-SST-002 |
| MK.right_frontal_old_new | erp_component | 1 | MEM-SRC-001 |
| MK.sleep_spindle | oscillatory | 5 | MEM-TMR-001, MEM-TMR-002, STA-CLAS-001, STA-SLP-001, STA-SLP-002 |
| MK.slow_wave | oscillatory | 9 | MEM-TMR-001, MEM-TMR-002, STA-ANES-001, STA-CLAS-001, STA-DREAM-001, STA-RESP-001, STA-SD-001, STA-SLP-001, STA-SLP-002 |
| MK.speech_envelope_tracking | oscillatory | 4 | LAN-NAT-001, LAN-SPIN-002, PER-AAD-001, PER-MUSAT-002 |
| MK.startle_blink | peripheral_physiology | 1 | EMO-STARTLE-001 |
| MK.subthalamic_beta | oscillatory | 1 | STM-ADBS-001 |
| MK.switch_positivity | erp_component | 2 | CTL-SW-001, CTL-SW-002 |
| MK.tES_power_aftereffect | oscillatory | 3 | STM-TACS-001, STM-TDCS-001, STM-TRNS-001 |
| MK.theta_drowsiness | oscillatory | 4 | STA-DRV-001, STA-DRV-002, STA-PVT-001, STA-SD-001 |
| MK.vMMN | erp_component | 1 | PER-VMMN-001 |

## 6. 零覆盖空白

下表中的 · 表示该组合目前没有任何范式。并非每个空格都是缺口（例如 PET × 稳态响应在方法上不适用），但它们是第二遍和新候选检索的检查清单。

### 6.1 记录模态 × 族

|  | perception | motor | steady_state | error | language | memory | emotion | control | imagery | social | state | stimulation |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EEG | 98 | 58 | 30 | 29 | 34 | 40 | 26 | 40 | 14 | 22 | 27 | 18 |
| MEG | 37 | 13 | 6 | · | 9 | 4 | 1 | 1 | · | · | 3 | 4 |
| fNIRS | · | 3 | · | · | 4 | 3 | 1 | 3 | 3 | 4 | 8 | 1 |
| fMRI | 51 | 17 | · | 24 | 26 | 49 | 33 | 48 | 12 | 34 | 14 | 14 |
| ECoG | 3 | 10 | · | · | 9 | · | · | · | 2 | · | · | 1 |
| sEEG | · | · | · | · | · | 4 | · | · | 1 | · | · | 1 |
| intracortical | · | 8 | · | · | 1 | · | · | 1 | 1 | · | · | · |
| fUS | · | · | · | · | · | · | · | · | · | · | · | · |
| PET | 7 | 2 | · | 2 | 4 | 3 | 3 | 3 | 5 | 3 | · | 1 |
| other | · | · | · | · | · | · | 1 | · | · | · | · | 2 |

（· = 0）

### 6.2 刺激模态 × 族

|  | perception | motor | steady_state | error | language | memory | emotion | control | imagery | social | state | stimulation |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| visual | 77 | 54 | 19 | 39 | 34 | 58 | 34 | 58 | 11 | 39 | 15 | 2 |
| auditory | 44 | 11 | 9 | 4 | 26 | 20 | 12 | 8 | 9 | 6 | 8 | 1 |
| somatosensory | 21 | 4 | 3 | 3 | 1 | 1 | 2 | · | 2 | · | 1 | 8 |
| olfactory | 2 | · | · | · | · | 1 | 1 | · | 1 | · | · | · |
| gustatory | 2 | · | · | 3 | · | · | · | · | · | · | · | · |
| electrical_stimulation | 1 | 5 | · | · | · | · | 4 | · | · | · | · | 14 |
| magnetic_stimulation | · | · | · | · | · | · | · | · | · | · | · | 6 |
| ultrasound_stimulation | · | · | · | · | · | · | · | · | · | · | · | 1 |
| motor_execution | 1 | 44 | · | 5 | 9 | · | 3 | 2 | · | 3 | 9 | · |
| mental_imagery | · | 21 | · | · | · | · | 1 | · | 16 | · | · | · |
| cognitive_task | 3 | · | · | · | 3 | 1 | 3 | 4 | 2 | · | 10 | 1 |
| resting_state | · | · | · | · | · | · | · | · | · | · | 7 | · |
| naturalistic | 1 | · | · | · | 2 | 1 | 6 | · | · | 2 | 3 | · |
| optical_stimulation | · | · | · | · | · | · | · | · | · | · | · | 1 |
| pharmacological | · | · | · | · | · | · | · | · | · | · | 4 | · |

（· = 0）

### 6.3 BCI 类别 × 族

|  | perception | motor | steady_state | error | language | memory | emotion | control | imagery | social | state | stimulation |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| active | 1 | 43 | · | · | 4 | · | 1 | · | 14 | · | 4 | · |
| reactive | 18 | · | 11 | 1 | · | · | · | · | · | 2 | · | · |
| passive | 9 | 1 | · | 7 | · | 3 | 11 | · | · | 1 | 19 | 2 |
| none | 114 | 29 | 19 | 34 | 48 | 61 | 36 | 61 | 8 | 40 | 19 | 24 |

（· = 0）

### 6.4 标记物类型 × 族（按范式–标记物关联）

|  | perception | motor | steady_state | error | language | memory | emotion | control | imagery | social | state | stimulation |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| erp_component | 101 | 17 | · | 32 | 30 | 25 | 24 | 47 | · | 22 | 10 | 13 |
| oscillatory | 10 | 50 | 1 | 2 | 2 | 28 | 16 | 11 | 9 | 3 | 38 | 7 |
| steady_state | 4 | · | 30 | · | 2 | 1 | · | · | · | · | · | · |
| hemodynamic | 58 | 16 | · | 24 | 29 | 53 | 34 | 43 | 16 | 45 | 9 | 13 |
| single_unit | · | 6 | · | · | 1 | · | · | · | · | · | · | · |
| field_potential | · | 6 | · | · | 6 | 1 | · | · | 4 | · | · | 1 |
| connectivity | 1 | 3 | · | · | · | · | · | 1 | · | 4 | 5 | · |
| peripheral_physiology | · | · | · | · | · | · | 1 | · | · | · | · | · |

（· = 0）

### 6.5 汇总

| 交叉表 | 零格数 | 总格数 |
|---|---|---|
| 记录模态 × 族 | 55 | 120 |
| 刺激模态 × 族 | 106 | 180 |
| BCI 类别 × 族 | 18 | 48 |
| 标记物类型 × 族 | 46 | 96 |

没有任何范式使用的词表取值：recording_modality: fUS

没有任何 BCI 用途（active / reactive / passive）范式的族：control

## 7. 范式类与具体范式（D-057）

范式类 `<族>-<简称>` 记录共同机制，具体范式 `<族>-<简称>-<序号>` 是一个可复现的任务配置（类别集、提示/编码、试次结构、反馈任一不同即另取序号）。schema 0.2 迁移时每个 schema 0.1 文件生成一个范式类，因此迁移刚完成时两者一一对应；sprint 2 的拆分会使比值上升。

### 7.1 按族

| 族 | 范式类 | 具体范式 | 具体范式 / 类 | ≥2 个具体范式的类 | 有 protocol |
|---|---|---|---|---|---|
| perception | 89 | 131 | 1.47 | 26 | 131 |
| motor | 29 | 65 | 2.24 | 12 | 65 |
| steady_state | 15 | 30 | 2.00 | 7 | 30 |
| error | 24 | 41 | 1.71 | 9 | 41 |
| language | 34 | 52 | 1.53 | 14 | 52 |
| memory | 38 | 63 | 1.66 | 16 | 63 |
| emotion | 27 | 40 | 1.48 | 9 | 40 |
| control | 41 | 61 | 1.49 | 12 | 61 |
| imagery | 10 | 19 | 1.90 | 7 | 19 |
| social | 33 | 41 | 1.24 | 7 | 41 |
| state | 24 | 33 | 1.38 | 9 | 33 |
| stimulation | 23 | 26 | 1.13 | 3 | 26 |

### 7.2 按工作包

| 包 | 范式类 | 具体范式 | 具体范式 / 类 | ≥2 个具体范式的类 | 有 protocol |
|---|---|---|---|---|---|
| A | 104 | 161 | 1.55 | 33 | 161 |
| B | 62 | 110 | 1.77 | 22 | 110 |
| C | 65 | 102 | 1.57 | 21 | 102 |
| D | 72 | 115 | 1.60 | 30 | 115 |
| E | 84 | 114 | 1.36 | 25 | 114 |

### 7.3 每个范式类的具体范式数

| 具体范式数 | 范式类数 |
|---|---|
| 1 | 256 |
| 2 | 87 |
| 3 | 29 |
| 4 | 10 |
| 5 | 1 |
| 6 | 1 |
| 8 | 1 |
| 12 | 1 |
| 14 | 1 |

### 7.4 每个范式类中已写 `protocol` 的具体范式数

| 有 protocol 的具体范式数 | 范式类数 |
|---|---|
| 1 | 256 |
| 2 | 87 |
| 3 | 29 |
| 4 | 10 |
| 5 | 1 |
| 6 | 1 |
| 8 | 1 |
| 12 | 1 |
| 14 | 1 |

### 7.5 有多个具体范式的范式类

| 范式类 | 具体范式数 | 具体范式 |
|---|---|---|
| MOT-MI | 14 | MOT-MI-001, MOT-MI-002, MOT-MI-003, MOT-MI-004, MOT-MI-005, MOT-MI-006, MOT-MI-007, MOT-MI-008, MOT-MI-009, MOT-MI-010, MOT-MI-011, MOT-MI-012, MOT-MI-013, MOT-MI-014 |
| PER-ODD | 12 | PER-ODD-001, PER-ODD-002, PER-ODD-003, PER-ODD-004, PER-ODD-005, PER-ODD-006, PER-ODD-007, PER-ODD-008, PER-ODD-009, PER-ODD-010, PER-ODD-011, PER-ODD-012 |
| SSR-SSVEP | 8 | SSR-SSVEP-001, SSR-SSVEP-002, SSR-SSVEP-003, SSR-SSVEP-004, SSR-SSVEP-005, SSR-SSVEP-007, SSR-SSVEP-008, SSR-SSVEP-009 |
| MOT-ME | 6 | MOT-ME-001, MOT-ME-002, MOT-ME-003, MOT-ME-004, MOT-ME-005, MOT-ME-006 |
| MOT-ATT | 5 | MOT-ATT-001, MOT-ATT-002, MOT-ATT-003, MOT-ATT-004, MOT-ATT-005 |
| CTL-CPT | 4 | CTL-CPT-001, CTL-CPT-002, CTL-CPT-003, CTL-CPT-004 |
| CTL-NUM | 4 | CTL-NUM-001, CTL-NUM-002, CTL-NUM-003, CTL-NUM-004 |
| CTL-PDM | 4 | CTL-PDM-001, CTL-PDM-002, CTL-PDM-003, CTL-PDM-004 |
| EMO-FILM | 4 | EMO-FILM-001, EMO-FILM-002, EMO-FILM-003, EMO-FILM-004 |
| ERR-ERRP | 4 | ERR-ERRP-001, ERR-ERRP-002, ERR-ERRP-003, ERR-ERRP-004 |
| ERR-GAM | 4 | ERR-GAM-001, ERR-GAM-002, ERR-GAM-003, ERR-GAM-004 |
| LAN-N400 | 4 | LAN-N400-001, LAN-N400-002, LAN-N400-003, LAN-N400-004 |
| MEM-NBK | 4 | MEM-NBK-001, MEM-NBK-002, MEM-NBK-003, MEM-NBK-004 |
| MOT-GRASP | 4 | MOT-GRASP-001, MOT-GRASP-002, MOT-GRASP-003, MOT-GRASP-004 |
| PER-MMN | 4 | PER-MMN-001, PER-MMN-002, PER-MMN-003, PER-MMN-004 |
| CTL-STR | 3 | CTL-STR-001, CTL-STR-002, CTL-STR-003 |
| CTL-SW | 3 | CTL-SW-001, CTL-SW-002, CTL-SW-003 |
| EMO-FACE | 3 | EMO-FACE-001, EMO-FACE-002, EMO-FACE-003 |
| EMO-FC | 3 | EMO-FC-001, EMO-FC-002, EMO-FC-003 |
| ERR-ADAPT | 3 | ERR-ADAPT-001, ERR-ADAPT-002, ERR-ADAPT-003 |
| ERR-AWARE | 3 | ERR-AWARE-001, ERR-AWARE-002, ERR-AWARE-003 |
| ERR-OBS | 3 | ERR-OBS-001, ERR-OBS-002, ERR-OBS-003 |
| ERR-PROTO | 3 | ERR-PROTO-001, ERR-PROTO-002, ERR-PROTO-003 |
| IMG-CMD | 3 | IMG-CMD-001, IMG-CMD-002, IMG-CMD-003 |
| IMG-SPI | 3 | IMG-SPI-001, IMG-SPI-002, IMG-SPI-003 |
| LAN-OVS | 3 | LAN-OVS-001, LAN-OVS-002, LAN-OVS-003 |
| LAN-VF | 3 | LAN-VF-001, LAN-VF-002, LAN-VF-003 |
| MEM-CD | 3 | MEM-CD-001, MEM-CD-002, MEM-CD-003 |
| MEM-CSPAN | 3 | MEM-CSPAN-001, MEM-CSPAN-002, MEM-CSPAN-003 |
| MEM-FR | 3 | MEM-FR-001, MEM-FR-002, MEM-FR-003 |
| MEM-NAV | 3 | MEM-NAV-001, MEM-NAV-002, MEM-NAV-003 |
| MEM-ON | 3 | MEM-ON-001, MEM-ON-002, MEM-ON-003 |
| MEM-PA | 3 | MEM-PA-001, MEM-PA-002, MEM-PA-003 |
| MEM-SWM | 3 | MEM-SWM-001, MEM-SWM-002, MEM-SWM-003 |
| MOT-CURSOR | 3 | MOT-CURSOR-001, MOT-CURSOR-002, MOT-CURSOR-003 |
| MOT-MRCP | 3 | MOT-MRCP-001, MOT-MRCP-002, MOT-MRCP-003 |
| MOT-SACC | 3 | MOT-SACC-001, MOT-SACC-002, MOT-SACC-003 |
| PER-BR | 3 | PER-BR-001, PER-BR-002, PER-BR-003 |
| PER-CVA | 3 | PER-CVA-001, PER-CVA-002, PER-CVA-003 |
| PER-LEP | 3 | PER-LEP-001, PER-LEP-002, PER-LEP-003 |
| PER-MSI | 3 | PER-MSI-001, PER-MSI-002, PER-MSI-003 |
| SOC-TRUST | 3 | SOC-TRUST-001, SOC-TRUST-002, SOC-TRUST-003 |
| SSR-ASSR | 3 | SSR-ASSR-001, SSR-ASSR-002, SSR-ASSR-003 |
| SSR-CVEP | 3 | SSR-CVEP-001, SSR-CVEP-002, SSR-CVEP-003 |
| CTL-ANT | 2 | CTL-ANT-001, CTL-ANT-002 |
| CTL-CURIO | 2 | CTL-CURIO-001, CTL-CURIO-002 |
| CTL-FLK | 2 | CTL-FLK-001, CTL-FLK-002 |
| CTL-SIM | 2 | CTL-SIM-001, CTL-SIM-002 |
| CTL-SST | 2 | CTL-SST-001, CTL-SST-002 |
| CTL-VBC | 2 | CTL-VBC-001, CTL-VBC-002 |
| CTL-WCST | 2 | CTL-WCST-001, CTL-WCST-002 |
| EMO-AAT | 2 | EMO-AAT-001, EMO-AAT-002 |
| EMO-CREAC | 2 | EMO-CREAC-001, EMO-CREAC-002 |
| EMO-FRUST | 2 | EMO-FRUST-001, EMO-FRUST-002 |
| EMO-MID | 2 | EMO-MID-001, EMO-MID-002 |
| EMO-REG | 2 | EMO-REG-001, EMO-REG-002 |
| EMO-STRESS | 2 | EMO-STRESS-001, EMO-STRESS-002 |
| ERR-CHGPT | 2 | ERR-CHGPT-001, ERR-CHGPT-002 |
| ERR-DEVAL | 2 | ERR-DEVAL-001, ERR-DEVAL-002 |
| ERR-TS | 2 | ERR-TS-001, ERR-TS-002 |
| IMG-AUD | 2 | IMG-AUD-001, IMG-AUD-002 |
| IMG-MA | 2 | IMG-MA-001, IMG-MA-002 |
| IMG-ROT | 2 | IMG-ROT-001, IMG-ROT-002 |
| IMG-SAO | 2 | IMG-SAO-001, IMG-SAO-002 |
| IMG-VIS | 2 | IMG-VIS-001, IMG-VIS-002 |
| LAN-CPS | 2 | LAN-CPS-001, LAN-CPS-002 |
| LAN-FIG | 2 | LAN-FIG-001, LAN-FIG-002 |
| LAN-LOC | 2 | LAN-LOC-001, LAN-LOC-002 |
| LAN-P600 | 2 | LAN-P600-001, LAN-P600-002 |
| LAN-PN | 2 | LAN-PN-001, LAN-PN-002 |
| LAN-PRIME | 2 | LAN-PRIME-001, LAN-PRIME-002 |
| LAN-SC | 2 | LAN-SC-001, LAN-SC-002 |
| LAN-SIS | 2 | LAN-SIS-001, LAN-SIS-002 |
| LAN-SL | 2 | LAN-SL-001, LAN-SL-002 |
| LAN-SPIN | 2 | LAN-SPIN-001, LAN-SPIN-002 |
| LAN-SWITCH | 2 | LAN-SWITCH-001, LAN-SWITCH-002 |
| MEM-CIT | 2 | MEM-CIT-001, MEM-CIT-002 |
| MEM-DF | 2 | MEM-DF-001, MEM-DF-002 |
| MEM-DMS | 2 | MEM-DMS-001, MEM-DMS-002 |
| MEM-DS | 2 | MEM-DS-001, MEM-DS-002 |
| MEM-META | 2 | MEM-META-001, MEM-META-002 |
| MEM-MST | 2 | MEM-MST-001, MEM-MST-002 |
| MEM-PM | 2 | MEM-PM-001, MEM-PM-002 |
| MEM-TMR | 2 | MEM-TMR-001, MEM-TMR-002 |
| MOT-HW | 2 | MOT-HW-001, MOT-HW-002 |
| MOT-KMI | 2 | MOT-KMI-001, MOT-KMI-002 |
| MOT-REACH | 2 | MOT-REACH-001, MOT-REACH-002 |
| MOT-SWAL | 2 | MOT-SWAL-001, MOT-SWAL-002 |
| MOT-TRACK | 2 | MOT-TRACK-001, MOT-TRACK-002 |
| PER-AAD | 2 | PER-AAD-001, PER-AAD-002 |
| PER-BOI | 2 | PER-BOI-001, PER-BOI-002 |
| PER-CAT | 2 | PER-CAT-001, PER-CAT-002 |
| PER-CROWD | 2 | PER-CROWD-001, PER-CROWD-002 |
| PER-CUE | 2 | PER-CUE-001, PER-CUE-002 |
| PER-FACE | 2 | PER-FACE-001, PER-FACE-002 |
| PER-FBA | 2 | PER-FBA-001, PER-FBA-002 |
| PER-HBD | 2 | PER-HBD-001, PER-HBD-002 |
| PER-IDEAF | 2 | PER-IDEAF-001, PER-IDEAF-002 |
| PER-MASK | 2 | PER-MASK-001, PER-MASK-002 |
| PER-MUSAT | 2 | PER-MUSAT-001, PER-MUSAT-002 |
| PER-MVEP | 2 | PER-MVEP-001, PER-MVEP-002 |
| PER-NAT | 2 | PER-NAT-001, PER-NAT-002 |
| PER-OMIT | 2 | PER-OMIT-001, PER-OMIT-002 |
| PER-PITCH | 2 | PER-PITCH-001, PER-PITCH-002 |
| PER-PLAC | 2 | PER-PLAC-001, PER-PLAC-002 |
| PER-RET | 2 | PER-RET-001, PER-RET-002 |
| PER-TIME | 2 | PER-TIME-001, PER-TIME-002 |
| PER-TIMING | 2 | PER-TIMING-001, PER-TIMING-002 |
| PER-TONIC | 2 | PER-TONIC-001, PER-TONIC-002 |
| SOC-DICT | 2 | SOC-DICT-001, SOC-DICT-002 |
| SOC-GAZE | 2 | SOC-GAZE-001, SOC-GAZE-002 |
| SOC-NAME | 2 | SOC-NAME-001, SOC-NAME-002 |
| SOC-PAIN | 2 | SOC-PAIN-001, SOC-PAIN-002 |
| SOC-PGG | 2 | SOC-PGG-001, SOC-PGG-002 |
| SOC-TOM | 2 | SOC-TOM-001, SOC-TOM-002 |
| SSR-FFR | 2 | SSR-FFR-001, SSR-FFR-002 |
| SSR-FPVS | 2 | SSR-FPVS-001, SSR-FPVS-002 |
| SSR-SSSEP | 2 | SSR-SSSEP-001, SSR-SSSEP-002 |
| SSR-SWEEP | 2 | SSR-SWEEP-001, SSR-SWEEP-002 |
| STA-DRV | 2 | STA-DRV-001, STA-DRV-002 |
| STA-LUCID | 2 | STA-LUCID-001, STA-LUCID-002 |
| STA-MW | 2 | STA-MW-001, STA-MW-002 |
| STA-NF | 2 | STA-NF-001, STA-NF-002 |
| STA-PROBE | 2 | STA-PROBE-001, STA-PROBE-002 |
| STA-RESP | 2 | STA-RESP-001, STA-RESP-002 |
| STA-REST | 2 | STA-REST-001, STA-REST-002 |
| STA-SCP | 2 | STA-SCP-001, STA-SCP-002 |
| STA-SLP | 2 | STA-SLP-001, STA-SLP-002 |
| STM-ACUP | 2 | STM-ACUP-001, STM-ACUP-002 |
| STM-RTMS | 2 | STM-RTMS-001, STM-RTMS-002 |
| STM-TACEP | 2 | STM-TACEP-001, STM-TACEP-002 |

## 8. 具体范式的 `protocol` 字段

### 8.1 试次结构（paradigm_timing）

| 取值 | 范式数 | 占比 |
|---|---|---|
| synchronous（同步） | 384 | 63.8% |
| asynchronous（异步） | 14 | 2.3% |
| block（组块） | 143 | 23.8% |
| continuous（连续） | 57 | 9.5% |
| （未填） | 4 | 0.7% |

### 8.2 反馈方式（feedback）

| 取值 | 范式数 | 占比 |
|---|---|---|
| none（无/开环） | 472 | 78.4% |
| discrete（离散） | 94 | 15.6% |
| continuous（连续） | 24 | 4.0% |
| （未填） | 12 | 2.0% |

### 8.3 工作包 × 反馈方式 / 试次结构

| 包 | none | discrete | continuous | （未填） | synchronous | asynchronous | block | continuous | （未填） |
|---|---|---|---|---|---|---|---|---|---|
| A | 139 | 22 | 0 | 0 | 98 | 3 | 38 | 22 | 0 |
| B | 91 | 8 | 10 | 1 | 55 | 7 | 36 | 11 | 1 |
| C | 50 | 37 | 4 | 11 | 85 | 1 | 9 | 4 | 3 |
| D | 107 | 6 | 2 | 0 | 87 | 0 | 20 | 8 | 0 |
| E | 85 | 21 | 8 | 0 | 59 | 3 | 40 | 12 | 0 |

### 8.4 类别/条件数（n_classes）

| 取值 | 范式数 | 占比 |
|---|---|---|
| 1（类/条件） | 63 | 10.5% |
| 2（类/条件） | 350 | 58.1% |
| 3（类/条件） | 86 | 14.3% |
| 4（类/条件） | 34 | 5.6% |
| 5（类/条件） | 10 | 1.7% |
| 6（类/条件） | 3 | 0.5% |
| 7–12（类/条件） | 9 | 1.5% |
| >12（类/条件） | 0 | 0.0% |
| （未填）（未写 n_classes） | 47 | 7.8% |

### 8.5 字段填写率

`stimulus_coding` 只在有编码方案时填写（如 SSVEP、c-VEP、P300 拼写器），未填不算缺项。

| 字段 | 已填 | 未填 | 未填的具体范式（最多 15 个） |
|---|---|---|---|
| n_classes | 555 | 47 | CTL-ENUM-001, CTL-RAT-001, CTL-RAVEN-001, CTL-TOL-001, CTL-VBC-001, CTL-WASON-001, EMO-CONS-001, EMO-FC-002, EMO-FILM-001, EMO-FILM-002, ERR-CAUS-001, ERR-PROTO-001, IMG-CMD-002, IMG-SPI-001, LAN-SPIN-001 |
| classes | 593 | 9 | CTL-RAT-001, CTL-RAVEN-001, CTL-TOL-001, CTL-VBC-001, CTL-WASON-001, ERR-CAUS-001, IMG-MA-002, IMG-SPI-002, MOT-MI-011 |
| cue | 601 | 1 | MOT-GRASP-004 |
| stimulus_coding | 144 | 458 | — |
| paradigm_timing | 598 | 4 | CTL-RAVEN-001, CTL-TOL-001, CTL-WASON-001, MOT-MI-012 |
| feedback | 590 | 12 | CTL-AMBIG-001, CTL-ANAL-001, CTL-AUT-001, CTL-DD-001, CTL-MIXG-001, CTL-RAT-001, CTL-RAVEN-001, CTL-SYLL-001, CTL-TOL-001, CTL-VBC-001, CTL-WASON-001, MOT-FORCE-001 |
| distinguishing | 602 | 0 |  |

### 8.6 具体范式最多的范式类（前 15）

| 范式类 | 名称 | 包 | 具体范式数 | TBD 源头 | 反馈方式 |
|---|---|---|---|---|---|
| MOT-MI | 提示性运动想象 | B | 14 | 0 | continuous/discrete/none |
| PER-ODD | Oddball 范式（怪球范式） | A | 12 | 0 | discrete/none |
| SSR-SSVEP | 稳态视觉诱发电位范式 | A | 8 | 0 | discrete/none |
| MOT-ME | 运动执行 | B | 6 | 0 | none |
| MOT-ATT | 尝试运动（瘫痪患者） | B | 5 | 0 | continuous/discrete/none |
| CTL-CPT | 持续操作任务 | C | 4 | 0 | none |
| CTL-NUM | 数量比较与 SNARC 效应 | C | 4 | 0 | none |
| CTL-PDM | 知觉决策（随机点运动） | C | 4 | 0 | discrete/none |
| EMO-FILM | 自然刺激情绪诱发（影片、音乐、音乐视频） | E | 4 | 0 | none |
| ERR-ERRP | 交互式错误电位 | C | 4 | 1 | continuous/discrete |
| ERR-GAM | 赌博与奖赏反馈 | C | 4 | 1 | discrete |
| LAN-N400 | 语义违例 | D | 4 | 0 | none |
| MEM-NBK | n-back | D | 4 | 0 | discrete/none |
| MOT-GRASP | 抓握与手势 | B | 4 | 0 | none |
| PER-MMN | 被动 oddball（失匹配负波） | A | 4 | 0 | none |

### 8.7 TBD 源头

具体范式 first_source 为 TBD：9 个；范式类 first_source 为 TBD：3 个。

| 包 | 具体范式 | TBD | 占比 |
|---|---|---|---|
| A | 161 | 1 | 0.6% |
| B | 110 | 0 | 0.0% |
| C | 102 | 7 | 6.9% |
| D | 115 | 1 | 0.9% |
| E | 114 | 0 | 0.0% |

## 9. 公开数据集（D-087）

具体范式 231 / 602（38.4%）至少挂有一个公开数据集；不同数据集 536 个（按 identifier 去重）。`recording_modality`、`subjects` 取自数据集条目本身。

### 9.1 按族

| 族 | 具体范式 | 有数据集 | 占比 | 数据集条目 | 不同数据集 |
|---|---|---|---|---|---|
| perception | 131 | 49 | 37% | 135 | 134 |
| motor | 65 | 35 | 54% | 90 | 88 |
| steady_state | 30 | 12 | 40% | 34 | 34 |
| error | 41 | 15 | 37% | 29 | 27 |
| language | 52 | 23 | 44% | 44 | 43 |
| memory | 63 | 13 | 21% | 31 | 31 |
| emotion | 40 | 11 | 28% | 19 | 19 |
| control | 61 | 24 | 39% | 46 | 46 |
| imagery | 19 | 9 | 47% | 24 | 24 |
| social | 41 | 12 | 29% | 17 | 16 |
| state | 33 | 19 | 58% | 64 | 64 |
| stimulation | 26 | 9 | 35% | 12 | 12 |

### 9.2 数据集记录模态 × 族（按数据集条目）

|  | perception | motor | steady_state | error | language | memory | emotion | control | imagery | social | state | stimulation |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EEG | 64 | 49 | 25 | 10 | 18 | 14 | 3 | 15 | 13 | 1 | 42 | 7 |
| MEG | 9 | · | · | 1 | 3 | · | · | 1 | · | · | · | · |
| fNIRS | 1 | 2 | · | · | · | · | · | · | 2 | · | 2 | · |
| fMRI | 57 | 14 | · | 13 | 23 | 13 | 12 | 30 | 9 | 16 | 18 | 4 |
| ECoG | 1 | · | · | · | 1 | · | · | · | · | · | · | 1 |
| sEEG | · | · | · | · | 1 | 4 | · | · | · | · | 1 | 1 |
| intracortical | · | · | · | · | · | · | · | · | · | · | · | · |
| fUS | · | · | · | · | · | · | · | · | · | · | · | · |
| PET | · | · | · | · | · | · | · | · | · | · | · | · |
| other | · | · | · | · | · | · | · | · | · | · | · | · |

（· = 0）

### 9.3 样本规模分布（不同数据集，按被试数）

| 被试数 | 数据集数 | 占比 |
|---|---|---|
| 1–9 | 40 | 7.5% |
| 10–19 | 105 | 19.6% |
| 20–49 | 209 | 39.0% |
| 50–99 | 74 | 13.8% |
| 100–499 | 45 | 8.4% |
| ≥500 | 1 | 0.2% |
| （未填） | 62 | 11.6% |

### 9.4 族 × 样本规模（按数据集条目）

| 族 | 1–9 | 10–19 | 20–49 | 50–99 | 100–499 | ≥500 | （未填） |
|---|---|---|---|---|---|---|---|
| perception | 10 | 33 | 55 | 14 | 5 | · | 18 |
| motor | 12 | 23 | 31 | 12 | 5 | · | 7 |
| steady_state | 3 | 12 | 11 | 4 | 1 | · | 3 |
| error | 1 | 3 | 13 | 4 | 3 | · | 5 |
| language | 2 | 11 | 14 | 9 | 4 | · | 4 |
| memory | · | 2 | 14 | 7 | 5 | · | 3 |
| emotion | · | 3 | 10 | 3 | · | · | 3 |
| control | · | 6 | 19 | 8 | 5 | · | 8 |
| imagery | 8 | 4 | 7 | 1 | · | · | 4 |
| social | 1 | · | 12 | 3 | · | · | 1 |
| state | 3 | 6 | 19 | 11 | 16 | 1 | 8 |
| stimulation | · | 4 | 6 | 1 | 1 | · | · |

（· = 0）

### 9.5 数据集来源（不同数据集）

| 来源 | 数据集数 |
|---|---|
| OpenNeuro | 394 |
| MOABB | 70 |
| （未填） | 69 |
| PhysioNet | 3 |

没有数据集的具体范式数（按族）：perception 82；motor 30；steady_state 18；error 26；language 29；memory 50；emotion 29；control 37；imagery 10；social 29；state 14；stimulation 17
