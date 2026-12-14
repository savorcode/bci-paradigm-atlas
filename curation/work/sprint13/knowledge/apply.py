"""Sprint 13 (D-094): construct CN.numerical_magnitude and an EEG link for CN.empathy.
Every source was checked against its Crossref record on 2026-12-14 (sources.csv). Run from the repository root."""

def insert_before_notes(path, block):
    t = open(path, encoding='utf-8').read()
    i = t.index('\nnotes:')
    open(path, 'w', encoding='utf-8').write(t[:i] + '\n' + block.rstrip('\n') + t[i:])

# 1. construct
p = 'knowledge/constructs.yaml'
t = open(p, encoding='utf-8').read()
anchor = "  cognitive_atlas: trm_4a3fd79d0a8ed (mental arithmetic)\n  notes: 中文释义（图谱）：在头脑中计算，或对符号、空间内容进行其他内部操作\n"
assert t.count(anchor) == 1
new = anchor + """- id: CN.numerical_magnitude
  en: Numerical magnitude processing
  zh: 数量加工
  definition: Representation and comparison of numerical quantity, for symbolic numbers (digits, number words) and for nonsymbolic
    numerosities (sets of items), as indexed by distance and ratio effects.
  parent: CN.mental_imagery
  cognitive_atlas: trm_LDtOOxfCrEImf (numerical cognition)
  cognitive_atlas_note: Cognitive Atlas also lists 'numerosity' (trm_Vn5ZVrIz7GedN), which covers only the nonsymbolic part.
  notes: 中文释义（图谱）：表征并比较数量的大小，包括符号数字（阿拉伯数字、数词）和非符号数量（一组物体的个数），以距离效应和比率效应为指标
"""
open(p, 'w', encoding='utf-8').write(t.replace(anchor, new))

# 2. P2p: the placeholder mapping moves to the new construct
p = 'knowledge/markers/MK.P2p_numerical_distance.yaml'
t = open(p, encoding='utf-8').read()
assert t.count('- construct: CN.mental_arithmetic') == 1
t = t.replace('- construct: CN.mental_arithmetic', '- construct: CN.numerical_magnitude')
old_note = 'The construct vocabulary has no numerical-magnitude construct; mapped to CN.mental_arithmetic (internal manipulation\n    of symbolic content) as the closest term.'
assert old_note in t
t = t.replace(old_note, 'Mapped to CN.numerical_magnitude (D-094, 2026-12-14); until then mapped to CN.mental_arithmetic\n    as the closest term.')
open(p, 'w', encoding='utf-8').write(t)

# 3. frontoparietal BOLD -> numerical magnitude
insert_before_notes('knowledge/markers/MK.BOLD_frontoparietal.yaml', """- construct: CN.numerical_magnitude
  evidence: A
  relation: intraparietal BOLD activity decreases with numerical distance in comparison tasks and shows numerosity-tuned adaptation
  sources:
  - citation: Pinel P, Dehaene S, Rivière D, LeBihan D. Modulation of parietal activation by semantic distance in a number
      comparison task. NeuroImage. 2001;14(5):1013-1026.
    doi: 10.1006/nimg.2001.0913
    year: 2001
    verified: false
  - citation: Piazza M, Izard V, Pinel P, Le Bihan D, Dehaene S. Tuning curves for approximate numerosity in the human intraparietal
      sulcus. Neuron. 2004;44(3):547-555.
    doi: 10.1016/j.neuron.2004.10.014
    year: 2004
    verified: false
  - citation: Arsalidou M, Taylor MJ. Is 2+2=4? Meta-analyses of brain areas needed for numbers and calculations. NeuroImage.
      2011;54(3):2382-2393.
    doi: 10.1016/j.neuroimage.2010.10.009
    year: 2011
    verified: false
  note: Added in sprint 13 (D-094). Graded A because a coordinate meta-analysis of number tasks (Arsalidou & Taylor 2011)
    converges with the distance effect (Pinel 2001) and numerosity adaptation (Piazza 2004); the effect is carried by the
    intraparietal part of the network. Every DOI checked against its Crossref record (2026-12-14).""")

# 4. LPP -> empathy
insert_before_notes('knowledge/markers/MK.LPP.yaml', """- construct: CN.empathy
  evidence: B
  relation: centro-parietal P3/LPP amplitude larger when observing others in pain than in non-painful situations
  sources:
  - citation: 'Fan Y, Han S. Temporal dynamic of neural mechanisms involved in empathy for pain: an event-related brain potential
      study. Neuropsychologia. 2008;46(1):160-173.'
    doi: 10.1016/j.neuropsychologia.2007.07.023
    year: 2008
    verified: false
  - citation: 'Decety J, Yang CY, Cheng Y. Physicians down-regulate their pain empathy response: an event-related brain potential
      study. NeuroImage. 2010;50(4):1676-1682.'
    doi: 10.1016/j.neuroimage.2010.01.025
    year: 2010
    verified: false
  - citation: Coll MP. Meta-analysis of ERP investigations of pain empathy underlines methodological issues in ERP research.
      Soc Cogn Affect Neurosci. 2018;13(10):1003-1017.
    doi: 10.1093/scan/nsy072
    year: 2018
    verified: false
  note: Added in sprint 13 (D-094). A meta-analysis of 40 ERP studies (Coll 2018, abstract read in PMC6204484) finds the centro-parietal
    P3 and the LPP sensitive to observed pain while the early N1 and N2 are not reliable; it also reports selective reporting
    and analytical flexibility, so the link is graded B rather than A. Not added to MK.P3b, which would make every P3b paradigm
    a candidate for empathy. Every DOI checked against its Crossref record (2026-12-14); Crossref gives no volume or pages
    for Coll 2018, taken from the PMC record.""")
print('ok')
