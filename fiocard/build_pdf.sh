set -e
cd "$(dirname "$0")"
node print.js
python3 - <<'PY'
import img2pdf
pt=lambda px: px/600*72
lay=img2pdf.get_layout_fun((pt(2164),pt(1416)))
open('entrega/rgb_tmp.pdf','wb').write(img2pdf.convert(['print_frente_600dpi.png','print_verso_600dpi.png'],layout_fun=lay))
PY
gs -q -dNOPAUSE -dBATCH -sDEVICE=pdfwrite -dCompatibilityLevel=1.4 -sColorConversionStrategy=CMYK -sProcessColorModel=DeviceCMYK -dRenderIntent=1 -dPDFSETTINGS=/prepress -dAutoFilterColorImages=false -dColorImageFilter=/FlateEncode -dDownsampleColorImages=false -sOutputFile=entrega/tmp_cmyk.pdf entrega/rgb_tmp.pdf
python3 - <<'PY'
import pikepdf
b=8.4
for src,dst in (('entrega/tmp_cmyk.pdf','entrega/FioCard_DrRodrigoBoccaletti_GRAFICA_CMYK.pdf'),('entrega/rgb_tmp.pdf','entrega/FioCard_DrRodrigoBoccaletti_RGB_referencia.pdf')):
    p=pikepdf.open(src)
    for pg in p.pages:
        mb=[float(x) for x in pg.MediaBox]
        pg.BleedBox=pikepdf.Array(mb)
        pg.TrimBox=pikepdf.Array([mb[0]+b,mb[1]+b,mb[2]-b,mb[3]-b])
    p.save(dst)
PY
rm entrega/tmp_cmyk.pdf entrega/rgb_tmp.pdf
cp print_frente_600dpi.png entrega/FioCard_frente_600dpi_RGB.png; cp print_verso_600dpi.png entrega/FioCard_verso_600dpi_RGB.png
