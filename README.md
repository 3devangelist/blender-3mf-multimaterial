# Blender 3MF multimaterial

Add-on para o Blender que exporta peças com várias partes para um 3MF que o slicer abre já pronto:

- cada objeto do Blender vira uma **parte** do mesmo objeto no slicer;
- cada parte leva o **filamento** (extrusora) que lhe foi dado no Blender;
- opcionalmente, cada objeto ou parte leva **definições próprias** (por exemplo altura de camada, enchimento) e **faixas de altura** com definições diferentes.

É genérico: serve para qualquer peça multimaterial, não para um caso em particular.

## Slicers alvo

| Slicer | Estado |
|---|---|
| OrcaSlicer | protótipo testado (2026-12-13): 2 partes, filamentos certos, volumes iguais aos do Blender |
| Bambu Studio | mesmo formato do Orca; por testar |
| PrusaSlicer | formato diferente; a versão 3.0 mudou o leitor de 3MF, por verificar |

Os pormenores de cada formato estão em [docs/formatos.md](docs/formatos.md).

## Estado

Fase de definição. A pasta `prototipo/` tem o script que gerou o primeiro 3MF de teste para o Orca.

## Ideia de interface

1. Selecionar os objetos no Blender.
2. Painel "3MF multimaterial": número do filamento de cada objeto, nome da parte, tipo (parte, modificador, bloqueador de suportes…).
3. Opcional: definições por objeto e faixas de altura.
4. Exportar → escolher o slicer (Orca, Bambu, Prusa).

## Antes de publicar

O repositório é privado. Falta escolher a licença.
