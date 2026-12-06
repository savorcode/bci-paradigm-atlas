"""Create MOT-SATT-002, PER-TONIC-003 and the classes LAN-NWR, CTL-DSST, CTL-CGT with their standard configurations (D-091).

Protocol fields come from the abstracts and Crossref records of the first sources; full texts were not available
(content check pending, `verified: false`)."""
import yaml, os
root = '../../../..'
NOTE = '[sprint 11, 2026-12-06] Built from the abstract and the Crossref record of the first source; full text not read, timing and trial counts to be checked against the article (D-091). bibliography confirmed (Crossref, 2026-12-06)'
E_ = {}
E_['MOT-SATT-002'] = dict(family='motor', cls='MOT-SATT',
 name={'en': 'Self-produced versus externally produced touch (fMRI)', 'zh': '自产与外产触觉对比（fMRI）'},
 aliases=['self-tickling', 'tactile sensory attenuation', 'self-produced tactile stimulation'],
 bci=['none'], rec=['fMRI'], stim=['somatosensory', 'motor_execution'], markers=['MK.BOLD_somatosensory_cortex'],
 desc={'en': 'A tactile stimulus is stroked across the palm of one hand either by the participant, who moves it with the other hand, or by the experimenter, and a condition with the same movement but no touch controls for the movement itself. Self-produced touch is perceived as less intense and evokes less activity in secondary somatosensory and anterior cingulate cortex than externally produced touch, which is taken as evidence that the predicted sensory consequences of one\'s own movement are cancelled.',
       'zh': '触觉刺激在一只手的掌心上划过：或由被试用另一只手操作产生，或由实验者产生；另设只做同样动作而无触觉的条件，以控制动作本身。自产触觉主观上较弱，在次级体感皮层与前扣带皮层引起的活动小于外产触觉，被视为大脑抵消自身动作可预测感觉后果的证据。'},
 phases=[{'name': 'self-produced tactile stimulation block', 'note': 'participant moves the stimulus across the other palm'},
         {'name': 'externally produced tactile stimulation block', 'note': 'experimenter moves the stimulus'},
         {'name': 'movement without tactile stimulation block'}, {'name': 'rest block'}],
 conditions=['self-produced touch', 'externally produced touch', 'movement without touch', 'rest'],
 protocol={'n_classes': 4, 'classes': ['self-produced touch', 'externally produced touch', 'movement without touch', 'rest'],
   'cue': 'block instruction; tactile stimulus moved across the left palm by the participant\'s right hand or by the experimenter',
   'stimulus_coding': 'identical tactile stimulation contrasted by who produces it, with a movement-only control',
   'paradigm_timing': 'block', 'feedback': 'none',
   'distinguishing': 'Criterion 2: the stimulus changes from brief clicks or flashes (MOT-SATT-001) to self- versus externally produced touch on the palm with a movement-only control, read out as somatosensory and cingulate BOLD (Blakemore, Wolpert & Frith 1998).'},
 fs=('Blakemore SJ, Wolpert DM, Frith CD. Central cancellation of self-produced tickle sensation. Nat Neurosci. 1998;1(7):635-640.', '10.1038/2870', 1998),
 bids='selftouch', notes=NOTE + '. Built with MK.BOLD_somatosensory_cortex (D-089), as planned in the MOT-SATT-001 notes.')
E_['PER-TONIC-003'] = dict(family='perception', cls='PER-TONIC',
 name={'en': 'Capsaicin-induced tonic pain and secondary hyperalgesia (PET)', 'zh': '辣椒素诱发的持续性疼痛与继发痛觉过敏（PET）'},
 aliases=['capsaicin pain', 'intradermal capsaicin', 'capsaicin-evoked allodynia'],
 bci=['none'], rec=['PET'], stim=['somatosensory', 'pharmacological'], markers=['MK.BOLD_anterior_insula'],
 desc={'en': 'Capsaicin is injected into the skin of the forearm, producing several minutes of ongoing burning pain followed by an area of secondary hyperalgesia in which light brushing becomes painful (allodynia). Regional cerebral blood flow is measured during the ongoing pain and during brushing of the hyperalgesic skin and compared with baseline and with brushing before the injection.',
       'zh': '在前臂皮内注射辣椒素，产生数分钟持续的烧灼痛，随后出现继发痛觉过敏区，轻刷皮肤即引起疼痛（触诱发痛）。在持续疼痛期以及轻刷过敏区皮肤时测量局部脑血流，并与基线及注射前的轻刷相比较。'},
 phases=[{'name': 'baseline scans'}, {'name': 'ongoing pain after intradermal capsaicin'}, {'name': 'brushing of the hyperalgesic skin (allodynia)'}],
 conditions=['baseline', 'capsaicin pain', 'brush-evoked allodynia', 'brushing before capsaicin'],
 protocol={'n_classes': 3, 'classes': ['capsaicin pain', 'brush-evoked allodynia', 'baseline'],
   'cue': 'intradermal capsaicin injection into the forearm, then brushing of the skin around the injection site',
   'stimulus_coding': 'chemical tonic pain followed by mechanical allodynia, compared with non-painful brushing and baseline',
   'paradigm_timing': 'block', 'feedback': 'none',
   'distinguishing': 'Criterion 2: the tonic pain is chemical (intradermal capsaicin) and includes a secondary-hyperalgesia condition, unlike ice-water immersion (PER-TONIC-001) or contact heat (PER-TONIC-002) (Iadarola et al. 1998).'},
 fs=('Iadarola MJ, Berman KF, Zeffiro TA, Byas-Smith MG, Gracely RH, Max MB, Bennett GJ. Neural activation during acute capsaicin-evoked pain and allodynia assessed with PET. Brain. 1998;121(5):931-947.', '10.1093/brain/121.5.931', 1998),
 bids='capsaicin', notes=NOTE + '. PET regional blood flow; MK.BOLD_anterior_insula stands for the haemodynamic insular response (no PET-specific marker in the registry).')
E_['LAN-NWR-001'] = dict(family='language', cls='LAN-NWR', newclass=True,
 cname={'en': 'Nonword repetition', 'zh': '假词复述'},
 cdesc={'en': 'Participants hear pronounceable nonwords (pseudowords) and repeat them aloud, usually compared with the repetition of real words. Because nonwords have no lexical entry, repeating them relies on phonological encoding, short-term storage and articulation, and haemodynamic responses in left perisylvian language areas are compared between nonwords and words.',
        'zh': '被试听到可发音的非词（假词）并大声复述，通常与真词复述相比较。假词没有词汇表征，复述依赖语音编码、短时储存与发音，比较假词与真词在左侧外侧裂语言区的血流动力学响应。'},
 name={'en': 'Spoken word and pseudoword repetition (PET)', 'zh': '真词与假词口语复述（PET）'},
 aliases=['nonword repetition', 'pseudoword repetition', 'NWR'],
 bci=['none'], rec=['PET', 'fMRI'], stim=['auditory', 'motor_execution'], markers=['MK.BOLD_language_network'],
 desc={'en': 'Participants hear spoken real words and pseudowords one at a time and repeat each aloud. Regional cerebral blood flow is compared between pseudoword and word repetition; in the first study literate and illiterate adults were compared, and the groups differed mainly for pseudowords.',
       'zh': '被试逐个听到口语真词与假词并大声复述。比较假词与真词复述时的局部脑血流；首个研究比较了识字与不识字的成人，两组差异主要见于假词。'},
 phases=[{'name': 'word repetition scans'}, {'name': 'pseudoword repetition scans'}],
 conditions=['word repetition', 'pseudoword repetition'],
 protocol={'n_classes': 2, 'classes': ['word repetition', 'pseudoword repetition'],
   'cue': 'spoken words and pseudowords presented one at a time', 'stimulus_coding': 'lexical status of the item to be repeated',
   'paradigm_timing': 'block', 'feedback': 'none',
   'distinguishing': 'Standard configuration (earliest published, i.e. first_source): repetition of spoken words and pseudowords during PET, compared between literate and illiterate adults (Castro-Caldas et al. 1998).'},
 fs=('Castro-Caldas A, Petersson KM, Reis A, Stone-Elander S, Ingvar M. The illiterate brain. Learning to read and write during childhood influences the functional organization of the adult brain. Brain. 1998;121(6):1053-1063.', '10.1093/brain/121.6.1053', 1998),
 bids='nonwordrepetition', notes=NOTE + '. Sprint 8 proposal LAN-NWR (closest existing LAN-PHA). Earlier PET studies of word repetition used real words only; an event-related fMRI version with auditory pseudowords is Strand et al. 2008 (doi 10.1016/j.brainres.2008.02.097).')
E_['CTL-DSST-001'] = dict(family='control', cls='CTL-DSST', newclass=True,
 cname={'en': 'Digit symbol substitution test', 'zh': '数字符号替换测验'},
 cdesc={'en': 'A key pairs the digits 1-9 with abstract symbols, and participants match digits to symbols as quickly as possible. The test indexes processing speed and is a standard part of intelligence batteries; computerised versions present one digit-symbol pair at a time for a match/non-match decision during brain recording.',
        'zh': '对照表将数字 1-9 与抽象符号配对，被试尽快将数字与符号对应。该测验反映加工速度，是智力测验的标准分测验；计算机化版本在脑记录期间每次呈现一对数字与符号，要求判断是否匹配。'},
 name={'en': 'Computerised digit symbol matching (fMRI)', 'zh': '计算机化数字符号匹配（fMRI）'},
 aliases=['DSST', 'digit symbol coding', 'symbol digit modalities'],
 bci=['none'], rec=['fMRI'], stim=['visual', 'cognitive_task'], markers=['MK.BOLD_frontoparietal'],
 desc={'en': 'A digit-symbol key is shown with a probe pair, and participants indicate by button press whether the probe matches the key; blocks of the task alternate with a control condition, and BOLD activity is related to task performance.',
       'zh': '屏幕呈现数字-符号对照表与一对探测项，被试按键判断探测项是否与对照表一致；任务组块与控制条件交替，BOLD 活动与任务成绩相关联。'},
 phases=[{'name': 'digit symbol matching block'}, {'name': 'control block'}],
 conditions=['digit symbol matching', 'control'],
 protocol={'n_classes': 2, 'classes': ['digit symbol matching', 'control'],
   'cue': 'digit-symbol key with a probe pair; match/non-match button press', 'stimulus_coding': 'pairing of digits with abstract symbols',
   'paradigm_timing': 'block', 'feedback': 'none',
   'distinguishing': 'Standard configuration (earliest published, i.e. first_source): a scanner version of the WAIS digit symbol test with match decisions in blocks, BOLD related to performance (Usui et al. 2009).'},
 fs=('Usui N, Haji T, Maruyama M, Katsuyama N, Uchida S, Hozawa A, Omori K, Tsuji I, Kawashima R, Taira M. Cortical areas related to performance of WAIS Digit Symbol Test: a functional imaging study. Neurosci Lett. 2009;463(1):1-5.', '10.1016/j.neulet.2009.07.048', 2009),
 bids='digitsymbol', notes=NOTE + '. Sprint 8 proposal CTL-DSST (closest existing CTL-SW). Earlier neural recordings of the DSST were not found in the Crossref and atlas registry search; the attribution can be revised.')
E_['CTL-CGT-001'] = dict(family='control', cls='CTL-CGT', newclass=True,
 cname={'en': 'Gamble task with explicit odds (Cambridge gamble)', 'zh': '明确概率的赌博任务（剑桥赌博任务）'},
 cdesc={'en': 'On each trial the odds of winning are shown explicitly (for example as the ratio of red and blue boxes hiding a token) and the participant chooses between a likely small reward and an unlikely large one, or bets a proportion of points. Unlike the Iowa gambling task there is nothing to learn from feedback, so the task isolates risky choice under known probabilities.',
        'zh': '每个试次明确给出获胜概率（如隐藏代币的红、蓝盒子比例），被试在高概率小奖励与低概率大奖励之间选择，或押注一定比例的积分。与爱荷华赌博任务不同，不需要从反馈中学习，因而单独考察已知概率下的风险选择。'},
 name={'en': 'Choice between likely small and unlikely large rewards (PET)', 'zh': '高概率小奖励与低概率大奖励之间的选择（PET）'},
 aliases=['Cambridge gamble task', 'CGT', 'risky choice with explicit probabilities'],
 bci=['none'], rec=['PET', 'fMRI'], stim=['visual', 'cognitive_task'], markers=['MK.BOLD_vmPFC_value'],
 desc={'en': 'Participants repeatedly choose between a gamble with a high probability of a small reward and one with a low probability of a large reward, with probabilities and amounts displayed on each trial; regional cerebral blood flow during the decision task is compared with control conditions.',
       'zh': '被试反复在高概率小奖励与低概率大奖励的两个赌局之间选择，每个试次都显示概率与金额；比较决策任务与控制条件的局部脑血流。'},
 phases=[{'name': 'decision task scans'}, {'name': 'control task scans'}],
 conditions=['risky decision', 'control'],
 protocol={'n_classes': 2, 'classes': ['risky decision', 'control'],
   'cue': 'displayed probabilities and reward amounts of two options on each trial', 'stimulus_coding': 'explicit probability and magnitude of each option, no learning from feedback',
   'paradigm_timing': 'block', 'feedback': 'none',
   'distinguishing': 'Standard configuration (earliest published, i.e. first_source): choices between likely small and unlikely large rewards with explicit odds during PET (Rogers et al. 1999); differs from CTL-IGT (learning from feedback) and CTL-AMBIG (risk versus ambiguity).'},
 fs=('Rogers RD, Owen AM, Middleton HC, Williams EJ, Pickard JD, Sahakian BJ, Robbins TW. Choosing between small, likely rewards and large, unlikely rewards activates inferior and orbital prefrontal cortex. J Neurosci. 1999;19(20):9029-9038.', '10.1523/JNEUROSCI.19-20-09029.1999', 1999),
 bids='gamble', notes=NOTE + '. Sprint 8 proposal CTL-CGT, kept as a separate class: the construct is risky choice with known odds, whereas CTL-IGT requires learning from feedback and CTL-AMBIG contrasts risk with ambiguity. The behavioural task is described in Rogers et al. 1999 (Neuropsychopharmacology, doi 10.1016/S0893-133X(98)00091-8).')
def dump_concrete(pid, e):
    d = {'schema_version': '0.2', 'id': pid, 'class': e['cls'], 'name': e['name'], 'aliases': e['aliases'], 'family': e['family'],
         'bci_category': e['bci'], 'recording_modality': e['rec'], 'stimulus_modality': e['stim'], 'markers': e['markers'],
         'description': e['desc'], 'trial_structure': {'phases': e['phases'], 'conditions': e['conditions']},
         'protocol': e['protocol'], 'first_source': {'citation': e['fs'][0], 'doi': e['fs'][1], 'year': e['fs'][2], 'verified': False},
         'variants': [], 'datasets': [], 'interop': {'bids_task': e['bids']}, 'notes': e['notes'], 'status': 'draft', 'contributors': ['maintainer']}
    path = f"{root}/paradigms/{e['family']}/{pid}.yaml"
    assert not os.path.exists(path)
    open(path, 'w').write(yaml.safe_dump(d, allow_unicode=True, sort_keys=False, width=120))
def class_block(e):
    c = {'id': e['cls'], 'name': e['cname'], 'family': e['family'], 'description': e['cdesc'], 'markers': e['markers'],
         'first_source': {'citation': e['fs'][0], 'doi': e['fs'][1], 'year': e['fs'][2], 'verified': False}, 'aliases': e['aliases'],
         'notes': f"[sprint 11, 2026-12-06] New class from the sprint 8 proposal (D-091); standard configuration {e['cls']}-001. bibliography confirmed (Crossref, 2026-12-06).",
         'status': 'draft', 'contributors': ['maintainer']}
    return yaml.safe_dump([c], allow_unicode=True, sort_keys=False, width=120)
after = {'LAN-NWR': 'LAN-PHA', 'CTL-DSST': 'CTL-SW', 'CTL-CGT': 'CTL-IGT'}
cf = f'{root}/paradigms/_classes.yaml'
text = open(cf).read()
for pid, e in E_.items():
    dump_concrete(pid, e)
    if e.get('newclass'):
        lines = text.split('\n')
        s = lines.index(f"- id: {after[e['cls']]}")
        n = next(k for k in range(s + 1, len(lines)) if lines[k].startswith('- id: '))
        lines[n:n] = class_block(e).rstrip('\n').split('\n')
        text = '\n'.join(lines)
    print(pid)
open(cf, 'w').write(text)
