# -*- coding: utf-8 -*-
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn

FONT = 'WenQuanYi Micro Hei'
GREY = RGBColor(0x44, 0x44, 0x44)
RED = RGBColor(0xC0, 0x00, 0x00)

doc = Document()
sec = doc.sections[0]
sec.page_width, sec.page_height = Cm(21.0), Cm(29.7)
for m in ('top_margin', 'bottom_margin'):
    setattr(sec, m, Cm(1.6))
sec.left_margin = sec.right_margin = Cm(1.8)

st = doc.styles['Normal']
st.font.name = FONT
st.font.size = Pt(10)
st.element.rPr.rFonts.set(qn('w:eastAsia'), FONT)
st.paragraph_format.space_after = Pt(3)

def para(text, size=10, bold=False, color=None, align=None, space_before=0, space_after=3):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(space_after)
    if align == 'center':
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(text)
    r.font.size = Pt(size); r.bold = bold
    r.font.name = FONT
    r._element.rPr.rFonts.set(qn('w:eastAsia'), FONT)
    if color: r.font.color.rgb = color
    return p

def heading(text, size=12):
    para(text, size=size, bold=True, space_before=10, space_after=4)

def table(rows, widths, header_fill='D9E2F3', size=9, first_col_bold=False, red_cells=()):
    t = doc.add_table(rows=len(rows), cols=len(rows[0]))
    t.style = 'Table Grid'
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, row in enumerate(rows):
        for j, cell in enumerate(row):
            c = t.cell(i, j)
            c.width = Cm(widths[j])
            p = c.paragraphs[0]
            p.paragraph_format.space_before = Pt(1); p.paragraph_format.space_after = Pt(1)
            r = p.add_run(str(cell))
            r.font.size = Pt(size); r.font.name = FONT
            r._element.rPr.rFonts.set(qn('w:eastAsia'), FONT)
            if i == 0:
                r.bold = True
                shd = c._tc.get_or_add_tcPr()
                from docx.oxml import OxmlElement
                e = OxmlElement('w:shd'); e.set(qn('w:fill'), header_fill)
                shd.append(e)
            elif first_col_bold and j == 0:
                r.bold = True
            if (i, j) in red_cells:
                r.font.color.rgb = RED
    for row in t.rows:
        for j, c in enumerate(row.cells):
            c.width = Cm(widths[j])
    return t

# ---------------- 标题 ----------------
para('2027 年 1 月皮肤科排班「改0 → 改1」变更对照', size=16, bold=True, align='center', space_after=2)
para('金欣星 ｜ 制表 2026-12-24 ｜ 共 8 处变动（1 处待确认），二唤不变', size=9.5, color=GREY, align='center', space_after=8)

para('数据来源：2701 皮肤科月排班-（改1）.pdf（院区值班页截图）+ 2027.1 月周排班（改1）.pdf 五页截图；'
     '对照基准：2026-12-23 定稿的改0版（已上线 shift.ics / cron 提醒）。'
     '判读方式：分块放大逐格读数，底色取像素众数（白 254 / 灰 190 / 钱塘灰 216 / 手术青绿）。',
     size=8.5, color=GREY, space_after=8)

# ---------------- 一、结论 ----------------
heading('一、一句话结论')
para('1. 二唤（月表一唤/二唤/三唤）没有任何变化：仍是 2026-12-30、2027-01-11、2027-01-23。')
para('2. 白班共 8 处变动：3 天取消（1.7、1.11、1.12）、1 天由半天变全天（1.8）、'
     '2 天升级为「兼会诊」（1.15、1.22）、2 天换院区（1.26、1.28）。')
p = para('3. 1 月白班 23 天 → 20 天；折合半天 43 → 39；会诊班 11 天 → 13 天。')
para('4. 1.11 不再是「双班」：原来「下午门诊接当晚二唤」，现在整天休、只上夜班。', bold=True)

# ---------------- 二、变动明细 ----------------
heading('二、变动明细（8 处）')
rows = [
    ['日期', '星期', '改0（旧）', '改1（新）', '判读依据'],
    ['1.7', '四', '余杭 · 门诊（全天）', '取消，改为休', '「休」块 1.7 列写有金欣星；庆春上/下午、余杭、之江、钱塘 1.7 列均无'],
    ['1.8', '五', '庆春 · 下午门诊（上午休，无会诊）', '庆春 · 全天门诊（无会诊）', '庆春上午普通第3小行 + 下午普通第3小行均为金欣星，两格白底 254'],
    ['1.11', '一', '庆春 · 下午门诊兼会诊（上午休）', '取消（仅当晚二唤）', '庆春上/下午 1.11 列均无；「休」块 1.11 列有金欣星；月表二唤 1.11'],
    ['1.12', '二', '之江 · 门诊（全天）', '取消（无班）', '庆春上/下午、余杭、之江、钱塘 1.12 列均无金欣星'],
    ['1.15', '五', '庆春 · 全天门诊', '庆春 · 全天门诊兼会诊', '上午普通第3小行白底 254；下午普通第2小行灰底 190 → 下午兼会诊'],
    ['1.22', '五', '钱塘 · 门诊', '钱塘 · 门诊兼会诊（待确认）', '钱塘「普通」整行底色 216，五页全部为 216、无白格；按「整行灰=兼会诊」口径记会诊'],
    ['1.26', '二', '庆春 · 全天门诊', '余杭 · 门诊（全天）', '余杭普通第3小行白底 254；庆春上/下午 1.26 列均无'],
    ['1.28', '四', '余杭 · 门诊（全天）', '钱塘 · 门诊兼会诊', '钱塘普通第1小行，底色 216'],
]
table(rows, [1.5, 1.0, 4.3, 4.2, 6.4], size=8.5, red_cells={(6, 3)})
para('注：1.27 余杭·门诊未变（改1 落在余杭普通第2小行、白底 254），因此改1 后是 1.26 与 1.27 连续两天余杭门诊。',
     size=8.5, color=GREY, space_before=3)

# ---------------- 三、未变动 ----------------
heading('三、未变动的部分')
para('· 白班照旧 15 天：1.1、1.4、1.5、1.6、1.10、1.13、1.14、1.16、1.18、1.20、1.21、1.24、1.27、1.29、1.30（另 2026-12-30 钱塘调班照旧）。', size=9.5)
para('· 二唤 3 次：2026-12-30（周二，当天另有白班，唯一双班日）、2027-01-11（周一）、2027-01-23（周六）。', size=9.5)
para('· 休：改1 为 1.7、1.11、1.19、1.25；无班日：1.2、1.3、1.9、1.12、1.17、1.23、1.31。', size=9.5)

# ---------------- 四、改1 全表 ----------------
heading('四、改1 后的 1 月白班全表（20 天，按周）')
rows2 = [
    ['周次', '日期与班次'],
    ['第 1 周\n(12.28–1.3)', '1.1 周五　余杭 · 门诊兼会诊（余门会）'],
    ['第 2 周\n(1.4–1.10)', '1.4 周一　钱塘 · 门诊兼会诊｜1.5 周二　之江 · 门诊兼会诊（上午体检）｜1.6 周三　余杭 · 手术\n'
                          '1.8 周五　庆春 · 全天门诊（无会诊）｜1.10 周日　钱塘 · 门诊兼会诊'],
    ['第 3 周\n(1.11–1.17)', '1.13 周三　钱塘 · 门诊兼会诊｜1.14 周四　之江 · 门诊兼会诊｜1.15 周五　庆春 · 全天门诊兼会诊｜1.16 周六　余杭 · 门诊'],
    ['第 4 周\n(1.18–1.24)', '1.18 周一　余杭 · 手术｜1.20 周三　余杭 · 门诊兼会诊｜1.21 周四　之江 · 门诊\n'
                          '1.22 周五　钱塘 · 门诊兼会诊（待确认）｜1.24 周日　庆春 · 门诊兼会诊（周日写上午行=全天）'],
    ['第 5 周\n(1.25–1.31)', '1.26 周二　余杭 · 门诊｜1.27 周三　余杭 · 门诊｜1.28 周四　钱塘 · 门诊兼会诊\n'
                          '1.29 周五　之江 · 门诊兼会诊｜1.30 周六　之江 · 门诊兼会诊'],
]
table(rows2, [2.6, 14.8], size=8.5)

# ---------------- 五、总量对比 ----------------
heading('五、总量对比')
rows3 = [
    ['项目', '改0', '改1', '变化'],
    ['1 月白班天数', '23', '20', '−3'],
    ['折合半天数', '43', '39', '−4'],
    ['其中会诊班', '11', '13', '+2'],
    ['其中手术班', '2', '2', '0'],
    ['余杭 / 钱塘 / 之江 / 庆春', '8 / 4 / 6 / 5', '7 / 5 / 5 / 3', '庆春 −2'],
    ['半天班', '3（1.5、1.8、1.11）', '1（1.5 上午体检）', '−2'],
    ['二唤次数', '3（12.30、1.11、1.23）', '3（同左）', '0'],
    ['双班日', '12.30、1.11', '12.30', '−1'],
]
table(rows3, [5.4, 4.6, 4.6, 2.8], size=9)

# ---------------- 六、待确认 ----------------
heading('六、待你确认 / 待办')
para('1. 1.22（周五）钱塘：按「整行灰 216 = 兼会诊」已记为「钱门会」；若科室口径认为钱塘普通行的灰只是底色、不算会诊，'
     '告我一句即改回「钱门」。', size=9.5)
para('2. 1.5 周二之江：上午体检 → 门诊实际在下午，按缩写口径应为「之门下会」，现线上为「之门会」，是否一并改。', size=9.5)
para('3. 已落地：specs/shift.txt、线上 shift.ics（21 条：12-30 + 1 月 20 天）、两个提醒 cron（前一天 20:00 / 当天 7:00）'
     '对照表均按改1 重写；1.11、1.23 已改为「只有二唤」文案，双班提示只保留 12-30。', size=9.5)

doc.save('/home/ubuntu/sched_repo/2027-01排班_改0改1对照_金欣星.docx')
print('docx saved')
