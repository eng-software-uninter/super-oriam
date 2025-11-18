import xml.etree.ElementTree as ET
import math

def parse_svg_entities(path):
    tree = ET.parse(path)
    root = tree.getroot()

    ns = {
        "svg": "http://www.w3.org/2000/svg",
        "ink": "http://www.inkscape.org/namespaces/inkscape"
    }

    entities = []

    def f(v):
        return math.floor(float(v))

    for elem in root.iter():
        tag = elem.tag.split("}")[-1]

        ent_type = elem.get(f"{{{ns['ink']}}}label")

        if not ent_type:
            title = elem.find("svg:title", ns)
            if title is not None and title.text.strip():
                ent_type = title.text.strip()

        if not ent_type:
            continue

        if tag == "rect":
            entities.append({
                "type": ent_type,
                "x": f(elem.get("x", 0)),
                "y": f(elem.get("y", 0)),
                "width": f(elem.get("width", 0)),
                "height": f(elem.get("height", 0))
            })

        elif tag == "ellipse":
            entities.append({
                "type": ent_type,
                "cx": f(elem.get("cx", 0)),
                "cy": f(elem.get("cy", 0)),
                "rx": f(elem.get("rx", 0)),
                "ry": f(elem.get("ry", 0))
            })

    return entities
