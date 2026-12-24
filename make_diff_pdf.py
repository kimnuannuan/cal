# -*- coding: utf-8 -*-
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle

pdfmetrics.registerFont(TTFont('WQY', '/usr/share/fonts/truetype/wqy/wqy-microhei.ttc', subfontIndex=0))
pdfmetrics.registerFont(TTFont('WQY-B', '/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc', subfontIndex=0))

T   = ParagraphStyle('T', fontName='WQY-B', fontSize=15.5, leading=20, alignment=1, spaceAfter=2)
SUB = ParagraphStyle('SUB', fontName='WQY', fontSize=8.8, leading=12, alignment=1,
                     textColor=colors.HexColor('#444444'), spaceAfter=8)
SRC = ParagraphStyle('SRC', fontName='WQY', fontSize=8.0, leading=11,
                     textColor=colors.HexColor('#555555'), spaceAfter=8)
H   = ParagraphStyle('H', fontName='WQY-B', fontSize=11.5, leading=15, spaceBefore=9, spaceAfter=3)
B   = ParagraphStyle('B', fontName='WQY', fontSize=9.4, leading=13.5, spaceAfter=2.5)
NOTE= ParagraphStyle('NOTE', fontName='WQY', fontSize=8.2, leading=11,
                     textColor=colors.HexColor('#555555'), spaceBefore=2, spaceAfter=2)
CELL= ParagraphStyle('CELL', fontName='WQY', fontSize=8.2, leading=10.5)
CELLB= ParagraphStyle('CELLB', fontName='WQY-B', fontSize=8.4, leading=10.5)
CELLR= ParagraphStyle('CELLR', fontName='WQY-B', fontSize=8.4, leading=10.5, textColor=colors.HexColor('#C00000'))

def tbl(data, widths, red=(), hdr_bg='#D9E2F3'):
    rows = []
    for i, row in enumerate(data):
        out = []
        for j, c in enumerate(row):
            st = CELLB if i == 0 else (CELLR if (i, j) in red else CELL)
            out.append(Paragraph(str(c).replace('\n', '<br/>'), st))
        rows.append(out)
    t = Table(rows, colWidths=[w * cm for w in widths], repeatRows=1)
    style = [
        ('GRID', (0, 0), (-1, -1), 0.4, colors.HexColor('#9AA6B2')),
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor(hdr_bg)),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('LEFTPADDING', (0, 0), (-1, -1), 3.5),
        ('RIGHTPADDING', (0, 0), (-1, -1), 3.5),
        ('TOPPADDING', (0, 0), (-1, -1), 2.5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 2.5),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#F5F7FA')]),
    ]
    t.setStyle(TableStyle(style))
    return t

S = []
S.append(Paragraph('2027 年 1 月皮肤科排班「改0 → 改1」变更对照', T))
S.append(Paragraph('金欣星 ｜ 制表 2026-12-24 ｜ 共 8 处变动（其中 1 处待确认）｜ 二唤不变', SUB))
S.append(Paragraph(
    '数据来源：2701 皮肤科月排班-（改1）.pdf（院区值班页）+ 2027.1 月周排班（改1）.pdf 五页截图；'
    '对照基准：2026-12-23 定稿的改0版（已上线 shift.ics 与两个提醒 cron）。'
    '判读方式：整页定位 → 分块放大逐格读数 → 底色取像素众数（白 254、庆春/余杭/之江灰 190、钱塘整行灰 216、手术青绿）。', SRC))

S.append(Paragraph('一、一句话结论', H))
S.append(Paragraph('1. <b>二唤（月表一唤/二唤/三唤）没有任何变化</b>：仍是 2026-12-30、2027-01-11、2027-01-23。', B))
S.append(Paragraph('2. 白班 8 处变动：3 天取消（1.7、1.11、1.12）、1 天由半天变全天（1.8）、2 天升级为「兼会诊」（1.15、1.22）、2 天换院区（1.26、1.28）。', B))
S.append(Paragraph('3. 1 月白班 <b>23 天 → 20 天</b>；折合半天 43 → 39；会诊班 11 天 → 13 天；手术班 2 天不变。', B))
S.append(Paragraph('4. <b>1.11 不再是「双班」</b>：原来「下午门诊接当晚二唤」，现在整天休、只上夜间二唤。', B))

S.append(Paragraph('二、变动明细（8 处）', H))
S.append(tbl([
    ['日期', '星期', '改0（旧）', '改1（新）', '判读依据'],
    ['1.7', '四', '余杭 · 门诊（全天）', '取消，改为休', '「休」块 1.7 列写有金欣星；庆春上/下午、余杭、之江、钱塘 1.7 列均无'],
    ['1.8', '五', '庆春 · 下午门诊（上午休，无会诊）', '庆春 · 全天门诊（无会诊）', '庆春上午普通第3小行 + 下午普通第3小行均为金欣星，两格白底 254'],
    ['1.11', '一', '庆春 · 下午门诊兼会诊（上午休）', '取消（仅当晚二唤）', '庆春上/下午 1.11 列均无；「休」块 1.11 列有金欣星；月表二唤在 1.11'],
    ['1.12', '二', '之江 · 门诊（全天）', '取消（无班）', '庆春上/下午、余杭、之江、钱塘的 1.12 列均无金欣星'],
    ['1.15', '五', '庆春 · 全天门诊', '庆春 · 全天门诊兼会诊', '上午普通第3小行白底 254；下午普通第2小行灰底 190 → 下午兼会诊'],
    ['1.22', '五', '钱塘 · 门诊', '钱塘 · 门诊兼会诊（待确认）', '钱塘「普通」整行底色 216，五页全部 216、无白格；按「整行灰 = 兼会诊」口径记为会诊'],
    ['1.26', '二', '庆春 · 全天门诊', '余杭 · 门诊（全天）', '余杭普通第3小行白底 254；庆春上/下午 1.26 列均无'],
    ['1.28', '四', '余杭 · 门诊（全天）', '钱塘 · 门诊兼会诊', '钱塘普通第1小行落在 1.28，底色 216'],
], [1.3, 0.9, 4.3, 4.1, 6.8], red={(6, 3)}))
S.append(Paragraph('注：1.27 余杭 · 门诊未变（改1 落在余杭普通第 2 小行、白底 254），所以改1 后是 <b>1.26 与 1.27 连续两天余杭门诊</b>。', NOTE))

S.append(Paragraph('三、未变动的部分', H))
S.append(Paragraph('· 白班照旧 15 天：1.1、1.4、1.5、1.6、1.10、1.13、1.14、1.16、1.18、1.20、1.21、1.24、1.27、1.29、1.30（另 2026-12-30 钱塘调班照旧）。', B))
S.append(Paragraph('· 二唤 3 次：2026-12-30（周三，当天另有白班，改1 后唯一双班日）、2027-01-11（周一）、2027-01-23（周六）。', B))
S.append(Paragraph('· 休：改1 为 1.7、1.11、1.19、1.25；无班日：1.2、1.3、1.9、1.12、1.17、1.23、1.31。', B))

S.append(Paragraph('四、改1 后的 1 月白班全表（20 天，按周）', H))
S.append(tbl([
    ['周次', '日期与班次'],
    ['第 1 周\n(12.28–1.3)', '1.1 周五　余杭 · 门诊兼会诊（余门会）'],
    ['第 2 周\n(1.4–1.10)', '1.4 周一　钱塘 · 门诊兼会诊　｜　1.5 周二　之江 · 门诊兼会诊（上午体检）　｜　1.6 周三　余杭 · 手术<br/>'
                            '1.8 周五　庆春 · 全天门诊（无会诊）　｜　1.10 周日　钱塘 · 门诊兼会诊'],
    ['第 3 周\n(1.11–1.17)', '1.13 周三　钱塘 · 门诊兼会诊　｜　1.14 周四　之江 · 门诊兼会诊　｜　1.15 周五　庆春 · 全天门诊兼会诊　｜　1.16 周六　余杭 · 门诊'],
    ['第 4 周\n(1.18–1.24)', '1.18 周一　余杭 · 手术　｜　1.20 周三　余杭 · 门诊兼会诊　｜　1.21 周四　之江 · 门诊<br/>'
                            '1.22 周五　钱塘 · 门诊兼会诊（待确认）　｜　1.24 周日　庆春 · 门诊兼会诊（周日写上午行 = 全天）'],
    ['第 5 周\n(1.25–1.31)', '1.26 周二　余杭 · 门诊　｜　1.27 周三　余杭 · 门诊　｜　1.28 周四　钱塘 · 门诊兼会诊<br/>'
                            '1.29 周五　之江 · 门诊兼会诊　｜　1.30 周六　之江 · 门诊兼会诊'],
], [2.4, 15.0]))

S.append(Paragraph('五、总量对比', H))
S.append(tbl([
    ['项目', '改0', '改1', '变化'],
    ['1 月白班天数', '23', '20', '−3'],
    ['折合半天数', '43', '39', '−4'],
    ['其中会诊班', '11', '13', '+2'],
    ['其中手术班', '2', '2', '0'],
    ['余杭 / 钱塘 / 之江 / 庆春', '8 / 4 / 6 / 5', '7 / 5 / 5 / 3', '庆春 −2'],
    ['半天班', '3 天（1.5、1.8、1.11）', '1 天（1.5 上午体检）', '−2'],
    ['二唤次数', '3（12.30、1.11、1.23）', '3（同上）', '0'],
    ['双班日', '12.30、1.11', '12.30', '−1'],
], [4.6, 4.6, 4.4, 3.0]))

S.append(Paragraph('六、待你确认 / 已落地', H))
S.append(Paragraph('1. <b>1.22（周五）钱塘</b>：按「整行灰 216 = 兼会诊」已记为「钱门会」；若科室口径认为钱塘普通行的灰只是底色、不算会诊，告我一句即改回「钱门」。', B))
S.append(Paragraph('2. <b>1.5（周二）之江</b>：上午体检 → 门诊实际在下午，按缩写口径应为「之门下会」，现线上是「之门会」，是否一并改。', B))
S.append(Paragraph('3. 已落地：specs/shift.txt、线上 shift.ics（21 条 = 12-30 + 1 月 20 天）、两个提醒 cron（前一天 20:00 / 当天 7:00）对照表均按改1 重写；1.11、1.23 改用「只有二唤」文案，双班提示只保留 12-30。', B))

out = '/home/ubuntu/sched_repo/2027-01排班_改0改1对照_金欣星.pdf'
doc = SimpleDocTemplate(out, pagesize=A4, leftMargin=1.5 * cm, rightMargin=1.5 * cm,
                        topMargin=1.4 * cm, bottomMargin=1.3 * cm,
                        title='2027-01 排班 改0→改1 对照（金欣星）')
doc.build(S)
print('ok ->', out)
