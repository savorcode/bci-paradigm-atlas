"""Write the seven marker files approved under D-089 (sprint 10). Sources were checked against OpenAlex/Crossref
records on 2026-12-04 (see sources.csv in this folder). Usage (repository root): python3 curation/work/sprint10/markers/build_markers.py
"""
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[4]
NOTE = ("Sprint 10 (2026-12-04, maintainer): new marker approved under D-089 from a sprint 7 request. Signature values are "
        "typical values from the cited studies. Every DOI checked against its OpenAlex or Crossref record (curation/work/sprint10/markers/sources.csv); "
        "verified: false pending full-text check. Scalp read-out window and electrodes (D-088, 2026-12-04) given in signature where applicable.")

def src(cit, doi, year):
    return {"citation": cit, "doi": doi, "year": year, "verified": False}

BRUNIA88 = src("Brunia CHM, Damen EJP. Distribution of slow brain potentials related to motor preparation and stimulus anticipation in a time estimation task. Electroencephalography and Clinical Neurophysiology. 1988;69(3):234-243.", "10.1016/0013-4694(88)90132-0", 1988)
BRUNIA01 = src("Brunia CHM, van Boxtel GJM. Wait and see. International Journal of Psychophysiology. 2001;43(1):59-75.", "10.1016/S0167-8760(01)00179-9", 2001)
BOCKER94 = src("Böcker KBE, Brunia CHM, van den Berg-Lenssen MMC. A spatiotemporal dipole model of the stimulus preceding negativity (SPN) prior to feedback stimuli. Brain Topography. 1994;7(1):71-88.", "10.1007/BF01184839", 1994)
BLAKEMORE98 = src("Blakemore SJ, Wolpert DM, Frith CD. Central cancellation of self-produced tickle sensation. Nature Neuroscience. 1998;1(7):635-640.", "10.1038/2870", 1998)
RUBEN01 = src("Ruben J, Schwiemann J, Deuchert M, et al. Somatotopic organization of human secondary somatosensory cortex. Cerebral Cortex. 2001;11(5):463-473.", "10.1093/cercor/11.5.463", 2001)
KEKONI97 = src("Kekoni J, Hämäläinen H, Saarinen M, et al. Rate effect and mismatch responses in the somatosensory system: ERP-recordings in humans. Biological Psychology. 1997;46(2):125-142.", "10.1016/S0301-0511(97)05249-6", 1997)
AKATSUKA07 = src("Akatsuka K, Wasaka T, Nakata H, Kida T, Kakigi R. The effect of stimulus probability on the somatosensory mismatch field. Experimental Brain Research. 2007;181(4):607-614.", "10.1007/s00221-007-0958-4", 2007)
DAVIS42 = src("Davis H, Wallace WM. Factors affecting changes produced in electroencephalogram by standardized hyperventilation. Archives of Neurology and Psychiatry. 1942;47(4):606-625.", "10.1001/archneurpsyc.1942.02290040096005", 1942)
SALVATI19 = src("Salvati KA, Beenhakker MP. Out of thin air: hyperventilation-triggered seizures. Brain Research. 2019;1703:41-52.", "10.1016/j.brainres.2017.12.037", 2019)
KASTRUP98 = src("Kastrup A, Li TQ, Takahashi A, Glover GH, Moseley ME. Functional magnetic resonance imaging of regional cerebral blood oxygenation changes during breath holding. Stroke. 1998;29(12):2641-2645.", "10.1161/01.STR.29.12.2641", 1998)
URBACK17 = src("Urback AL, MacIntosh BJ, Goldstein BI. Cerebrovascular reactivity measured by functional magnetic resonance imaging during breath-hold challenge: a systematic review. Neuroscience & Biobehavioral Reviews. 2017;79:27-47.", "10.1016/j.neubiorev.2017.05.003", 2017)
SPITZER10 = src("Spitzer B, Wacker E, Blankenburg F. Oscillatory correlates of vibrotactile frequency processing in human working memory. Journal of Neuroscience. 2010;30(12):4496-4502.", "10.1523/JNEUROSCI.6041-09.2010", 2010)
VONLAUTZ17 = src("von Lautz AH, Herding J, Ludwig S, et al. Gamma and beta oscillations in human MEG encode the contents of vibrotactile working memory. Frontiers in Human Neuroscience. 2017;11:576.", "10.3389/fnhum.2017.00576", 2017)
BARASCUD16 = src("Barascud N, Pearce MT, Griffiths TD, Friston KJ, Chait M. Brain responses in humans reveal ideal observer-like sensitivity to complex acoustic patterns. Proceedings of the National Academy of Sciences. 2016;113(5):E616-E625.", "10.1073/pnas.1508523113", 2016)
SOUTHWELL17 = src("Southwell R, Baumann A, Gal C, Barascud N, Friston K, Chait M. Is predictability salient? A study of attentional capture by auditory patterns. Philosophical Transactions of the Royal Society B. 2017;372(1714):20160105.", "10.1098/rstb.2016.0105", 2017)

M = []
M.append({"id": "MK.stimulus_preceding_negativity", "name": {"en": "Stimulus-preceding negativity (SPN)", "zh": "刺激前负波（SPN）"},
  "aliases": ["SPN", "stimulus preceding negativity", "feedback-anticipation negativity"], "type": "erp_component", "recording_modality": ["EEG", "MEG"],
  "signature": {"latency_ms": "slow negativity during the 1-3 s before an expected feedback or outcome stimulus", "polarity": "negative", "topography": "right-dominant frontal and parietal; prefrontal maximum for feedback with motivational value", "window_ms": "-1000-0", "electrodes": ["F4", "Fz", "F3", "P4", "Pz"]},
  "description": {"en": "Slow negative shift that develops in the interval before a stimulus that carries information the participant is waiting for, such as performance feedback or the outcome of a choice, and ends when that stimulus arrives. It is distinguished from the readiness potential and the CNV by its non-motor nature and its growth toward the anticipated stimulus. Also reported before fixations used as selection commands in gaze-based interfaces.",
    "zh": "在被试等待携带信息的刺激（如成绩反馈、选择结果）到来之前的间隔中逐渐增大的慢负电位，刺激到达时结束。它与准备电位和关联性负变的区别在于不含运动成分、且随预期刺激的临近而增大。在注视选择界面中用作选择命令的注视前也有报告。"},
  "generators": [{"region": "BR.anterior_insula", "evidence": "C", "relation": "dipole models of the pre-feedback SPN place sources in the anterior insula and prefrontal cortex", "sources": [BOCKER94], "note": "method: EEG dipole model; single laboratory"}],
  "indexes": [{"construct": "CN.anticipation", "evidence": "B", "relation": "SPN amplitude grows with the expectation of an informative stimulus and is absent when the stimulus carries no information", "sources": [BRUNIA88, BRUNIA01], "note": "time-estimation task with knowledge-of-results feedback; review by the originating laboratory"},
              {"construct": "CN.reward_anticipation", "evidence": "C", "relation": "larger before feedback with motivational (reward) value", "sources": [BRUNIA01], "note": "review-level evidence; no primary reward study checked"}]})
M.append({"id": "MK.BOLD_somatosensory_cortex", "name": {"en": "Somatosensory cortex BOLD (S1/S2)", "zh": "体感皮层 BOLD（S1/S2）"},
  "aliases": ["S1 BOLD", "S2 BOLD", "somatosensory BOLD"], "type": "hemodynamic", "recording_modality": ["fMRI"],
  "signature": {"latency_ms": "haemodynamic (4-6 s to peak)", "polarity": "positive BOLD; attenuated for self-produced touch", "topography": "contralateral postcentral gyrus (S1) and bilateral parietal operculum (S2)"},
  "description": {"en": "Blood-oxygen-level-dependent response in primary (postcentral gyrus) and secondary (parietal operculum) somatosensory cortex to tactile stimulation. S2 is somatotopically organised; the response to a tactile stimulus is smaller when the stimulus is produced by the participant's own movement than when it is externally produced (sensory attenuation).",
    "zh": "触觉刺激在初级（中央后回）和次级（顶叶岛盖）体感皮层诱发的血氧水平依赖响应。S2 有躯体拓扑组织；当触觉刺激由被试自己的动作产生时，响应小于外部产生的刺激（感觉衰减）。"},
  "generators": [{"region": "BR.S1", "evidence": "B", "relation": "contralateral postcentral activation by tactile stimulation, attenuated for self-produced touch", "sources": [BLAKEMORE98], "note": "method: fMRI; single study for the attenuation effect"},
                 {"region": "BR.SII", "evidence": "B", "relation": "somatotopic activation of the parietal operculum by tactile stimulation of different body parts", "sources": [RUBEN01], "note": "method: fMRI"}],
  "indexes": [{"construct": "CN.somatosensation", "evidence": "B", "relation": "response amplitude follows tactile stimulation and its predictability", "sources": [BLAKEMORE98, RUBEN01], "note": "two independent laboratories"},
              {"construct": "CN.sensorimotor_integration", "evidence": "C", "relation": "attenuation for self-produced touch indexes the comparison between predicted and actual sensory feedback", "sources": [BLAKEMORE98], "note": "single study"}]})
M.append({"id": "MK.sMMN", "name": {"en": "Somatosensory mismatch negativity", "zh": "体感失匹配负波"},
  "aliases": ["sMMN", "somatosensory mismatch response", "somatosensory mismatch field (sMMF)"], "type": "erp_component", "recording_modality": ["EEG", "MEG"],
  "signature": {"latency_ms": "~100-250 after the deviant tactile stimulus", "polarity": "negative (deviant minus standard)", "topography": "contralateral fronto-central and temporal (secondary somatosensory cortex)", "window_ms": "100-250", "electrodes": ["C3", "C4", "FC3", "FC4", "F3", "F4"]},
  "description": {"en": "Mismatch response elicited by infrequent tactile deviants (site, intensity or frequency) within a sequence of standard tactile stimuli, typically while the participant attends elsewhere; the somatosensory counterpart of the auditory MMN, with generators in secondary somatosensory and frontal cortex.",
    "zh": "在标准触觉刺激序列中，低频触觉偏差刺激（部位、强度或频率改变）诱发的失匹配响应，通常在被试注意他处时记录；是听觉 MMN 的体感对应物，发生源在次级体感皮层和额叶。"},
  "generators": [{"region": "BR.SII", "evidence": "C", "relation": "MEG source of the somatosensory mismatch field in the parietal operculum, scaling with deviant probability", "sources": [AKATSUKA07], "note": "method: MEG source; single laboratory"}],
  "indexes": [{"construct": "CN.prediction_violation", "evidence": "B", "relation": "amplitude increases with the rarity of the deviant", "sources": [KEKONI97, AKATSUKA07], "note": "two independent laboratories (EEG and MEG)"},
              {"construct": "CN.somatosensation", "evidence": "C", "relation": "elicited by changes in tactile features", "sources": [KEKONI97], "note": ""}]})
M.append({"id": "MK.HV_slowing", "name": {"en": "Hyperventilation-induced EEG slowing", "zh": "过度换气引起的脑电慢化"},
  "aliases": ["hyperventilation build-up", "HV slowing", "hyperventilation-induced delta/theta"], "type": "oscillatory", "recording_modality": ["EEG"],
  "signature": {"frequency_hz": "1-7 Hz (delta and theta)", "polarity": "power increase, high-amplitude rhythmic slowing", "topography": "diffuse, often frontally dominant; bilateral synchronous", "window_ms": "epoch of interest", "electrodes": ["Fz", "F3", "F4", "Cz", "Pz"]},
  "description": {"en": "Build-up of high-amplitude delta and theta activity during voluntary hyperventilation that resolves within about a minute after breathing returns to normal; stronger in children and with lower blood glucose, and the basis of hyperventilation as an activation procedure in clinical EEG.",
    "zh": "主动过度换气期间逐渐出现的高波幅 δ、θ 活动，呼吸恢复后约一分钟内消退；在儿童和血糖较低时更明显，是临床脑电检查中过度换气激发试验的基础。"},
  "generators": [{"region": "BR.thalamus", "evidence": "C", "relation": "hypocapnia-induced slowing attributed to thalamocortical rhythm generation", "sources": [SALVATI19], "note": "review of mechanisms; mostly animal data"}],
  "indexes": [{"construct": "CN.brain_state", "evidence": "B", "relation": "degree of slowing follows the hypocapnic state produced by hyperventilation", "sources": [DAVIS42, SALVATI19], "note": "classic quantitative description plus a mechanistic review"}]})
M.append({"id": "MK.BOLD_CVR", "name": {"en": "Global BOLD response to hypercapnia (cerebrovascular reactivity)", "zh": "高碳酸血症的全脑 BOLD 响应（脑血管反应性）"},
  "aliases": ["BOLD CVR", "breath-hold BOLD", "cerebrovascular reactivity map"], "type": "hemodynamic", "recording_modality": ["fMRI", "fNIRS"],
  "signature": {"latency_ms": "rises over 10-20 s after breath-hold onset and peaks after its end", "polarity": "positive BOLD increase in grey matter", "topography": "widespread grey matter; larger in grey than white matter"},
  "description": {"en": "Widespread increase of the BOLD signal in grey matter during breath holding or inhalation of carbon dioxide, reflecting vasodilation in response to raised arterial carbon dioxide; used to map cerebrovascular reactivity rather than neural activity.",
    "zh": "屏气或吸入二氧化碳期间灰质 BOLD 信号的广泛升高，反映动脉二氧化碳升高引起的血管扩张；用于绘制脑血管反应性，而非神经活动。"},
  "generators": [{"region": "BR.visual_cortex", "evidence": "C", "relation": "regional BOLD increase during breath holding, among other grey-matter regions", "sources": [KASTRUP98], "note": "vascular rather than neural origin; listed to anchor the regional measurement"}],
  "indexes": [{"construct": "CN.brain_state", "evidence": "B", "relation": "signal change follows the hypercapnic state; it is a vascular, not a cognitive, measure", "sources": [KASTRUP98, URBACK17], "note": "systematic review of breath-hold CVR studies"}]})
M.append({"id": "MK.parametric_prefrontal_beta", "name": {"en": "Parametric prefrontal beta during working-memory retention", "zh": "工作记忆保持期的参数化前额 β"},
  "aliases": ["prefrontal beta WM code", "parametric beta"], "type": "oscillatory", "recording_modality": ["EEG", "MEG"],
  "signature": {"frequency_hz": "20-25 Hz (beta)", "polarity": "power increases monotonically with the remembered stimulus magnitude", "topography": "right inferior frontal gyrus / prefrontal", "window_ms": "retention interval", "electrodes": ["F8", "FC6", "F6", "FT8"]},
  "description": {"en": "Beta-band power over the inferior frontal gyrus during the retention interval of a vibrotactile frequency comparison task that scales monotonically with the frequency held in working memory and predicts discrimination performance; replicated with MEG.",
    "zh": "在振动触觉频率比较任务的保持期内，额下回 β 频段功率随记忆中的频率单调变化并预测辨别成绩；MEG 研究已重复。"},
  "generators": [{"region": "BR.IFG", "evidence": "B", "relation": "source of the parametric beta modulation in the right inferior frontal gyrus", "sources": [SPITZER10, VONLAUTZ17], "note": "method: EEG and MEG source analysis, two studies from related groups"}],
  "indexes": [{"construct": "CN.working_memory", "evidence": "B", "relation": "power encodes the content (frequency) of the remembered stimulus", "sources": [SPITZER10, VONLAUTZ17], "note": "parametric design; replication across modalities"}]})
M.append({"id": "MK.sustained_regularity_response", "name": {"en": "Sustained response to the emergence of auditory regularity", "zh": "听觉规律性出现的持续响应"},
  "aliases": ["regularity-onset sustained response", "pattern-emergence response"], "type": "erp_component", "recording_modality": ["MEG", "EEG"],
  "signature": {"latency_ms": "DC-like increase beginning within a few hundred ms of the point at which a regular pattern becomes detectable, sustained for the duration of the pattern", "polarity": "sustained field/potential increase (higher for regular than random sequences)", "topography": "auditory cortex with contributions from hippocampus and inferior frontal gyrus", "window_ms": "stimulation epoch", "electrodes": ["Fz", "FCz", "Cz", "T7", "T8"]},
  "description": {"en": "Sustained increase in MEG/EEG response that appears when a rapid tone-pip sequence changes from random to regular (repeating) and that tracks the predictability of the sequence with ideal-observer-like timing; also reported as a change in sustained response at the transition from regular to random.",
    "zh": "快速音序列由随机变为规律（重复）时出现的持续性 MEG/EEG 响应升高，其出现时间与理想观察者对序列可预测性的检测一致；序列由规律变为随机时也有持续响应的变化。"},
  "generators": [{"region": "BR.A1", "evidence": "C", "relation": "source of the sustained response in auditory cortex", "sources": [BARASCUD16], "note": "method: MEG source; single study"},
                 {"region": "BR.hippocampus", "evidence": "C", "relation": "hippocampal and inferior frontal sources accompany the auditory cortex response", "sources": [BARASCUD16], "note": "single study"}],
  "indexes": [{"construct": "CN.statistical_learning", "evidence": "B", "relation": "response emerges at the point where the regularity becomes statistically detectable", "sources": [BARASCUD16, SOUTHWELL17], "note": "two studies from the same laboratory"},
              {"construct": "CN.prediction_violation", "evidence": "C", "relation": "response changes at transitions between regular and random sequences", "sources": [SOUTHWELL17], "note": ""}]})

for m in M:
    doc = {"schema_version": "0.2", "id": m["id"], "name": m["name"], "aliases": m["aliases"], "type": m["type"], "recording_modality": m["recording_modality"],
           "signature": m["signature"], "description": m["description"], "generators": m["generators"], "indexes": m["indexes"], "notes": NOTE, "status": "draft", "contributors": ["maintainer"]}
    (ROOT / "knowledge" / "markers" / f"{m['id']}.yaml").write_text(yaml.safe_dump(doc, allow_unicode=True, width=120, sort_keys=False), encoding="utf-8")
print(len(M), "marker files written")
