# Formatos 3MF por slicer

Notas tiradas do código-fonte dos slicers. Marca-se o que foi testado e o que é só leitura do código.

## OrcaSlicer e Bambu Studio

Fonte: `src/libslic3r/Format/bbs_3mf.cpp` (OrcaSlicer 2.6.0-dev).

### Partes: uma malha por parte

O leitor atual cria as partes a partir de **componentes** (`_generate_volumes_new`). A divisão de uma malha por intervalos de triângulos (`firstid`/`lastid`) já não é usada para isto.

**Testado (2026-12-13):** um 3MF com uma só malha e intervalos de triângulos abriu como **uma** parte.

Estrutura que funcionou em `3D/3dmodel.model`:

```xml
<resources>
  <object id="1" type="model"><mesh>…parte 1…</mesh></object>
  <object id="2" type="model"><mesh>…parte 2…</mesh></object>
  <object id="3" type="model">
    <components>
      <component objectid="1"/>
      <component objectid="2"/>
    </components>
  </object>
</resources>
<build><item objectid="3" printable="1"/></build>
```

### Filamento e definições: `Metadata/model_settings.config`

```xml
<config>
  <object id="3">
    <metadata key="name" value="Nome do objeto"/>
    <metadata key="extruder" value="1"/>
    <part id="1" subtype="normal_part">
      <metadata key="name" value="Parte 1"/>
      <metadata key="extruder" value="4"/>
    </part>
    <part id="2" subtype="normal_part">
      <metadata key="name" value="Parte 2"/>
      <metadata key="extruder" value="1"/>
    </part>
  </object>
</config>
```

- `object id` = id do objeto com os componentes; `part id` = id da malha do componente.
- As outras `metadata` do objeto que não são `name` nem `module` são lidas como definições do objeto (`config.set_deserialize`), por isso a altura de camada, o enchimento e outras podem ir aqui. **Por testar.**
- `subtype`: `normal_part`, `modifier_part`, `negative_part`, `support_blocker`, `support_enforcer` (ver `ModelVolume::type_from_string`).
- O ficheiro funcionou **sem** a etiqueta `Application`. Com `Application` = `BambuStudio-…` ou `OrcaSlicer-…`, o leitor passa a tratá-lo como ficheiro próprio e fica mais exigente.

### Por estudar

- Faixas de altura (`layer_config_ranges`): ficheiro e formato.
- Cores dos filamentos e nomes no projeto (`project_settings.config`), se valer a pena.

## PrusaSlicer

- Até à 2.x: uma só malha por objeto, partes por intervalos de triângulos em `Metadata/Slic3r_PE_model.config` (`<volume firstid lastid>` com `<metadata type="volume" key="extruder">`). **Só leitura de memória; confirmar no código.**
- Na 3.0 (`PrusaSlicer-3.0-ref`): o leitor de 3MF foi reescrito (`src/slic3r-shared/src/Slic3r/Biz/Format/3mf.cpp`) e `Slic3r_PE_model.config` passou para `Config/Legacy/3mf_legacy.cpp`. **Por verificar** que formato a 3.0 escreve e se continua a ler o antigo.
