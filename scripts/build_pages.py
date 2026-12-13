#!/usr/bin/env python3
"""Build matching English and Chinese static pages from shared scientific data."""
from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parents[1]
SITE = 'https://ledgerguixu.github.io/REDI-Match-Project-Page/'
BIBTEX = '''@article{ge2026redimatch,
  title   = {REDI-Match: Rotation-Equivariant Distillation for
             Efficient and Robust Dense Matching},
  author  = {Ge, Yinji and Zheng, Guixu and Guo, Wulong and
             Feng, Qian and Wu, Xu and Zhou, Kai and
             Liu, Xinyuan and Xing, Fei},
  journal = {arXiv preprint arXiv:2606.24330},
  year    = {2026}
}'''
ROTATION = [('RoMa', ['25.90','12.64','41.24','50.40','18.96']),
            ('RoMa v2', ['53.45','29.03','78.05','97.65','24.20']),
            ('REDI-Match', ['59.22','29.48','79.59','98.57','41.32'])]
STANDARD = [('RoMa', ['59.56','30.99','70.35','415.66','78.40']),
            ('RoMa v2', ['60.02','33.27','70.74','425.42','45.73']),
            ('REDI-Match', ['59.75','30.21','72.08','85.40','24.05'])]
ABLATION = [('grid',['14.33','21.44']),('distill',None),('kl',['17.59','57.74']),
            ('cosine',['13.67','57.91']),('head',['15.73','56.30']),
            ('augmentation',['40.30','58.91']),('teacher',['38.77','57.49']),
            ('entropy',['16.42','16.94']),('gp',['28.22','55.60']),('full',['41.32','59.22'])]
COPY = {
'en': dict(
    lang='en',title='REDI-Match · AAAI 2027',description='Rotation-equivariant distillation for efficient and robust dense matching. Accepted at AAAI 2027.',
    skip='Skip to content',nav=['Demo','Method','Results','Cite'],code='Code',venue='Accepted at <strong>AAAI 2027</strong>',
    paper_title='Rotation-Equivariant Distillation for<br class="desktop-break"> Efficient and Robust Dense Matching',
    lede='Find pixel correspondences between two images, even when one image undergoes a large rotation.',
    institutions=['Tsinghua University','Southern University of Science and Technology','Beihang University','Zhejiang University'],
    author_notes='* Equal contribution · † Corresponding authors',paper='Read the paper',weights='Weights',
    demo_heading='Matching through a full rotation',demo_intro='Image A stays fixed while image B rotates in 10° steps. Each angle is matched independently by REDI-Match.',
    video_alt='REDI-Match matching the Sacré-Cœur image pair through 360 degrees',fallback='Download the video',download='Download 1080p video ↓',
    playback_note='Precomputed visualization, not a speed benchmark.',explorer='Inspect a specific angle',angle='Target rotation',
    frame_alt='Sacré-Cœur matching at 0 degrees',inliers='geometric inliers',samples='valid samples',save_frame='Save frame ↓',
    protocol='How this demo was made',protocol_text='The target image is first corrected by 180°, then rotated counterclockwise on an uncropped canvas. All 36 pairs are matched at 576 × 576 with 10,000 samples per pair. Padding matches are excluded. Dark lines show 65 spatially distributed RANSAC inliers; inlier counts estimate geometric consistency, not ground-truth accuracy. The closing 360° frame repeats the 0° result.',
    method_heading='How REDI-Match works',method_intro='Foundation models provide rich semantics but struggle with severe rotation. REDI-Match distills that knowledge into a lightweight equivariant encoder, then resolves orientation before dense refinement.',
    pipeline_alt='Two-stage REDI-Match framework: equivariant distillation followed by rotation-aware dense matching',
    pipeline_caption='Two training stages. The DINOv3 teacher is used only for distillation and is removed at inference.',view_figure='View full-size figure ↗',
    steps=[('Train the encoder','A frozen DINOv3 teacher guides a compact C₄-equivariant encoder using mean-squared error (MSE), preserving semantic information and geometric phase.'),('Align rotated features','At matching time, a training-free module compares 0°, 90°, 180° and 270° hypotheses. The lowest matching entropy identifies the canonical orientation.'),('Refine correspondences','GP-based coarse matching and multi-scale refiners recover continuous residuals, then transform correspondences back to the input coordinates.')],
    training='<strong>Training distinction:</strong> encoder distillation uses rotation augmentation; the matching decoder is trained on upright pairs without in-plane rotation augmentation.',
    results_heading='Accuracy and efficiency',results_intro='The two tables answer different questions: does matching survive rotation, and what does it cost on standard image pairs?',
    tabs=['Under rotation','Standard matching & speed'],
    rotation_context='<strong>Rotation tests.</strong> C₄ benchmarks apply quarter turns; Roto360 tests arbitrary rotations; SatAst tests remote-sensing generalization.',
    standard_context='<strong>Standard tests.</strong> Upright image pairs, plus model size and latency. Timing uses one RTX 4090 at 576 × 576; it is separate from the demo playback.',
    method='Method',ours='Ours',parameters='Parameters',latency='Latency',millions='Millions ↓',milliseconds='ms ↓',
    rotation_note='Selected methods from paper Table 1. AUC (%) measures benchmark accuracy; higher is better. All tests use 576 × 576 inputs.',
    standard_note='Selected methods from paper Table 3. Higher AUC is better; fewer parameters and lower latency are better. REDI-Match is about 1.9× faster and 5× smaller than RoMa v2.',
    swipe='Swipe to see all columns →',full_comparison='Full benchmark comparison ↗',
    qualitative_heading='Across outdoor, indoor and remote-sensing scenes',qualitative_alt='Figure 2 comparing methods under severe rotations in outdoor, indoor and remote-sensing scenes',
    qualitative_caption='Paper Figure 2. Orange lines indicate RANSAC inliers. Dense matchers use 10,000 sampled correspondences; sparse methods use detected keypoints.',
    analysis_heading='What makes it work?',analysis_intro='On MegaDepth-C₄, removing entropy-driven alignment reduces AUC @5° from <strong>59.22 to 16.94</strong>. The ablations also test encoder geometry, distillation and the matching backend.',
    analysis_details='Ablations and feature analysis',ablation_heading='Ablation results',variant='Variant',gradient='Gradient explosion',
    variants={'grid':'Without grid-alignment constraint','distill':'Without distillation','kl':'MSE → KL loss','cosine':'MSE → cosine loss','head':'MLP → equivariant projection head','augmentation':'Rotated → upright-only distillation','teacher':'DINOv3-L → DINOv2-L teacher','entropy':'Without entropy rotation module','gp':'GP → cross-attention','full':'REDI-Match (full)'},
    ablation_note='Paper Table 4, AUC @5° (%). The complete table, including @10°, is in the paper.',
    entropy_heading='Why entropy can identify orientation',entropy_alt='Four rotation hypotheses and their entropy maps',entropy_caption='The correct rotation gives the lowest matching entropy. Canonicalization removes large orientation differences before continuous refinement.',
    equivariance_heading='Why encoder geometry matters',equivariance_alt='Relative equivariance error and patch cosine similarity under discrete rotations',equivariance_caption='Lower relative equivariance error (REE) and higher patch cosine similarity (PCS) indicate more consistent features under quarter turns. The distilled encoder preserves this geometric structure.',
    limitation='<strong>Scope:</strong> exact equivariance is to C₄ quarter turns; intermediate angles are handled by refinement. Extremely low texture and strong 3D viewpoint changes remain challenging.',
    citation='Citation',copy='Copy BibTeX',citation_note='Accepted at AAAI 2027. Cite the available arXiv preprint below.',
    footer='Template adapted from',license='Website: CC BY-SA 4.0. Research assets retain their original terms.',
),
'zh': dict(
    lang='zh-CN',title='REDI-Match · AAAI 2027 · 中文',description='REDI-Match：用于高效鲁棒稠密匹配的旋转等变蒸馏。已被 AAAI 2027 接收。',
    skip='跳至正文',nav=['演示','方法','实验','引用'],code='代码',venue='已被 <strong>AAAI 2027</strong> 接收',
    paper_title='用于高效鲁棒稠密匹配的<br>旋转等变蒸馏',
    lede='在两张图像之间寻找像素对应，即使其中一张发生大角度旋转。',
    institutions=['清华大学','南方科技大学','北京航空航天大学','浙江大学'],
    author_notes='* 共同第一作者 · † 通讯作者',paper='阅读论文',weights='模型权重',
    demo_heading='旋转一整周，观察匹配变化',demo_intro='固定图像 A，让图像 B 每次旋转 10°。每个角度均独立运行 REDI-Match。',
    video_alt='REDI-Match 对圣心大教堂图像对进行 360 度旋转匹配的效果视频',fallback='下载视频',download='下载 1080p 视频 ↓',
    playback_note='视频为预计算结果，不用于衡量推理速度。',explorer='逐角度查看匹配',angle='目标图像旋转角度',
    frame_alt='圣心大教堂图像对在 0 度时的匹配结果',inliers='个几何内点',samples='个有效采样点',save_frame='保存当前画面 ↓',
    protocol='演示的生成方式',protocol_text='先将目标图像转正 180°，再在不裁切内容的固定画布上逆时针旋转。36 组图像对均以 576 × 576 分辨率匹配，每组采样 10,000 对点，并排除补边区域的无效匹配。深色连线显示 65 对空间分散的 RANSAC 内点；内点数反映几何一致性，不等同于有真值的匹配准确率。结尾的 360° 画面重复 0° 结果。',
    method_heading='REDI-Match 如何工作',method_intro='视觉基础模型擅长提取语义，但大角度旋转仍会干扰匹配。REDI-Match 将其语义蒸馏进轻量等变编码器，先消除整体方向歧义，再精细估计稠密对应。',
    pipeline_alt='REDI-Match 两阶段框架：先进行旋转等变蒸馏，再进行旋转感知的稠密匹配',
    pipeline_caption='训练分为两个阶段。DINOv3 教师只在蒸馏时使用，推理时不需要教师模型。',view_figure='查看高清原图 ↗',
    steps=[('训练等变编码器','使用冻结的 DINOv3 教师，通过均方误差（MSE）损失指导轻量 C₄ 等变编码器，同时保留语义信息与几何相位。'),('对齐旋转特征','匹配时，无需训练的模块比较 0°、90°、180°、270° 四种假设，以最低匹配熵确定规范方向。'),('细化像素对应','通过高斯过程（GP）粗匹配与多尺度细化处理连续角度残差，再将对应关系变换回输入图像坐标。')],
    training='<strong>区分两个训练阶段：</strong>编码器蒸馏使用旋转增强；匹配解码器仅在正立图像对上训练，不使用平面内旋转增强。',
    results_heading='匹配精度与计算效率',results_intro='两张表分别回答两个问题：旋转后还能否可靠匹配，以及标准图像对上的精度和计算开销如何。',
    tabs=['旋转鲁棒性','标准匹配与速度'],
    rotation_context='<strong>旋转测试：</strong>C₄ 基准施加 90° 整数倍旋转；Roto360 测试任意角度；SatAst 测试遥感场景的泛化能力。',
    standard_context='<strong>标准测试：</strong>比较正立图像对的精度，以及模型大小和延迟。计时采用单张 RTX 4090、576 × 576 输入，与上方视频播放速度无关。',
    method='方法',ours='本文',parameters='参数量',latency='推理延迟',millions='百万 ↓',milliseconds='毫秒 ↓',
    rotation_note='节选自论文表 1。AUC（%）衡量基准测试精度，数值越高越好。所有测试均采用 576 × 576 输入。',
    standard_note='节选自论文表 3。AUC 越高越好，参数量与延迟越低越好。相较 RoMa v2，REDI-Match 约快 1.9 倍，参数量约为其 1/5。',
    swipe='横向滑动查看全部指标 →',full_comparison='查看完整基准对比 ↗',
    qualitative_heading='室外、室内与遥感场景的定性结果',qualitative_alt='论文图 2：不同方法在室外、室内和遥感场景的大角度旋转下的匹配对比',
    qualitative_caption='论文图 2。橙色连线表示 RANSAC 内点。稠密匹配方法采样 10,000 对点；稀疏方法使用检测到的关键点。',
    analysis_heading='哪些设计起到了作用',analysis_intro='在 MegaDepth-C₄ 上，移除熵驱动旋转对齐模块后，AUC @5° 从 <strong>59.22 降至 16.94</strong>。消融实验还分别检验了编码器几何约束、蒸馏策略与匹配后端。',
    analysis_details='查看消融结果与特征分析',ablation_heading='消融实验',variant='实验变体',gradient='梯度爆炸',
    variants={'grid':'移除网格对齐约束','distill':'不使用蒸馏','kl':'MSE 损失 → KL 损失','cosine':'MSE 损失 → 余弦损失','head':'MLP → 等变投影头','augmentation':'旋转增强 → 仅正立图像蒸馏','teacher':'DINOv3-L → DINOv2-L 教师','entropy':'移除熵驱动旋转模块','gp':'GP → 交叉注意力','full':'REDI-Match（完整模型）'},
    ablation_note='论文表 4，指标为 AUC @5°（%）。包含 @10° 的完整结果见论文。',
    entropy_heading='为什么能用熵判断方向',entropy_alt='四种旋转假设及其对应的匹配熵分布',entropy_caption='正确方向对应最低匹配熵。先将特征对齐至规范方向，消除大角度歧义，再细化连续角度残差。',
    equivariance_heading='为什么需要编码器的几何约束',equivariance_alt='离散旋转下的相对等变误差与图块余弦相似度对比',equivariance_caption='相对等变误差（REE）越低、图块余弦相似度（PCS）越高，表示特征在 90° 整数倍旋转下越一致。蒸馏后的等变编码器保留了这一几何结构。',
    limitation='<strong>适用范围：</strong>严格等变性针对 C₄，即 90° 整数倍旋转；中间角度由细化模块处理。极低纹理和强烈三维视角变化仍有挑战。',
    citation='引用',copy='复制 BibTeX',citation_note='本工作已被 AAAI 2027 接收。以下引用信息对应当前可获取的 arXiv 预印本。',
    footer='页面模板改编自',license='网页采用 CC BY-SA 4.0；论文、图片等研究素材保留原有使用条款。',
)}
for locale in ('en', 'zh'):
    COPY[locale]['controlled_intro'] = COPY[locale]['demo_intro']
COPY['en'].update(
    demo_heading='Matching real camera rotation',
    demo_intro='Reference A stays fixed at 16.00 s. Target B is the continuous 12.00–21.00 s segment of a real recording, with every frame independently matched.',
    real_video_alt='REDI-Match fixed-reference correspondences under real camera rotation in TUM RGB-D',
    real_playback_note='270 independently matched frames · original 30 fps playback · precomputed results',
    real_download='Download real-footage demo ↓',
    real_source='Source: TUM RGB-D, freiburg1_rpy · CC BY 4.0 · camera motion from the original recording.',
    real_protocol='About the real-footage demo',
    real_protocol_text='The reference frame is selected at 16.00 s and remains fixed throughout. All 270 consecutive target frames from 12.00–21.00 s are matched using the official indoor weights at 576 × 576. Up to 45 fixed reference anchors are displayed after confidence, bidirectional cycle and epipolar checks. No artificial rotation, frame interpolation or endpoint smoothing is applied. Geometric inliers estimate consistency, not ground-truth accuracy. Source frames are 640 × 480; the display canvas is 1920 × 1080. Playback speed does not indicate inference speed. Original dataset: J. Sturm, N. Engelhard, F. Endres, W. Burgard and D. Cremers, IROS 2012. Matching overlays and the presentation were added for this demo.',
    controlled_heading='Controlled 360° image-pair experiment',
    controlled_download='Download controlled-rotation demo ↓',
)
COPY['zh'].update(
    demo_heading='真实相机旋转下的匹配',
    demo_intro='左图 A 固定为第 16.00 秒的参考帧；右图 B 为真实视频第 12.00–21.00 秒的连续画面，每一帧均独立匹配。',
    real_video_alt='REDI-Match 在 TUM RGB-D 真实相机旋转视频上的固定参考帧匹配结果',
    real_playback_note='270 帧独立匹配 · 按原始 30 fps 播放 · 结果为预计算',
    real_download='下载真实视频匹配演示 ↓',
    real_source='素材：TUM RGB-D，freiburg1_rpy · CC BY 4.0 · 场景运动来自原始拍摄。',
    real_protocol='真实视频演示的生成方式',
    real_protocol_text='选用第 16.00 秒的参考帧，并在整段中保持固定。使用正式室内权重、576 × 576 输入，对第 12.00–21.00 秒的 270 个连续目标帧逐帧匹配。经过置信度、双向一致性与极线检验后，每帧最多展示 45 组固定参考位置的对应点。没有人为旋转图像、插帧或平滑匹配端点。几何内点数反映一致性，不等同于有真值的准确率。原始素材为 640 × 480，展示画布为 1920 × 1080；播放速度不代表模型推理速度。原数据集作者为 J. Sturm、N. Engelhard、F. Endres、W. Burgard、D. Cremers（IROS 2012）。本演示添加了匹配连线和展示版式。',
    controlled_heading='受控的 360° 图像对实验',
    controlled_download='下载受控旋转演示 ↓',
)
assert COPY['en'].keys() == COPY['zh'].keys()


def figure(asset, alt, caption, c, prefix, width, height, cls=''):
    return f'''<figure class="paper-figure {cls}"><a href="{prefix}static/images/{asset}.webp" target="_blank" rel="noopener"><img src="{prefix}static/images/{asset}.webp" width="{width}" height="{height}" loading="lazy" alt="{escape(alt)}"></a><figcaption><span>{caption}</span><a href="{prefix}static/images/{asset}.webp" target="_blank" rel="noopener">{c['view_figure']}</a></figcaption></figure>'''


def benchmark(kind, c):
    rotation = kind == 'rotation'
    headings = [('MegaDepth-C4','AUC @5° ↑'),('ScanNet-C4','AUC @5° ↑'),('HPatches-C4','AUC @5° ↑'),('Roto360','AUC @5° ↑'),('SatAst','AUC @5° ↑')] if rotation else [('MegaDepth','AUC @5° ↑'),('ScanNet','AUC @5° ↑'),('HPatches','AUC @3° ↑'),(c['parameters'],c['millions']),(c['latency'],c['milliseconds'])]
    headers = ''.join(f'<th scope="col">{name}<small>{metric}</small></th>' for name, metric in headings)
    rows = []
    for index, (method, values) in enumerate(ROTATION if rotation else STANDARD):
        ours = method == 'REDI-Match'
        label = method + (f' <span class="ours-label">{c["ours"]}</span>' if ours else '')
        cells = []
        for col, value in enumerate(values):
            best = ours if rotation else (index == 1 and col < 2) or (ours and col >= 2)
            cells.append(f'<td>{"<strong>"+value+"</strong>" if best else value}</td>')
        rows.append(f'<tr{" class=ours" if ours else ""}><th scope="row">{label}</th>{"".join(cells)}</tr>')
    return f'''<p class="table-scroll-hint">{c['swipe']}</p><div class="table-scroll" tabindex="0" role="region" aria-label="{c['tabs'][0 if rotation else 1]}"><table class="benchmark-table"><colgroup><col class="method-column"><col span="5"></colgroup><thead><tr><th scope="col">{c['method']}</th>{headers}</tr></thead><tbody>{''.join(rows)}</tbody></table></div><p class="table-note">{c['rotation_note' if rotation else 'standard_note']}</p>'''


def build(locale):
    c=COPY[locale]
    zh=locale=='zh'
    prefix='../' if zh else ''
    url=SITE+('zh/' if zh else '')
    nav=''.join(f'<a href="#{section}">{name}</a>' for section,name in zip(('demo','method','results','citation'),c['nav']))
    lang_switch=f'''<nav class="language-switch" aria-label="{'切换语言' if zh else 'Language'}"><a href="{'../' if zh else './'}" lang="en" {'aria-current="page"' if not zh else ''}>English</a><a href="{'./' if zh else 'zh/'}" lang="zh-CN" {'aria-current="page"' if zh else ''}>中文</a></nav>'''
    steps=''.join(f'<article><span class="step-number">0{i}</span><h3>{title}</h3><p>{text}</p></article>' for i,(title,text) in enumerate(c['steps'],1))
    affiliations=''.join(f'<span><sup>{i}</sup>{name}</span>' for i,name in enumerate(c['institutions'],1))
    ablation_rows=[]
    for key,values in ABLATION:
        cells=''.join(f'<td>{v}</td>' for v in values) if values else f'<td colspan="2">{c["gradient"]}</td>'
        ablation_rows.append(f'<tr{" class=ours" if key=="full" else ""}><th scope="row">{c["variants"][key]}</th>{cells}</tr>')
    html=f'''<!DOCTYPE html>
<!-- Adapted from Academic Project Page Template. CC BY-SA 4.0. -->
<html lang="{c['lang']}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{c['title']}</title><meta name="description" content="{c['description']}"><meta name="theme-color" content="#f8f8f3">
<meta name="citation_title" content="REDI-Match: Rotation-Equivariant Distillation for Efficient and Robust Dense Matching">
<meta name="citation_author" content="Ge, Yinji"><meta name="citation_author" content="Zheng, Guixu"><meta name="citation_author" content="Guo, Wulong"><meta name="citation_author" content="Feng, Qian"><meta name="citation_author" content="Wu, Xu"><meta name="citation_author" content="Zhou, Kai"><meta name="citation_author" content="Liu, Xinyuan"><meta name="citation_author" content="Xing, Fei">
<meta name="citation_publication_date" content="2026/06/30"><meta name="citation_conference_title" content="AAAI 2027 (accepted)"><meta name="citation_pdf_url" content="https://arxiv.org/pdf/2606.24330">
<meta property="og:title" content="{c['title']}"><meta property="og:description" content="{c['description']}"><meta property="og:type" content="article"><meta property="og:image" content="{SITE}static/media/real_rotation_poster.jpg"><meta property="og:url" content="{url}">
<link rel="canonical" href="{url}"><link rel="alternate" hreflang="en" href="{SITE}"><link rel="alternate" hreflang="zh-CN" href="{SITE}zh/"><link rel="alternate" hreflang="x-default" href="{SITE}">
<link rel="icon" href="{prefix}static/images/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="{prefix}static/css/redi.css?v=3"><script src="{prefix}static/js/redi.js?v=3" defer></script>
</head>
<body data-asset-base="{prefix}static/">
<a class="skip-link" href="#main">{c['skip']}</a>
<header class="site-header"><div class="nav-shell"><a class="brand" href="#" aria-label="REDI-Match"><img src="{prefix}static/images/favicon.svg" width="29" height="29" alt="">REDI<span>—</span>Match</a><nav class="section-nav" aria-label="{'页面导航' if zh else 'Sections'}">{nav}</nav>{lang_switch}</div></header>
<main id="main">
<section class="publication-header"><div class="hero-container">
<div class="venue"><span class="status-dot"></span>{c['venue']}</div>
<h1>REDI<span class="title-mark">—</span>Match</h1><p class="paper-title">{c['paper_title']}</p><p class="hero-lede">{c['lede']}</p>
<p class="publication-authors"><span>Yinji Ge<sup>1*</sup></span><span>Guixu Zheng<sup>2*</sup></span><span>Wulong Guo<sup>3</sup></span><span>Qian Feng<sup>4</sup></span><br class="desktop-break"><span>Xu Wu<sup>1</sup></span><span>Kai Zhou<sup>1†</sup></span><span>Xinyuan Liu<sup>1†</sup></span><span>Fei Xing<sup>1†</sup></span></p>
<p class="affiliations">{affiliations}</p><p class="author-notes">{c['author_notes']}</p>
<div class="publication-links"><a class="action primary" href="{prefix}static/pdfs/REDI-Match.pdf" target="_blank" rel="noopener">{c['paper']} ↗</a><a class="action" href="https://github.com/YinjiGe/REDI-Match" target="_blank" rel="noopener" data-code-link>{c['code']} ↗</a><a class="action" href="https://huggingface.co/YinjiGe/REDI-Match" target="_blank" rel="noopener">{c['weights']} ↗</a><a class="action text-action" href="https://arxiv.org/abs/2606.24330" target="_blank" rel="noopener">arXiv ↗</a></div>
</div></section>
<section class="section-shell demo-section" id="demo" aria-labelledby="demo-heading"><h2 id="demo-heading">{c['demo_heading']}</h2><p class="section-intro">{c['demo_intro']}</p>
<div class="video-wrap"><video id="real-video" controls autoplay loop muted playsinline preload="metadata" poster="{prefix}static/media/real_rotation_poster.jpg" aria-label="{c['real_video_alt']}"><source src="{prefix}static/media/real_rotation.mp4" type='video/mp4; codecs="avc1.640028"'><source src="{prefix}static/media/real_rotation.webm" type='video/webm; codecs="vp9"'><a href="{prefix}static/media/real_rotation.mp4">{c['fallback']}</a></video></div>
<div class="demo-caption"><p>{c['real_playback_note']}</p><a href="{prefix}static/media/real_rotation.mp4" download="REDI-Match-real-camera-rotation.mp4">{c['real_download']}</a></div>
<p class="source-credit"><a href="https://webshare.cvg.cit.tum.de/g/rgbd/dataset/" target="_blank" rel="noopener">{c['real_source']}</a></p>
<details class="protocol"><summary>{c['real_protocol']}</summary><p>{c['real_protocol_text']} <a href="https://creativecommons.org/licenses/by/4.0/" target="_blank" rel="noopener">CC BY 4.0 ↗</a></p></details>
<details class="disclosure controlled-demo" id="controlled-demo"><summary>{c['controlled_heading']}<span aria-hidden="true">＋</span></summary><div class="controlled-body"><p class="section-intro">{c['controlled_intro']}</p>
<div class="video-wrap"><video id="rotation-video" controls loop muted playsinline preload="none" poster="{prefix}static/media/rotation_poster.jpg" aria-label="{c['video_alt']}"><source src="{prefix}static/media/rotation360.mp4" type='video/mp4; codecs="avc1.640028"'><source src="{prefix}static/media/rotation360.webm" type='video/webm; codecs="vp9"'><a href="{prefix}static/media/rotation360.mp4">{c['fallback']}</a></video></div>
<div class="demo-caption"><p>{c['playback_note']}</p><a href="{prefix}static/media/rotation360.mp4" download="REDI-Match-rotation360.mp4">{c['controlled_download']}</a></div>
<details class="disclosure angle-explorer" id="explorer"><summary>{c['explorer']}<span aria-hidden="true">＋</span></summary><div class="explorer-body"><img id="angle-frame" src="{prefix}static/media/rotation_000.webp" width="1280" height="720" alt="{c['frame_alt']}" loading="lazy"><div class="angle-control"><label for="angle-slider">{c['angle']}<output id="angle-value" for="angle-slider">0°</output></label><input id="angle-slider" type="range" min="0" max="350" step="10" value="0" aria-valuetext="0°"><div class="range-labels"><span>0°</span><span>90°</span><span>180°</span><span>270°</span><span>350°</span></div></div><div class="frame-stats" aria-live="polite"><span><strong id="frame-inliers">—</strong> {c['inliers']}</span><span><strong id="frame-samples">—</strong> {c['samples']}</span><a id="download-frame" href="{prefix}static/media/rotation_000.webp" download>{c['save_frame']}</a></div></div></details>
<details class="protocol"><summary>{c['protocol']}</summary><p>{c['protocol_text']}</p></details>
</div></details></section>
<section class="method-section" id="method" aria-labelledby="method-heading"><div class="section-shell"><h2 id="method-heading">{c['method_heading']}</h2><p class="section-intro">{c['method_intro']}</p>
{figure('pipeline',c['pipeline_alt'],c['pipeline_caption'],c,prefix,1652,724,'pipeline')}
<div class="method-steps">{steps}</div><p class="training-note">{c['training']}</p>
</div></section>
<section class="section-shell results-section" id="results" aria-labelledby="results-heading"><h2 id="results-heading">{c['results_heading']}</h2><p class="section-intro">{c['results_intro']}</p>
<div class="table-tabs" role="tablist" aria-label="{'测试类别' if zh else 'Benchmark group'}"><button id="rotation-tab" role="tab" aria-selected="true" aria-controls="rotation-panel" tabindex="0">{c['tabs'][0]}</button><button id="standard-tab" role="tab" aria-selected="false" aria-controls="standard-panel" tabindex="-1">{c['tabs'][1]}</button></div>
<div id="rotation-panel" class="table-panel" role="tabpanel" aria-labelledby="rotation-tab"><p class="table-context">{c['rotation_context']}</p>{benchmark('rotation',c)}</div>
<div id="standard-panel" class="table-panel" role="tabpanel" aria-labelledby="standard-tab" hidden><p class="table-context">{c['standard_context']}</p>{benchmark('standard',c)}</div>
<a class="inline-link" href="{prefix}static/pdfs/REDI-Match.pdf#page=6" target="_blank" rel="noopener">{c['full_comparison']}</a>
<div class="qualitative"><h3>{c['qualitative_heading']}</h3>{figure('qualitative',c['qualitative_alt'],c['qualitative_caption'],c,prefix,1733,652)}</div>
</section>
<section class="analysis-section" id="analysis" aria-labelledby="analysis-heading"><div class="section-shell"><h2 id="analysis-heading">{c['analysis_heading']}</h2><p class="section-intro">{c['analysis_intro']}</p>
<details class="disclosure research-details" id="research-details"><summary>{c['analysis_details']}<span aria-hidden="true">＋</span></summary><div class="research-body"><h3>{c['ablation_heading']}</h3><div class="table-scroll"><table class="ablation-table"><colgroup><col style="width:52%"><col span="2"></colgroup><thead><tr><th scope="col">{c['variant']}</th><th scope="col">SatAst<small>AUC @5° ↑</small></th><th scope="col">MegaDepth-C4<small>AUC @5° ↑</small></th></tr></thead><tbody>{''.join(ablation_rows)}</tbody></table></div><p class="table-note">{c['ablation_note']}</p>
<h3>{c['entropy_heading']}</h3>{figure('entropy',c['entropy_alt'],c['entropy_caption'],c,prefix,1980,1224,'entropy-figure')}
<h3>{c['equivariance_heading']}</h3>{figure('equivariance',c['equivariance_alt'],c['equivariance_caption'],c,prefix,2301,543)}
</div></details><p class="scope-note">{c['limitation']}</p>
</div></section>
<section class="section-shell citation-section" id="citation" aria-labelledby="citation-heading"><div class="section-heading"><h2 id="citation-heading">{c['citation']}</h2><button class="copy-button" id="copy-citation" type="button">{c['copy']} ⧉</button></div><p class="citation-context">{c['citation_note']}</p><pre><code id="bibtex">{escape(BIBTEX)}</code></pre><p id="copy-status" class="copy-status" role="status" aria-live="polite"></p></section>
</main>
<footer><div class="section-shell"><p>{c['footer']} <a href="https://github.com/eliahuhorwitz/Academic-project-page-template" target="_blank" rel="noopener">Academic Project Page Template</a> · <a href="https://creativecommons.org/licenses/by-sa/4.0/" target="_blank" rel="noopener">CC BY-SA 4.0</a></p><p>{c['license']}</p></div></footer>
</body></html>'''
    path=ROOT/('zh/index.html' if zh else 'index.html')
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(html)
    print(locale,path)

if __name__=='__main__':
    for locale in ('en','zh'): build(locale)
