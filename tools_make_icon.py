"""Render the pkedit icon to assets/pkedit.ico and assets/pkedit.png.

Three coloured timeline tracks split by a red playhead, in a dark rounded panel. Styled to match
the pk tool family (the PK cap of pkcap, pkplayer): thick near-black outline, soft gradients,
drawn in a 64-unit box and scaled to each size.
"""

import sys
from io import BytesIO
from pathlib import Path

from PIL import Image
from PySide6.QtCore import QBuffer, QIODevice, QPointF, QRectF, Qt
from PySide6.QtGui import QColor, QImage, QLinearGradient, QPainter, QPainterPath, QPen, QPolygonF
from PySide6.QtWidgets import QApplication

INK = QColor("#0A0D18")  # outline colour shared by the pk icons
OUTLINE = 3.6


def _grad(y0, y1, c0, c1):
    g = QLinearGradient(0, y0, 0, y1)
    g.setColorAt(0, QColor(c0))
    g.setColorAt(1, QColor(c1))
    return g


def _pen(width):
    return QPen(INK, width, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin)


def paint(p: QPainter) -> None:
    p.setPen(_pen(OUTLINE))
    p.setBrush(_grad(9, 55, "#2C303B", "#14161D"))
    p.drawRoundedRect(QRectF(3, 9, 58, 46), 6, 6)
    tracks = [
        (14, 18, 52, "#FFD23A", "#F2A900"),
        (27, 9, 46, "#4A9BFF", "#1F6FE0"),
        (40, 14, 52, "#5BE07A", "#22A84A"),
    ]
    for y, x0, x1, c0, c1 in tracks:
        p.setPen(_pen(2.2))
        p.setBrush(_grad(y, y + 9, c0, c1))
        p.drawRoundedRect(QRectF(x0, y, x1 - x0, 9), 2.2, 2.2)
    # playhead: outlined red line with a triangle on top
    x, top, bot = 34, 2, 58
    p.setPen(QPen(INK, 7.5, Qt.SolidLine, Qt.FlatCap))
    p.drawLine(QPointF(x, top + 8), QPointF(x, bot))
    p.setPen(QPen(QColor("#FF3B2E"), 3.6, Qt.SolidLine, Qt.FlatCap))
    p.drawLine(QPointF(x, top + 8), QPointF(x, bot - 1.8))
    path = QPainterPath()
    path.addPolygon(QPolygonF([QPointF(x - 9, top), QPointF(x + 9, top), QPointF(x, top + 12)]))
    path.closeSubpath()
    p.setPen(_pen(3))
    p.setBrush(_grad(top, top + 12, "#FF6A4A", "#E8261A"))
    p.drawPath(path)


def render(size: int) -> QImage:
    img = QImage(size, size, QImage.Format_ARGB32)
    img.fill(Qt.transparent)
    p = QPainter(img)
    p.setRenderHint(QPainter.Antialiasing)
    p.scale(size / 64, size / 64)
    paint(p)
    p.end()
    return img


def main() -> None:
    app = QApplication(sys.argv)  # noqa: F841
    out = Path(__file__).resolve().parent / "assets"
    out.mkdir(exist_ok=True)
    render(512).save(str(out / "pkedit.png"))
    images = []
    for size in (16, 20, 24, 32, 40, 48, 64, 128, 256):
        buf = QBuffer()
        buf.open(QIODevice.WriteOnly)
        render(size).save(buf, "PNG")
        images.append(Image.open(BytesIO(bytes(buf.data()))).convert("RGBA"))
    images[-1].save(out / "pkedit.ico", sizes=[im.size for im in images], append_images=images[:-1])
    print("wrote", out / "pkedit.ico")


if __name__ == "__main__":
    main()
