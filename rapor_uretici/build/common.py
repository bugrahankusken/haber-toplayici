from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER, TA_LEFT
F='/usr/share/fonts/truetype/crosextra/'
pdfmetrics.registerFont(TTFont('C',F+'Carlito-Regular.ttf'))
pdfmetrics.registerFont(TTFont('C-B',F+'Carlito-Bold.ttf'))
pdfmetrics.registerFont(TTFont('C-I',F+'Carlito-Italic.ttf'))
pdfmetrics.registerFont(TTFont('C-BI',F+'Carlito-BoldItalic.ttf'))
pdfmetrics.registerFont(TTFont('DJ','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
pdfmetrics.registerFontFamily('C',normal='C',bold='C-B',italic='C-I',boldItalic='C-BI')
def sym(ch,color=None):
    c=f' color="{color}"' if color else ''
    return f'<font name="DJ"{c}>{ch}</font>'
def P(name,**k):
    d=dict(fontName='C',fontSize=9.5,leading=12.6,textColor=colors.HexColor('#222222'),alignment=TA_LEFT)
    d.update(k); return ParagraphStyle(name,**d)
