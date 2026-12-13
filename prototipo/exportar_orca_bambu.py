"""Protótipo: exporta objetos do Blender como partes de um só objeto, para OrcaSlicer / Bambu Studio.

Correr dentro do Blender (consola Python ou Text Editor). Testado no OrcaSlicer 2.6.0-dev em 2026-12-13.
Uso:
    exportar(r"C:\\caminho\\peca.3mf", "Nome do objeto",
             [("Base", "ObjetoBlender1", 4), ("Corpo", "ObjetoBlender2", 1)])
Cada parte é (nome no slicer, nome do objeto no Blender, número do filamento).
As malhas saem com os modificadores aplicados, nas coordenadas locais de cada objeto.
"""
import zipfile
from xml.sax.saxutils import quoteattr

import bpy

CONTENT_TYPES = """<?xml version="1.0" encoding="UTF-8"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
<Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/>
<Default Extension="config" ContentType="text/xml"/>
</Types>"""

RELS = """<?xml version="1.0" encoding="UTF-8"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
<Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/>
</Relationships>"""


def _malha_xml(obj_id, obj, depsgraph):
    avaliado = obj.evaluated_get(depsgraph)
    me = avaliado.to_mesh()
    me.calc_loop_triangles()
    vs = "\n".join('<vertex x="%.5f" y="%.5f" z="%.5f"/>' % tuple(v.co) for v in me.vertices)
    ts = "\n".join('<triangle v1="%d" v2="%d" v3="%d"/>' % tuple(t.vertices) for t in me.loop_triangles)
    avaliado.to_mesh_clear()
    return f'<object id="{obj_id}" type="model"><mesh><vertices>\n{vs}\n</vertices><triangles>\n{ts}\n</triangles></mesh></object>'


def exportar(caminho, nome_objeto, partes, filamento_objeto=1):
    dg = bpy.context.evaluated_depsgraph_get()
    malhas = [_malha_xml(i + 1, bpy.data.objects[ob], dg) for i, (_, ob, _) in enumerate(partes)]
    id_pai = len(partes) + 1
    comps = "".join(f'<component objectid="{i + 1}"/>' for i in range(len(partes)))
    modelo = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<model unit="millimeter" xml:lang="en-US" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02">\n'
        "<resources>\n" + "\n".join(malhas) + "\n"
        f'<object id="{id_pai}" type="model"><components>{comps}</components></object>\n'
        f'</resources>\n<build><item objectid="{id_pai}" printable="1"/></build>\n</model>'
    )
    partes_xml = "\n".join(
        f'  <part id="{i + 1}" subtype="normal_part">\n'
        f'   <metadata key="name" value={quoteattr(nome)}/>\n'
        f'   <metadata key="extruder" value="{fil}"/>\n  </part>'
        for i, (nome, _, fil) in enumerate(partes)
    )
    config = (
        '<?xml version="1.0" encoding="UTF-8"?>\n<config>\n'
        f' <object id="{id_pai}">\n'
        f'  <metadata key="name" value={quoteattr(nome_objeto)}/>\n'
        f'  <metadata key="extruder" value="{filamento_objeto}"/>\n'
        f"{partes_xml}\n </object>\n</config>"
    )
    with zipfile.ZipFile(caminho, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", CONTENT_TYPES)
        z.writestr("_rels/.rels", RELS)
        z.writestr("3D/3dmodel.model", modelo)
        z.writestr("Metadata/model_settings.config", config)
    return caminho
