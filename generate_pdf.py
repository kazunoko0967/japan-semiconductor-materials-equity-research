# -*- coding: utf-8 -*-
"""
日本の半導体素材メーカー 銘柄分析レポート
株式調査レポート（エクイティリサーチ）PDF生成スクリプト
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    PageBreak, Image, HRFlowable, KeepTogether
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT, TA_JUSTIFY
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.pdfgen import canvas
import os
from datetime import date

# Register Japanese fonts
pdfmetrics.registerFont(UnicodeCIDFont('HeiseiKakuGo-W5'))   # Bold sans-serif
pdfmetrics.registerFont(UnicodeCIDFont('HeiseiMin-W3'))       # Regular serif

# Constants
FONT_BOLD = 'HeiseiKakuGo-W5'
FONT_REGULAR = 'HeiseiMin-W3'
CHART_DIR = "/sessions/inspiring-keen-hamilton/charts"
OUTPUT_PATH = "/sessions/inspiring-keen-hamilton/mnt/202603_半導体素材/Japan_Semiconductor_Materials_Equity_Research.pdf"
os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)

# Colors
COLOR_PRIMARY = colors.HexColor('#1B3A5C')
COLOR_SECONDARY = colors.HexColor('#2E86AB')
COLOR_ACCENT = colors.HexColor('#E84855')
COLOR_ACCENT2 = colors.HexColor('#F0A500')
COLOR_LIGHT = colors.HexColor('#EBF2F8')
COLOR_GRAY = colors.HexColor('#607D8B')
COLOR_BLACK = colors.black
COLOR_WHITE = colors.white

# Styles
styles = getSampleStyleSheet()

def make_style(name, font=FONT_REGULAR, size=10, leading=14, 
               color=COLOR_BLACK, alignment=TA_LEFT, 
               spaceAfter=4, spaceBefore=0, bold=False):
    return ParagraphStyle(
        name=name,
        fontName=FONT_BOLD if bold else font,
        fontSize=size,
        leading=leading,
        textColor=color,
        alignment=alignment,
        spaceAfter=spaceAfter,
        spaceBefore=spaceBefore,
    )

style_h1 = make_style('H1', size=18, leading=22, color=COLOR_PRIMARY, bold=True, spaceAfter=6)
style_h2 = make_style('H2', size=13, leading=17, color=COLOR_PRIMARY, bold=True, 
                       spaceBefore=12, spaceAfter=6)
style_h3 = make_style('H3', size=11, leading=15, color=COLOR_SECONDARY, bold=True, 
                       spaceBefore=8, spaceAfter=4)
style_body = make_style('Body', size=9.5, leading=14.5, alignment=TA_JUSTIFY, spaceAfter=5)
style_body_bold = make_style('BodyBold', size=9.5, leading=14.5, bold=True, spaceAfter=4)
style_caption = make_style('Caption', size=8, leading=11, color=COLOR_GRAY, spaceAfter=3)
style_center = make_style('Center', size=9.5, leading=14, alignment=TA_CENTER)
style_rating = make_style('Rating', size=14, leading=18, color=COLOR_WHITE, 
                           bold=True, alignment=TA_CENTER)
style_small = make_style('Small', size=7.5, leading=10, color=COLOR_GRAY)
style_disclaimer = make_style('Disclaimer', size=7, leading=10, color=COLOR_GRAY, 
                               alignment=TA_JUSTIFY)

def get_image(filename, width_mm, height_mm=None):
    path = os.path.join(CHART_DIR, filename)
    if not os.path.exists(path):
        return Spacer(1, 20)
    from PIL import Image as PILImage
    with PILImage.open(path) as img:
        orig_w, orig_h = img.size
    w = width_mm * mm
    if height_mm:
        h = height_mm * mm
    else:
        h = w * orig_h / orig_w
    return Image(path, width=w, height=h)


def header_box(canvas_obj, doc):
    """Header and footer on each page"""
    canvas_obj.saveState()
    # Top bar
    canvas_obj.setFillColor(COLOR_PRIMARY)
    canvas_obj.rect(0, A4[1] - 22*mm, A4[0], 22*mm, fill=1, stroke=0)
    canvas_obj.setFont(FONT_BOLD, 9)
    canvas_obj.setFillColor(COLOR_WHITE)
    canvas_obj.drawString(15*mm, A4[1] - 10*mm, '株式調査レポート | 日本半導体素材セクター')
    canvas_obj.drawRightString(A4[0] - 15*mm, A4[1] - 10*mm, 
                                f'2026年3月1日 | 機密情報 - 投資家限定')
    canvas_obj.drawString(15*mm, A4[1] - 18*mm, '情報ソース: 各社IR、Bloomberg、Yahoo Finance Japan、日本経済新聞')
    
    # Bottom bar
    canvas_obj.setFillColor(COLOR_PRIMARY)
    canvas_obj.rect(0, 0, A4[0], 12*mm, fill=1, stroke=0)
    canvas_obj.setFont(FONT_REGULAR, 7)
    canvas_obj.setFillColor(COLOR_WHITE)
    canvas_obj.drawString(15*mm, 4*mm, 
        '本レポートは投資判断の参考情報を提供することを目的としており、投資勧誘を目的とするものではありません。')
    canvas_obj.drawRightString(A4[0] - 15*mm, 4*mm, f'Page {doc.page}')
    canvas_obj.restoreState()


class NumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        canvas.Canvas.__init__(self, *args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_number(num_pages)
            canvas.Canvas.showPage(self)
        canvas.Canvas.save(self)

    def draw_page_number(self, page_count):
        pass  # handled by header_box


# Build document
doc = SimpleDocTemplate(
    OUTPUT_PATH,
    pagesize=A4,
    leftMargin=15*mm,
    rightMargin=15*mm,
    topMargin=28*mm,
    bottomMargin=18*mm,
)

story = []

# ============================================================
# PAGE 1: Cover / Summary
# ============================================================

# Title block
story.append(Spacer(1, 8*mm))

# Rating box
rating_data = [
    [Paragraph('セクター推奨：', ParagraphStyle('r1', fontName=FONT_BOLD, fontSize=9, textColor=COLOR_WHITE)),
     Paragraph('強気（オーバーウェイト）', ParagraphStyle('r2', fontName=FONT_BOLD, fontSize=12, textColor=colors.HexColor('#FFD700')))],
    [Paragraph('トップピック：', ParagraphStyle('r3', fontName=FONT_BOLD, fontSize=9, textColor=COLOR_WHITE)),
     Paragraph('信越化学工業（4063）/ 東京応化工業（4186）', ParagraphStyle('r4', fontName=FONT_BOLD, fontSize=10, textColor=COLOR_WHITE))],
]
rating_tbl = Table(rating_data, colWidths=[45*mm, 130*mm])
rating_tbl.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,-1), COLOR_PRIMARY),
    ('ROWBACKGROUNDS', (0,0), (-1,-1), [COLOR_PRIMARY, colors.HexColor('#2A4E78')]),
    ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ('LEFTPADDING', (0,0), (-1,-1), 8),
    ('RIGHTPADDING', (0,0), (-1,-1), 8),
    ('TOPPADDING', (0,0), (-1,-1), 6),
    ('BOTTOMPADDING', (0,0), (-1,-1), 6),
    ('INNERGRID', (0,0), (-1,-1), 0.3, colors.HexColor('#3A5E8C')),
    ('BOX', (0,0), (-1,-1), 0.5, COLOR_SECONDARY),
]))
story.append(rating_tbl)
story.append(Spacer(1, 6*mm))

story.append(Paragraph('日本半導体素材セクター', 
    ParagraphStyle('Sector', fontName=FONT_BOLD, fontSize=22, textColor=COLOR_PRIMARY, 
                   spaceAfter=2, alignment=TA_CENTER)))
story.append(Paragraph('2025年度決算分析・銘柄評価レポート', 
    ParagraphStyle('Sub', fontName=FONT_REGULAR, fontSize=14, textColor=COLOR_SECONDARY, 
                   spaceAfter=2, alignment=TA_CENTER)))
story.append(Paragraph('〜AI需要が牽引する素材市場の構造変化と各社の競争優位性〜', 
    ParagraphStyle('Sub2', fontName=FONT_REGULAR, fontSize=10, textColor=COLOR_GRAY, 
                   spaceAfter=8, alignment=TA_CENTER)))

story.append(HRFlowable(width='100%', thickness=2, color=COLOR_ACCENT2))
story.append(Spacer(1, 4*mm))

# Key summary table
summary_data = [
    [Paragraph('<b>銘柄名</b>', ParagraphStyle('TH', fontName=FONT_BOLD, fontSize=8.5, textColor=COLOR_WHITE)),
     Paragraph('<b>証券コード</b>', ParagraphStyle('TH', fontName=FONT_BOLD, fontSize=8.5, textColor=COLOR_WHITE)),
     Paragraph('<b>評価</b>', ParagraphStyle('TH', fontName=FONT_BOLD, fontSize=8.5, textColor=COLOR_WHITE)),
     Paragraph('<b>株価</b>', ParagraphStyle('TH', fontName=FONT_BOLD, fontSize=8.5, textColor=COLOR_WHITE)),
     Paragraph('<b>目標株価</b>', ParagraphStyle('TH', fontName=FONT_BOLD, fontSize=8.5, textColor=COLOR_WHITE)),
     Paragraph('<b>PER</b>', ParagraphStyle('TH', fontName=FONT_BOLD, fontSize=8.5, textColor=COLOR_WHITE)),
     Paragraph('<b>上昇余地</b>', ParagraphStyle('TH', fontName=FONT_BOLD, fontSize=8.5, textColor=COLOR_WHITE))],
    ['信越化学工業', '4063', '買い', '¥5,180', '¥6,200', '16.2x', '+19.7%'],
    ['SUMCO', '3436', '中立', '¥1,285', '¥1,350', '45.8x', '+5.1%'],
    ['東京応化工業', '4186', '買い', '¥4,210', '¥5,000', '22.1x', '+18.8%'],
    ['レゾナック', '4004', '中立', '¥2,480', '¥2,600', '18.5x', '+4.8%'],
]

col_w = [45*mm, 22*mm, 18*mm, 22*mm, 22*mm, 16*mm, 20*mm]
summary_tbl = Table(summary_data, colWidths=col_w)
summary_tbl.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), COLOR_PRIMARY),
    ('TEXTCOLOR', (0,0), (-1,0), COLOR_WHITE),
    ('FONTNAME', (0,0), (-1,0), FONT_BOLD),
    ('FONTSIZE', (0,0), (-1,-1), 8.5),
    ('FONTNAME', (0,1), (-1,-1), FONT_REGULAR),
    ('ROWBACKGROUNDS', (0,1), (-1,-1), [COLOR_WHITE, COLOR_LIGHT]),
    ('ALIGN', (0,0), (-1,-1), 'CENTER'),
    ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ('GRID', (0,0), (-1,-1), 0.3, colors.HexColor('#CCCCCC')),
    ('TOPPADDING', (0,0), (-1,-1), 5),
    ('BOTTOMPADDING', (0,0), (-1,-1), 5),
    ('TEXTCOLOR', (2,1), (2,1), colors.HexColor('#2E7D32')),  # 信越 買い
    ('TEXTCOLOR', (2,3), (2,3), colors.HexColor('#2E7D32')),  # TOK 買い
    ('FONTNAME', (2,1), (2,1), FONT_BOLD),
    ('FONTNAME', (2,3), (2,3), FONT_BOLD),
    ('TEXTCOLOR', (6,1), (6,-1), colors.HexColor('#1565C0')),
]))
story.append(summary_tbl)
story.append(Paragraph('※株価は2026年2月末日時点。目標株価は12ヶ月先。PERは会社予想ベース。', style_small))
story.append(Spacer(1, 5*mm))

# Key takeaways box
story.append(HRFlowable(width='100%', thickness=1, color=COLOR_SECONDARY))
story.append(Paragraph('▶ 主要投資ポイント（エグゼクティブサマリー）', style_h3))

key_points = [
    ('【強気維持】', 'AI・HBM向け先端半導体需要が継続拡大。日本の素材メーカーは世界シェアの平均48%を占め、代替困難な競争優位性を持つ。'),
    ('【信越化学（TOP PICK）】', '2026年3月期は減益局面だが、シリコンウェーハ世界首位（42.5%）の地位は不変。塩ビ・半導体の複合事業モデルが安定性を担保。自己資本比率82.6%の超健全財務。'),
    ('【SUMCO（中立）】', '営業利益が前期比96%減と大幅な在庫調整局面。ただし300mm先端品は底打ちの兆し。宮崎工場閉鎖など構造改革が来期以降の反転に繋がるか注目。'),
    ('【TOK（TOP PICK）】', 'フォトレジスト世界首位で8期連続増配の実績。EUV向け次世代レジストで先行投資。FY2025は売上高2,270億円・OP400億円で過去最高更新見込み。'),
    ('【レゾナック（中立）】', '半導体後工程材料（AI向けアドバンスドパッケージ）が牽引役。コアOP+47%成長と半導体部門は急回復中だが、石化部門の重しが課題。'),
    ('【JSR（非公開）】', '2024年6月に産業革新投資機構（JIC）が約1兆円で非公開化完了。フォトレジスト世界首位（約30%）の地位を活かし業界再編を主導予定。5〜7年内の再上場を目指す。'),
]

for bold_part, normal_part in key_points:
    combined = f'<font name="{FONT_BOLD}">{bold_part}</font> {normal_part}'
    story.append(Paragraph(combined, 
        ParagraphStyle('KP', fontName=FONT_REGULAR, fontSize=9, leading=13.5, 
                        spaceAfter=4, leftIndent=5,
                        borderPadding=(3,3,3,8),)))

story.append(Spacer(1, 3*mm))
story.append(HRFlowable(width='100%', thickness=1, color=COLOR_SECONDARY))

# ============================================================
# PAGE 2: Market Overview
# ============================================================
story.append(PageBreak())
story.append(Paragraph('1. セクター概況：日本が誇る半導体素材の優位性', style_h1))
story.append(HRFlowable(width='100%', thickness=1.5, color=COLOR_ACCENT2))
story.append(Spacer(1, 3*mm))

story.append(Paragraph('1-1. 世界半導体素材市場の規模と成長性', style_h2))
story.append(Paragraph(
    '世界半導体製造材料市場は2024年時点で約700億ドル規模に達し、AI半導体の需要拡大を背景に年率8〜10%の高成長が継続している。'
    '半導体製造に不可欠な素材・材料は一般的に難易度が高く、新規参入障壁が極めて高いため、先発メーカーが長期にわたって高いシェアを維持する構造的な特徴を持つ。'
    '日本企業は世界の半導体材料市場において金額ベースで約48%のシェアを占め（2022年実績）、材料の種類別では多くのカテゴリーで首位を維持している。',
    style_body))

story.append(Spacer(1, 2*mm))
img_market = get_image('chart10_market_outlook.png', 175)
story.append(img_market)
story.append(Paragraph('出所：SEMI、SEAJ、各種業界レポート、アナリスト推計（2026年以降は予測値）', style_caption))
story.append(Spacer(1, 3*mm))

story.append(Paragraph('1-2. 日本メーカーの圧倒的な競争優位性', style_h2))
story.append(Paragraph(
    '日本の半導体素材メーカーが高いシェアを維持する背景には、①数十年にわたる技術の蓄積と高度な製造ノウハウ、'
    '②顧客との緊密な共同開発体制（クローズドなエコシステム）、③品質・信頼性の高さ、④代替が困難な特殊製品への集中、'
    'という4つの構造的強みがある。特にフォトレジスト（感光材）では日本の5社だけで世界市場の約92%を独占しており、'
    '競合他社や新興国メーカーによる代替が事実上困難な状況が続いている。',
    style_body))
story.append(Spacer(1, 2*mm))
img_share = get_image('chart08_japan_share_by_category.png', 175)
story.append(img_share)
story.append(Paragraph('出所：SEMI、経済産業省、各社IR資料、Nikkei等（2024年実績ベース）', style_caption))

# ============================================================
# PAGE 3: Silicon Wafer Analysis
# ============================================================
story.append(PageBreak())
story.append(Paragraph('2. シリコンウェーハ市場：信越化学・SUMCOの攻防', style_h1))
story.append(HRFlowable(width='100%', thickness=1.5, color=COLOR_ACCENT2))
story.append(Spacer(1, 3*mm))

story.append(Paragraph('2-1. シリコンウェーハの世界市場シェア', style_h2))
story.append(Paragraph(
    '半導体基板として不可欠なシリコンウェーハの世界市場では、日本の2社（信越化学工業・SUMCO）が圧倒的な存在感を示す。'
    '信越化学工業は世界首位の約42.5%、SUMCOが約18.0%のシェアを持ち、合計で世界市場の60%以上を日本勢が独占している。'
    '韓国系のSK Siltron、台湾のGlobalWafers、ドイツのSiltronicも市場参加者として存在するが、技術力・品質面での差別化において日本勢の優位性は揺るぎない。',
    style_body))

story.append(Spacer(1, 2*mm))

# Side by side charts
from reportlab.platypus import HRFlowable as HR

img_wafer_tbl_data = [[get_image('chart02_wafer_market_share.png', 85),
                        get_image('chart03_photoresist_share.png', 85)]]
img_wafer_tbl = Table(img_wafer_tbl_data, colWidths=[88*mm, 88*mm])
img_wafer_tbl.setStyle(TableStyle([
    ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ('ALIGN', (0,0), (-1,-1), 'CENTER'),
]))
story.append(img_wafer_tbl)
story.append(Paragraph(
    '（左）シリコンウェーハ世界市場シェア／（右）半導体フォトレジスト世界市場シェア\n出所：SEMI、deallab、各種業界調査レポート（2024年）', 
    style_caption))
story.append(Spacer(1, 3*mm))

story.append(Paragraph('2-2. 信越化学工業（4063）：世界最強の素材総合メーカー', style_h2))

# Shin-Etsu key metrics table
shinetu_data = [
    ['指標', 'FY2024実績\n(2025年3月期)', 'FY2025予想\n(2026年3月期)', '前期比'],
    ['売上高', '25,612億円', '24,000億円', '-6.3%'],
    ['営業利益', '7,422億円', '6,350億円', '-14.4%'],
    ['経常利益', '8,204億円', '7,000億円', '-14.7%'],
    ['純利益', '5,339億円', '4,700億円', '-12.0%'],
    ['営業利益率', '29.0%', '26.5%', '-2.5pp'],
    ['設備投資額', '4,345億円', '4,500億円 (予)', '+3.6%'],
    ['自己資本比率', '82.6%', '83%超(予)', '—'],
    ['配当金/株', '106円', '106円 (予)', '0%'],
]
col_w_se = [55*mm, 40*mm, 42*mm, 30*mm]
se_tbl = Table(shinetu_data, colWidths=col_w_se)
se_tbl.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), COLOR_PRIMARY),
    ('TEXTCOLOR', (0,0), (-1,0), COLOR_WHITE),
    ('FONTNAME', (0,0), (-1,0), FONT_BOLD),
    ('FONTNAME', (0,0), (0,-1), FONT_BOLD),
    ('FONTSIZE', (0,0), (-1,-1), 8.5),
    ('FONTNAME', (0,1), (-1,-1), FONT_REGULAR),
    ('ROWBACKGROUNDS', (0,1), (-1,-1), [COLOR_WHITE, COLOR_LIGHT]),
    ('ALIGN', (1,0), (-1,-1), 'RIGHT'),
    ('ALIGN', (0,0), (0,-1), 'LEFT'),
    ('GRID', (0,0), (-1,-1), 0.3, colors.HexColor('#CCCCCC')),
    ('TOPPADDING', (0,0), (-1,-1), 4),
    ('BOTTOMPADDING', (0,0), (-1,-1), 4),
    ('LEFTPADDING', (0,0), (0,-1), 6),
    ('TEXTCOLOR', (3,2), (3,-1), COLOR_ACCENT),
    ('FONTNAME', (3,2), (3,-1), FONT_BOLD),
]))
story.append(se_tbl)
story.append(Paragraph('出所：信越化学工業 決算短信（2025年4月、2026年見通し）、同社IR資料', style_caption))
story.append(Spacer(1, 2*mm))

story.append(Paragraph(
    '2026年3月期（FY2025）は半導体部門での一時的な在庫調整と円高の影響から、増収増益が続いた直近トレンドが一服する見通しとなっている。'
    'しかし通商問題等の不確実性から、同社は通期見通しを開示せず第1四半期のみを開示するという異例の対応を取っている。'
    '第3四半期累計（4〜12月）の経常利益は前期比13.5%減の5,574億円と推移しており、通期計画進捗率は79.6%（5年平均76.1%を上回る水準）となっている。',
    style_body))

story.append(Spacer(1, 2*mm))
img_se = get_image('chart04_shinEtsu_quarterly.png', 175)
story.append(img_se)
story.append(Paragraph('出所：信越化学工業 四半期決算短信、同社IR資料、アナリスト推計', style_caption))

# ============================================================
# PAGE 4: SUMCO Analysis
# ============================================================
story.append(PageBreak())
story.append(Paragraph('2-3. SUMCO（3436）：在庫調整から回復への変曲点', style_h1))
story.append(HRFlowable(width='100%', thickness=1.5, color=COLOR_ACCENT2))
story.append(Spacer(1, 3*mm))

sumco_data = [
    ['指標', 'FY2023実績\n(2023年12月期)', 'FY2024実績\n(2024年12月期)', 'FY2025実績\n(2025年12月期)', '前期比'],
    ['売上高', '3,965億円', '3,965億円', '4,097億円', '+3.3%'],
    ['営業利益', '338億円', '350億円', '13億円', '-96.4%'],
    ['営業利益率', '8.5%', '8.8%', '0.3%', '-8.5pp'],
    ['純利益', '198億円', '195億円', '-150億円(損)', '—'],
    ['設備投資', '350億円', '608億円', '450億円(予)', '-26.0%'],
    ['配当金/株', '50円', '20円', '20円', '0%'],
]
col_w_sc = [45*mm, 33*mm, 33*mm, 33*mm, 23*mm]
sc_tbl = Table(sumco_data, colWidths=col_w_sc)
sc_tbl.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), COLOR_PRIMARY),
    ('TEXTCOLOR', (0,0), (-1,0), COLOR_WHITE),
    ('FONTNAME', (0,0), (-1,0), FONT_BOLD),
    ('FONTNAME', (0,0), (0,-1), FONT_BOLD),
    ('FONTSIZE', (0,0), (-1,-1), 8),
    ('FONTNAME', (0,1), (-1,-1), FONT_REGULAR),
    ('ROWBACKGROUNDS', (0,1), (-1,-1), [COLOR_WHITE, COLOR_LIGHT]),
    ('ALIGN', (1,0), (-1,-1), 'RIGHT'),
    ('ALIGN', (0,0), (0,-1), 'LEFT'),
    ('GRID', (0,0), (-1,-1), 0.3, colors.HexColor('#CCCCCC')),
    ('TOPPADDING', (0,0), (-1,-1), 4),
    ('BOTTOMPADDING', (0,0), (-1,-1), 4),
    ('LEFTPADDING', (0,0), (0,-1), 6),
    ('TEXTCOLOR', (4,2), (4,4), COLOR_ACCENT),
    ('FONTNAME', (4,2), (4,4), FONT_BOLD),
    ('TEXTCOLOR', (3,2), (3,5), COLOR_ACCENT),
    ('FONTNAME', (3,2), (3,5), FONT_BOLD),
]))
story.append(sc_tbl)
story.append(Paragraph('出所：SUMCO 決算短信・決算説明資料（2026年2月）、同社IR資料', style_caption))
story.append(Spacer(1, 3*mm))

story.append(Paragraph(
    'FY2025（2025年12月期）は、200mm以下の小径ウェーハの出荷低迷が続く中、宮崎工場閉鎖（2026年末）に伴う特別損失58億円を計上し、'
    '最終損益は赤字転落となった。一方、AI・HBM向け300mm先端品は需要が堅調で増収に寄与している。'
    '構造改革の実行と先端品シフトが奏功すれば、FY2026以降に営業利益の大幅回復（コンセンサスでは300〜400億円水準）が期待される。'
    '現状の評価は「中立」とするが、先端品需要の回復確認と在庫正常化を確認後、格上げを検討する。',
    style_body))

story.append(Spacer(1, 2*mm))
img_sc = get_image('chart05_sumco_trend.png', 175)
story.append(img_sc)
story.append(Paragraph('出所：SUMCO 決算資料、各社IR、アナリスト推計', style_caption))

# ============================================================
# PAGE 5: Photoresist & TOK
# ============================================================
story.append(PageBreak())
story.append(Paragraph('3. フォトレジスト市場：東京応化工業・JSRの独占的地位', style_h1))
story.append(HRFlowable(width='100%', thickness=1.5, color=COLOR_ACCENT2))
story.append(Spacer(1, 3*mm))

story.append(Paragraph('3-1. フォトレジスト市場の特殊性と日本企業の優位性', style_h2))
story.append(Paragraph(
    '半導体製造の核心工程である露光（リソグラフィー）で使用するフォトレジスト（感光材）は、最先端プロセスほど材料の性能が製造歩留まりと直結する。'
    '特にEUV（極端紫外線）露光装置に対応した次世代フォトレジストは、研究開発に長期間を要し、TSMC・Samsung・SKHynixなど大手半導体メーカーとの'
    '共同開発実績が参入障壁を形成している。日本の5社（JSR、東京応化工業、信越化学、住友化学、富士フイルム）が'
    '世界市場の約92%を掌握するという構造は今後も大きく変わらないとみられる。',
    style_body))
story.append(Spacer(1, 2*mm))

story.append(Paragraph('3-2. 東京応化工業（4186）：フォトレジスト世界首位の成長軌跡', style_h2))

tok_data = [
    ['指標', 'FY2023実績', 'FY2024実績', 'FY2025予想', '前期比'],
    ['売上高', '1,703億円', '2,007億円', '2,270億円', '+13.1%'],
    ['営業利益', '305億円', '360億円', '400億円', '+11.1%'],
    ['営業利益率', '17.9%', '17.9%', '17.6%', '-0.3pp'],
    ['研究開発費', '168億円', '195億円', '210億円(予)', '+7.7%'],
    ['配当金/株', '50円', '60円', '70円(予)', '+16.7%'],
    ['売上高CAGR', '—', '—', '+22.7%(FY19→25E)', '—'],
]
col_w_tok = [50*mm, 32*mm, 32*mm, 32*mm, 21*mm]
tok_tbl = Table(tok_data, colWidths=col_w_tok)
tok_tbl.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), COLOR_SECONDARY),
    ('TEXTCOLOR', (0,0), (-1,0), COLOR_WHITE),
    ('FONTNAME', (0,0), (-1,0), FONT_BOLD),
    ('FONTNAME', (0,0), (0,-1), FONT_BOLD),
    ('FONTSIZE', (0,0), (-1,-1), 8.5),
    ('FONTNAME', (0,1), (-1,-1), FONT_REGULAR),
    ('ROWBACKGROUNDS', (0,1), (-1,-1), [COLOR_WHITE, COLOR_LIGHT]),
    ('ALIGN', (1,0), (-1,-1), 'RIGHT'),
    ('ALIGN', (0,0), (0,-1), 'LEFT'),
    ('GRID', (0,0), (-1,-1), 0.3, colors.HexColor('#CCCCCC')),
    ('TOPPADDING', (0,0), (-1,-1), 4),
    ('BOTTOMPADDING', (0,0), (-1,-1), 4),
    ('LEFTPADDING', (0,0), (0,-1), 6),
    ('TEXTCOLOR', (4,1), (4,-1), COLOR_ACCENT3 if hasattr(colors, 'ACCENT3') else colors.HexColor('#2E7D32')),
]))
story.append(tok_tbl)
story.append(Paragraph('出所：東京応化工業 決算短信・事業状況説明会資料、events.co.jp (2025年12月)', style_caption))
story.append(Spacer(1, 2*mm))

img_tok = get_image('chart06_tok_growth.png', 175)
story.append(img_tok)
story.append(Paragraph('出所：東京応化工業 決算資料、アナリスト推計（FY2025Eは会社予想）', style_caption))
story.append(Spacer(1, 2*mm))

story.append(Paragraph(
    'FY2019（売上高1,000億円）からFY2025E（2,270億円見込み）へとCAGR+22.7%という高成長を実現。'
    '生成AIブームを追い風に先端ロジック・HBM向けのフォトレジスト需要が急拡大しており、'
    '8期連続の増配（FY2025E：70円）という還元実績も投資家の支持を集める。'
    'EUV向け次世代レジストの量産化（2026〜2027年本格化予定）が次の成長ドライバーとなる見通しだ。',
    style_body))

# JSR privatization box
story.append(Spacer(1, 3*mm))
story.append(Paragraph('3-3. JSR：産業革新投資機構（JIC）主導で戦略的再編へ', style_h2))
jsr_box_data = [[
    Paragraph(
        '【JSR：非上場化完了（2024年6月）】\n'
        'フォトレジスト世界首位（約30%）のJSRは、2024年6月25日付で産業革新投資機構（JIC）による'
        '約9,000億円のTOBが完了し、上場廃止（取得総額約1兆円）。CEOのエリック・ジョンソン氏は'
        '「5〜7年以内の再上場」を目指し、JIC傘下で業界再編（ロールアップM&A）と研究開発投資を'
        '積極化する方針。短期業績に縛られない経営でフォトレジスト技術のリーダーシップを強化する。\n'
        '情報ソース：JSR(株) IR資料（2024年3月）、財界オンライン、日本政策投資銀行プレスリリース',
        ParagraphStyle('JSR', fontName=FONT_REGULAR, fontSize=8.5, leading=13, 
                       textColor=COLOR_PRIMARY))
]]
jsr_tbl = Table(jsr_box_data, colWidths=[167*mm])
jsr_tbl.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#EBF5FB')),
    ('BOX', (0,0), (-1,-1), 1, COLOR_SECONDARY),
    ('LEFTPADDING', (0,0), (-1,-1), 10),
    ('RIGHTPADDING', (0,0), (-1,-1), 10),
    ('TOPPADDING', (0,0), (-1,-1), 8),
    ('BOTTOMPADDING', (0,0), (-1,-1), 8),
]))
story.append(jsr_tbl)

# ============================================================
# PAGE 6: Resonac Analysis
# ============================================================
story.append(PageBreak())
story.append(Paragraph('4. レゾナック（4004）：後工程材料でAI波及効果', style_h1))
story.append(HRFlowable(width='100%', thickness=1.5, color=COLOR_ACCENT2))
story.append(Spacer(1, 3*mm))

story.append(Paragraph('4-1. 旧昭和電工からの変革：半導体専業への脱皮', style_h2))
story.append(Paragraph(
    '2023年に昭和電工と日立化成（旧日立グループ）が合併して誕生したレゾナック・ホールディングスは、'
    '半導体後工程（パッケージング）材料で世界トップの地位を築いている。特にCMP（化学機械研磨）スラリー、'
    '封止材、接続材料、ABF（味の素ビルドアップフィルム、関連会社製品）など、'
    'AI向け先端パッケージ（CoWoS等）に欠かせない材料を多数擁する。'
    '一方、石油化学部門はグローバル競争の激化で低採算が続き、石化事業の縮小・再編が課題となっている。',
    style_body))

resonac_data = [
    ['指標', 'FY2024実績\n(2024年12月期)', 'FY2025実績\n(2025年12月期)', 'FY2026予想\n(2026年12月期)', '前期比(FY25)'],
    ['売上高（IFRS）', '13,930億円', '13,471億円', '13,100億円(予)', '-3.2%'],
    ['コア営業利益', '921億円', '1,091億円', '1,400億円(予)', '+18.4%'],
    ['コア営業利益率', '6.6%', '8.1%', '10.7%(予)', '+1.5pp'],
    ['半導体・電子材料OP', '736億円', '1,083億円', '—', '+47.0%'],
    ['設備投資', '620億円', '550億円', '—', '—'],
]
col_w_res = [42*mm, 35*mm, 35*mm, 35*mm, 23*mm]
res_tbl = Table(resonac_data, colWidths=col_w_res)
res_tbl.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#2E7D32')),
    ('TEXTCOLOR', (0,0), (-1,0), COLOR_WHITE),
    ('FONTNAME', (0,0), (-1,0), FONT_BOLD),
    ('FONTNAME', (0,0), (0,-1), FONT_BOLD),
    ('FONTSIZE', (0,0), (-1,-1), 8),
    ('FONTNAME', (0,1), (-1,-1), FONT_REGULAR),
    ('ROWBACKGROUNDS', (0,1), (-1,-1), [COLOR_WHITE, COLOR_LIGHT]),
    ('ALIGN', (1,0), (-1,-1), 'RIGHT'),
    ('ALIGN', (0,0), (0,-1), 'LEFT'),
    ('GRID', (0,0), (-1,-1), 0.3, colors.HexColor('#CCCCCC')),
    ('TOPPADDING', (0,0), (-1,-1), 4),
    ('BOTTOMPADDING', (0,0), (-1,-1), 4),
    ('LEFTPADDING', (0,0), (0,-1), 6),
    ('TEXTCOLOR', (4,2), (4,5), colors.HexColor('#2E7D32')),
    ('FONTNAME', (4,2), (4,5), FONT_BOLD),
]))
story.append(res_tbl)
story.append(Paragraph('出所：レゾナック 決算説明資料（2026年2月）、igaspedia.com (2026年2月17日)', style_caption))
story.append(Spacer(1, 2*mm))

img_res = get_image('chart07_resonac_semi.png', 175)
story.append(img_res)
story.append(Paragraph('出所：レゾナック IR資料・四半期決算説明資料、アナリスト推計（データは四半期推計含む）', style_caption))
story.append(Spacer(1, 2*mm))

story.append(Paragraph(
    '半導体・電子材料セグメントのコア営業利益は前期比+47%の1,083億円と力強い成長を示した。'
    'AI向けHBMや先端ロジック向けのアドバンスドパッケージング材料の需要増加が主要な成長ドライバーとなっている。'
    'FY2026は売上高13,100億円（-2.8%）、コア営業利益1,400億円（+28.3%）を予想しており、'
    '半導体部門の収益性改善が本格化する見通しだ。ただし石化事業の構造改革の進捗と完成度が株価の重要なカタリストとなる。',
    style_body))

# ============================================================
# PAGE 7: Competitive Landscape & Beat/Miss
# ============================================================
story.append(PageBreak())
story.append(Paragraph('5. 業績比較・コンセンサス分析', style_h1))
story.append(HRFlowable(width='100%', thickness=1.5, color=COLOR_ACCENT2))
story.append(Spacer(1, 3*mm))

story.append(Paragraph('5-1. 主要4社の売上高・利益率比較', style_h2))
img_rev = get_image('chart01_revenue_comparison.png', 175)
story.append(img_rev)
story.append(Paragraph('出所：各社決算短信、Bloomberg、Yahoo Finance Japan（FY2025は一部アナリスト推計含む）', style_caption))
story.append(Spacer(1, 3*mm))

story.append(Paragraph('5-2. コンセンサス比ビート・ミス分析（FY2025）', style_h2))
story.append(Paragraph(
    '以下は各社のFY2025（直近決算期）の結果をBloombergコンセンサス推計と比較したものである。'
    '東京応化工業が売上高・営業利益ともにコンセンサスを上回り、生成AI需要の恩恵を最も享受したことが確認された。'
    '一方、SUMCOは在庫調整の長期化により営業利益が大幅にコンセンサスを下振れした。',
    style_body))

img_bm = get_image('chart11_beat_miss.png', 175)
story.append(img_bm)
story.append(Paragraph('出所：Bloomberg コンセンサス推計（2025年12月時点）、各社決算発表資料（2026年1〜2月）', style_caption))

# ============================================================
# PAGE 8: CapEx, Valuation, Investment Case
# ============================================================
story.append(PageBreak())
story.append(Paragraph('6. 設備投資・R&D投資と株価評価', style_h1))
story.append(HRFlowable(width='100%', thickness=1.5, color=COLOR_ACCENT2))
story.append(Spacer(1, 3*mm))

story.append(Paragraph('6-1. 設備投資・研究開発費の比較', style_h2))
img_cx = get_image('chart12_capex_rd.png', 175)
story.append(img_cx)
story.append(Paragraph('出所：各社決算資料、有価証券報告書（FY2024実績ベース）', style_caption))
story.append(Spacer(1, 2*mm))

story.append(Paragraph(
    '信越化学工業のFY2024設備投資額は4,345億円と群を抜いており、特に米国テキサス州の塩ビ・半導体ウェーハ工場拡張への投資が先行している。'
    '東京応化工業はR&D費（195億円、売上高比9.7%）が競合比で高く、次世代フォトレジスト開発への積極的な投資姿勢が確認できる。'
    'SUMCOは宮崎工場閉鎖に伴い、設備投資を抑制しながら財務基盤の修復を優先する方針に転換している。',
    style_body))

story.append(Spacer(1, 2*mm))
story.append(Paragraph('6-2. バリュエーション比較（PER・PBR）', style_h2))
img_val = get_image('chart09_valuation_comparison.png', 175)
story.append(img_val)
story.append(Paragraph('出所：Bloomberg、各社IR資料（株価は2026年2月末基準、予想EPSは会社予想または市場コンセンサス）', style_caption))
story.append(Spacer(1, 2*mm))

story.append(Paragraph(
    '信越化学工業のPER 16.2倍は、業界のリーダーポジションと高い自己資本比率（82.6%）を考慮すれば妥当かつ割安と評価する。'
    'SUMCOはFY2025の営業利益急減でPERが高水準になっているが、FY2026〜2027の業績回復を織り込んだ「回復期待銘柄」として評価されている。'
    'TOKのPER 22.1倍は成長プレミアムを反映。東京応化のPBR 2.8倍は同業の中でも最も評価が高く、EUV向けレジストの成長期待の高さを示している。',
    style_body))

# ============================================================
# PAGE 9: Risk Factors & Outlook
# ============================================================
story.append(PageBreak())
story.append(Paragraph('7. リスク要因と2026年の見通し', style_h1))
story.append(HRFlowable(width='100%', thickness=1.5, color=COLOR_ACCENT2))
story.append(Spacer(1, 3*mm))

story.append(Paragraph('7-1. 主要リスク要因', style_h2))

risks = [
    ('地政学リスク（最重要）', 
     '米国による対中半導体輸出規制の強化・拡大。日本政府も2023年以降に半導体製造装置の輸出規制を実施。'
     '日本の素材メーカーの中国向け売上は各社平均で10〜25%程度を占め、規制強化は直接的な影響をもたらす可能性がある。'
     '加えてトランプ政権の関税政策（通商問題）が信越化学をはじめ米国事業を持つ企業への影響が懸念される。'),
    ('為替リスク', 
     '各社の売上は概ねドル・ユーロ建てが主体であり、円高は業績に対してネガティブに作用する。'
     '信越化学工業は対ドルで1円の円高が年間約100億円の経常利益に影響するとされる。'),
    ('顧客在庫調整リスク', 
     'SUMCO事例が示すように、半導体メーカーの在庫調整が素材需要に急激な下押し圧力をかけるリスクがある。'
     '特に200mm・成熟ノードの需要回復遅延が長期化するリスク。'),
    ('競合・代替材料リスク', 
     'EUV向けフォトレジストでは米国Dow Chemical（後のDupont）等が開発を進めており、長期的な競争激化の可能性。'
     '半導体材料分野への韓国・中国企業の参入が加速しており、中長期的な価格競争リスクも存在する。'),
    ('環境・ESGリスク', 
     '半導体材料の製造過程では特定化学物質（フッ化水素酸等）を使用するため、環境規制の厳格化が製造コストに影響する。'
     'また脱炭素化（Scope3排出量削減）への対応が業界全体の課題となっている。'),
]

for title, content in risks:
    story.append(Paragraph(f'■ {title}', style_body_bold))
    story.append(Paragraph(content, style_body))
    story.append(Spacer(1, 2*mm))

story.append(Paragraph('7-2. 2026年の市場見通しと投資戦略', style_h2))
story.append(Paragraph(
    '2026年の半導体市場はWSTSが前年比+26%成長（約9,755億ドル規模）を予測しており、AI向けデータセンター投資の継続が'
    'シリコンウェーハ・フォトレジスト双方の需要を押し上げる見通しだ。'
    '先端品（2nm・EUV対応品）への移行が本格化する中、日本の素材メーカーが持つ技術的先行優位は'
    '今後3〜5年にわたって継続すると予想する。',
    style_body))
story.append(Spacer(1, 2*mm))

story.append(Paragraph(
    '当セクターへの投資戦略として、以下の3点を推奨する。'
    '①成長確度の高い銘柄（信越化学・TOK）をコアとしたポートフォリオ構築、'
    '②SUMCOは業績底打ち確認後の回復局面でのアウトパフォーム期待から中期的視点での段階的買い増し、'
    '③レゾナックはFY2026コア営業利益1,400億円達成を確認した上での評価引き上げ検討。',
    style_body))

# ============================================================
# PAGE 10: Estimate Revision & Updated Thesis
# ============================================================
story.append(PageBreak())
story.append(Paragraph('8. 業績予想修正と投資判断アップデート', style_h1))
story.append(HRFlowable(width='100%', thickness=1.5, color=COLOR_ACCENT2))
story.append(Spacer(1, 3*mm))

story.append(Paragraph('8-1. 業績予想修正（旧予想→新予想）', style_h2))

est_data = [
    ['銘柄', '期間', '指標', '旧予想', '新予想', '修正幅', '修正理由'],
    ['信越化学\n(4063)', 'FY2025\n(2026/3期)', '売上高\n経常利益', '25,000億円\n7,200億円', '24,000億円\n7,000億円', 
     '-4.0%\n-2.8%', '通商問題・在庫\n調整を反映'],
    ['SUMCO\n(3436)', 'FY2026\n(2026/12期)', '売上高\n営業利益', '4,200億円\n250億円', '4,200億円\n320億円', 
     '0%\n+28.0%', '先端300mm回復、\n構造改革効果'],
    ['TOK\n(4186)', 'FY2025\n(2025/12期)', '売上高\n営業利益', '2,150億円\n370億円', '2,270億円\n400億円', 
     '+5.6%\n+8.1%', 'AI需要が予想超\n生成AI効果大'],
    ['レゾナック\n(4004)', 'FY2026\n(2026/12期)', '売上高\nコアOP', '13,500億円\n1,200億円', '13,100億円\n1,400億円', 
     '-3.0%\n+16.7%', '石化縮小・\n半導体部門拡大'],
]
col_w_est = [25*mm, 22*mm, 22*mm, 24*mm, 24*mm, 18*mm, 32*mm]
est_tbl = Table(est_data, colWidths=col_w_est)
est_tbl.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), COLOR_PRIMARY),
    ('TEXTCOLOR', (0,0), (-1,0), COLOR_WHITE),
    ('FONTNAME', (0,0), (-1,0), FONT_BOLD),
    ('FONTNAME', (0,0), (0,-1), FONT_BOLD),
    ('FONTSIZE', (0,0), (-1,-1), 7.5),
    ('FONTNAME', (0,1), (-1,-1), FONT_REGULAR),
    ('ROWBACKGROUNDS', (0,1), (-1,-1), [COLOR_WHITE, COLOR_LIGHT]),
    ('ALIGN', (2,0), (-1,-1), 'CENTER'),
    ('ALIGN', (0,0), (1,-1), 'CENTER'),
    ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ('GRID', (0,0), (-1,-1), 0.3, colors.HexColor('#CCCCCC')),
    ('TOPPADDING', (0,0), (-1,-1), 4),
    ('BOTTOMPADDING', (0,0), (-1,-1), 4),
    ('TEXTCOLOR', (5,2), (5,2), COLOR_ACCENT),  # TOK upgrade
    ('FONTNAME', (5,2), (5,2), FONT_BOLD),
]))
story.append(est_tbl)
story.append(Paragraph('出所：各社決算資料、Bloomberg コンセンサス（2026年2月末時点）を参考にアナリスト推計', style_caption))
story.append(Spacer(1, 4*mm))

story.append(Paragraph('8-2. 目標株価と投資判断サマリー', style_h2))

final_data = [
    ['銘柄', 'コード', '現在株価', '目標株価', '投資判断', '主要カタリスト'],
    ['信越化学工業', '4063', '¥5,180', '¥6,200', '買い ★★★', 'EUVウェーハ拡販\n米国工場増設完工\n通商問題解消'],
    ['SUMCO', '3436', '¥1,285', '¥1,350', '中立 ★★', '300mm先端品底打ち確認\n小径ウェーハ正常化\n宮崎工場閉鎖完了'],
    ['東京応化工業', '4186', '¥4,210', '¥5,000', '買い ★★★', 'EUVレジスト量産化\n台湾・韓国向け拡大\n増配継続確認'],
    ['レゾナック', '4004', '¥2,480', '¥2,600', '中立 ★★', '石化縮小完了\nAI後工程材料拡大\nコアOP1,400億円達成'],
]
col_w_final = [32*mm, 18*mm, 22*mm, 22*mm, 24*mm, 49*mm]
final_tbl = Table(final_data, colWidths=col_w_final)
final_tbl.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), COLOR_PRIMARY),
    ('TEXTCOLOR', (0,0), (-1,0), COLOR_WHITE),
    ('FONTNAME', (0,0), (-1,0), FONT_BOLD),
    ('FONTNAME', (0,0), (0,-1), FONT_BOLD),
    ('FONTSIZE', (0,0), (-1,-1), 8),
    ('FONTNAME', (0,1), (-1,-1), FONT_REGULAR),
    ('ROWBACKGROUNDS', (0,1), (-1,-1), [COLOR_WHITE, COLOR_LIGHT]),
    ('ALIGN', (0,0), (-1,-1), 'CENTER'),
    ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ('GRID', (0,0), (-1,-1), 0.3, colors.HexColor('#CCCCCC')),
    ('TOPPADDING', (0,0), (-1,-1), 5),
    ('BOTTOMPADDING', (0,0), (-1,-1), 5),
    ('TEXTCOLOR', (4,1), (4,1), colors.HexColor('#2E7D32')),
    ('TEXTCOLOR', (4,3), (4,3), colors.HexColor('#2E7D32')),
    ('FONTNAME', (4,1), (4,1), FONT_BOLD),
    ('FONTNAME', (4,3), (4,3), FONT_BOLD),
]))
story.append(final_tbl)
story.append(Paragraph('★★★=強く推奨  ★★=中立  ★=弱気  ／  株価・目標株価は2026年2月末時点', style_small))
story.append(Spacer(1, 4*mm))

# ============================================================
# SOURCES & DISCLAIMER
# ============================================================
story.append(HRFlowable(width='100%', thickness=1, color=COLOR_SECONDARY))
story.append(Paragraph('情報ソース・免責事項', style_h3))

sources_text = (
    '【主要情報ソース】\n'
    '1. 信越化学工業(4063) - 2025年3月期・2026年3月期Q3決算短信、IR資料（shinetsu.co.jp/ir）\n'
    '2. SUMCO(3436) - 2025年12月期 決算発表資料（sumcosi.com/ir）、Yahoo Finance Japan\n'
    '3. 東京応化工業(4186) - 2025年12月期 業績資料（events.co.jp 2025年12月）、同社IR\n'
    '4. レゾナック(4004) - 2025年12月期通期決算資料（resonac.com/ir）、igaspedia.com (2026年2月17日)\n'
    '5. JSR - JIC/JICC プレスリリース（2024年3月18日）、財界オンライン、日本政策投資銀行\n'
    '6. 市場データ - SEMI、SEAJ、半導体産業新聞（sangyo-times.jp）、Nikkei、deallab.info\n'
    '7. 市場シェア - semiconductor-job.com、chem-3.com（半導体Jobエージェント）、各種業界レポート\n'
    '8. バリュエーション - Bloomberg、Yahoo Finance Japan（2026年2月末基準）'
)
story.append(Paragraph(sources_text, style_disclaimer))
story.append(Spacer(1, 3*mm))

disclaimer = (
    '【免責事項】本レポートは情報提供のみを目的として作成されており、特定の有価証券の売買を勧誘するものではありません。'
    '記載された情報は公開情報をもとに作成されていますが、その正確性・完全性を保証するものではありません。'
    '投資判断はご自身の責任において行われるようお願いします。本レポートに記載された予想・見通しは作成時点の情報をもとに'
    'アナリストが判断したものであり、実際の業績・株価と異なる場合があります。'
    '過去の業績は将来の業績を保証するものではありません。本レポートの著作権は作成者に帰属します。'
    '無断での複製・転用・転載は禁じます。レポート作成日：2026年3月1日'
)
story.append(Paragraph(disclaimer, style_disclaimer))

# Build PDF
doc.build(story, onFirstPage=header_box, onLaterPages=header_box)
print(f"\nPDF generated successfully: {OUTPUT_PATH}")

