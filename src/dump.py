"""Сохранение включительного диапазона памяти в XML."""

from xml.etree import ElementTree as ET


def address_range(text):
    """Разбирает диапазон в виде НАЧАЛО:КОНЕЦ."""
    first, separator, last = text.partition(":")
    if not separator or not first.isdecimal() or not last.isdecimal():
        raise ValueError("Укажите диапазон в виде НАЧАЛО:КОНЕЦ.")
    start, end = int(first), int(last)
    if start > end:
        raise ValueError("Начало диапазона больше конца.")
    return start, end


def write_dump(machine, path, start, end):
    """Записывает одну XML-ячейку для каждого запрошенного адреса."""
    root = ET.Element("memory", start=str(start), end=str(end))
    for address in range(start, end + 1):
        cell = ET.SubElement(root, "cell", address=str(address))
        cell.text = str(machine.read(address))
    ET.indent(root)
    ET.ElementTree(root).write(path, encoding="utf-8", xml_declaration=True)
