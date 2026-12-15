# Glossário de espanhol para português do Brasil

As formas da segunda coluna são as referências da edição brasileira. Nas entradas com vários sentidos, siga a indicação de contexto. As fórmulas, os nomes dos papéis e os títulos são fixos. As referências brasileiras nas notas orientam a escolha de palavras. Sua inclusão no livro depende de decisão editorial.

## Título, subtítulo e página inicial

| Español | Português (BR) | Notas |
| --- | --- | --- |
| Infraestructura de Datos Espaciales para Gobiernos Locales | Infraestrutura de dados espaciais para governos locais | Título do livro em `_quarto-es.yml`. |
| Hoja de ruta para los primeros pasos en la implementación de una IDE municipal | Roteiro para os primeiros passos na implantação de uma IDE municipal | Subtítulo em `_quarto-es.yml`. |
| Hoja de ruta para los primeros pasos en la implementación de una Infraestructura de Datos Espaciales municipal. | Roteiro para os primeiros passos na implantação de uma infraestrutura de dados espaciais municipal. | Linha em itálico em `_index.qmd`, com o termo por extenso como no original. |
| Resumen | Resumo | Cabeçalho da página inicial fornecido por `home-title` no perfil Quarto. |

## Terminologia de IDE e SIG

| Español | Português (BR) | Notas |
| --- | --- | --- |
| Infraestructura de Datos Espaciales (IDE) | infraestrutura de dados espaciais (IDE) | Feminino. Plural **IDEs**. Use a forma genérica em minúsculas. |
| Sistema de Información Geográfica (SIG) | sistema de informações geográficas (SIG) | Masculino. Use **SIG** em sentido genérico e **SIGs** ao contar sistemas. |
| SIG de escritorio / cliente SIG / SIG web | SIG de desktop / cliente SIG / SIG web | O cliente acessa dados ou serviços. Use **SIGs de desktop** no título fixo. `02-gobernanza.qmd`, `04-tecnologia.qmd`. |
| capa / capa de datos / capa de información | camada / camada de dados / camada de informação | Use *camada* quando o complemento estiver claro. Um conjunto de dados pode existir independentemente da camada que o representa. `03-gestion-operativa.qmd`, `04-tecnologia.qmd`. |
| conjunto de datos / dataset | conjunto de dados | Unidade de publicação e de licenciamento. `04-tecnologia.qmd`. |
| dato / datos | dado / dados | Use *registro* ou *valor* quando o contexto apontar para uma entrada ou valor específico. `03-gestion-operativa.qmd`, `05-sostenibilidad.qmd`. |
| información | informação | Preserve a sequência *dados → informação → conhecimento → sabedoria* em `05-sostenibilidad.qmd`. |
| datos espaciales / datos geoespaciales / geodatos | dados espaciais / dados geoespaciais / geodados | Preserve *espaciais* no nome genérico da IDE. |
| datos territoriales / información territorial | dados sobre o território / informação sobre o território | Use *dados territoriais* e *informação territorial* quando a construção ficar natural. O território inclui redes, serviços e população. `01-concepto-ide.qmd`, `03-gestion-operativa.qmd`. |
| geoservicio | geosserviço | Serviço geoespacial na rede, como WMS, WFS e WCS. `04-tecnologia.qmd`. [Visualizador de Mapas da INDE](https://inde.gov.br/VisualizadorMapas). |
| visor / visor cartográfico / visor web | visualizador / visualizador de mapas / visualizador web | Ferramenta de visualização, inclusive quando integrada ao geoportal. `01-concepto-ide.qmd`, `04-tecnologia.qmd`. |
| geoportal | geoportal | Porta de entrada para dados, metadados, serviços e mapas. `02-gobernanza.qmd`, `04-tecnologia.qmd`. |
| metadatos / metadatos espaciales | metadados / metadados espaciais | Use *metadados da camada* para o conjunto que documenta uma camada. `04-tecnologia.qmd`. |
| ficha de metadatos / perfil de metadatos / catálogo de metadatos | ficha de metadados / perfil de metadados / catálogo de metadados | A ficha descreve um recurso, o perfil define os requisitos e o catálogo reúne fichas pesquisáveis. `04-tecnologia.qmd`. |
| Catálogo de Objetos Geográficos (COG) / catálogo de objetos | catálogo de objetos geográficos | Escreva por extenso no título e na primeira ocorrência. Depois, use *catálogo de objetos* quando estiver claro. Deixe **COG** apenas como chave de consulta para o espanhol, pois na área a sigla identifica o formato Cloud Optimized GeoTIFF. `03-gestion-operativa.qmd`, `04-tecnologia.qmd`. [Padrão COG do OGC](https://www.ogc.org/standards/ogc-cloud-optimized-geotiff/). |
| objeto geográfico / objeto espacial / entidad vectorial | objeto geográfico / objeto espacial / feição vetorial | Use *objeto geográfico* no catálogo. Em CAD ou BIM, mantenha *objeto* para os elementos desses modelos. `03-gestion-operativa.qmd`, `04-tecnologia.qmd`, `05-sostenibilidad.qmd`. |
| Datos Básicos y Fundamentales (DByF) | dados básicos e fundamentais (DByF) | Conserve a sigla espanhola da categoria da IDERA. Inclui a base cadastral e viária nos exemplos municipais. `01-concepto-ide.qmd`, `03-gestion-operativa.qmd`. |
| diccionario de datos geoespaciales | dicionário de dados geoespaciais | Especifica atributos, tipos e valores permitidos. `03-gestion-operativa.qmd`. |
| campo / atributo / dominio de valores | campo / atributo / domínio de valores | O campo é a coluna da tabela, o atributo é a propriedade do objeto e o domínio estabelece os valores aceitos. Use **Domínio / valores permitidos** em `tbl-3-2`. `03-gestion-operativa.qmd`. |
| geometría / punto / línea / polígono | geometria / ponto / linha / polígono | Tipos no catálogo de objetos. |
| marco de referencia (geodésico) | referencial (geodésico) | Distinga o referencial geodésico, o SRC e a projeção cartográfica. `04-tecnologia.qmd`. |
| Sistema de Referencia de Coordenadas (SRC) | sistema de referência de coordenadas (SRC) | Forma usada na interface em português do QGIS. `04-tecnologia.qmd`. [Documentação do QGIS](https://docs.qgis.org/3.44/pt_BR/docs/user_manual/working_with_projections/working_with_projections.html). |
| georreferenciar / georreferenciado | georreferenciar / georreferenciado | Use *mapear* se o trecho apenas descrever a inclusão de algo no mapa. `03-gestion-operativa.qmd`, `04-tecnologia.qmd`. |
| geoproceso / geoprocesamiento | operação de geoprocessamento / geoprocessamento | O primeiro designa uma operação específica. `_index.qmd`, `04-tecnologia.qmd`. |
| teledetección | sensoriamento remoto | `_index.qmd`. |
| captura / recolección / carga de datos | captura / coleta / inserção de dados | Para digitar registros ou atributos, use *inserir* ou *preencher*. Para arquivos enviados à plataforma, use *carregar* ou *enviar*. `03-gestion-operativa.qmd`, `04-tecnologia.qmd`. |
| ajuste (snapping) | ajuste (snapping) | Em edição geométrica, use a forma com o termo inglês na primeira ocorrência. Preserve *ajuste de vértices* para o trabalho específico sobre parcelas. `03-gestion-operativa.qmd`, `04-tecnologia.qmd`. |
| validación topológica / control de calidad | validação topológica / controle de qualidade | Distinga a validação topológica da validação lógica e da verificação de atributos. `03-gestion-operativa.qmd`. |
| normalización / estandarización | padronização | Use *normalização* quando o objeto for a estrutura relacional da base. Padronize as camadas, os campos e os procedimentos conforme regras comuns. `03-gestion-operativa.qmd`, `04-tecnologia.qmd`, `05-sostenibilidad.qmd`. |
| normativa / norma / estándar | regulamentação / norma / padrão | Use *regras* para procedimentos internos e *normas* para exigências formais. WMS, WFS e WCS são padrões. `03-gestion-operativa.qmd`, `04-tecnologia.qmd`. |
| nodo | nó | Ator da rede institucional ou elemento geométrico em topologia, conforme o trecho. `02-gobernanza.qmd`, `03-gestion-operativa.qmd`. |
| custodio / organismo custodio / custodia | custodiante / órgão custodiante / custódia | O custodiante tem responsabilidade formal pelo dado. *Órgão* se aplica à instituição pública. `01-concepto-ide.qmd`, `02-gobernanza.qmd`, `03-gestion-operativa.qmd`, `04-tecnologia.qmd`. |
| dato autoritativo | dado oficial de referência | Dado validado pela área responsável, que é a fonte oficial. `01-concepto-ide.qmd`. |
| interoperabilidad | interoperabilidade | Troca e reaproveitamento de dados entre sistemas ou instituições. |
| consumo / consumir datos o servicios | uso / usar dados ou serviços | Use *consumir* para clientes que leem dados ou acessam serviços diretamente por integração. `04-tecnologia.qmd`. |
| publicación / liberación / des-publicación | publicação / disponibilização / retirada de publicação | Em prosa, prefira *publicar*, *disponibilizar* e *retirar do ar* conforme a ação. `03-gestion-operativa.qmd`, `04-tecnologia.qmd`. |
| datos públicos / datos abiertos / datos sensibles | dados públicos / dados abertos / dados sensíveis | *Públicos* descreve a condição ou o acesso. *Abertos* implica possibilidade de reutilização. Preserve o alcance de *sensíveis* definido pelo autor. `04-tecnologia.qmd`. |
| disociación / anonimización / agregación territorial | dissociação / anonimização / agregação territorial | Preserve os três termos nos trechos sobre proteção de dados e divulgação de estatísticas. `04-tecnologia.qmd`. |
| dato crudo / depuración del dato / insumos alfanuméricos | dado bruto / limpeza dos dados / insumos alfanuméricos | No modelo centralizado, as áreas fornecem insumos e a equipe central trata os dados. `02-gobernanza.qmd`. |
| cartografía / cartografía base / mapa base | cartografia / cartografia de base / mapa-base | *Cartografia de base* para o insumo, *mapa-base* para o mapa de referência exibido. `03-gestion-operativa.qmd`, `04-tecnologia.qmd`. |
| base gráfica / capa matriz / base territorial | base cartográfica / camada de base / base territorial | A primeira é a base atualizada pela equipe central. As outras sustentam as camadas temáticas. `02-gobernanza.qmd`, `03-gestion-operativa.qmd`. |
| trama vial / red vial / callejero / eje de calle | malha viária / rede viária / mapa de vias / eixo de via | No catálogo, **Eje de Calle / Callejero** é **Eixo de via / malha viária**, pois designa uma camada de linhas. `03-gestion-operativa.qmd`, `04-tecnologia.qmd`. |
| ráster / raster / vectorial | raster / raster / vetorial | Use **raster**, inclusive em *camada raster* e *dados raster*. |
| mapeo colaborativo / cartografía colaborativa | mapeamento colaborativo / cartografia colaborativa | Use o primeiro para a atividade e o segundo para seu produto. `_index.qmd`, `03-gestion-operativa.qmd`, `04-tecnologia.qmd`. |
| software libre y abierto / de código abierto y libre (FOSS) | software livre e de código aberto (FOSS) | *Gratuito* quando o autor tratar do preço. `02-gobernanza.qmd`, `04-tecnologia.qmd`. |
| CAD / diseño asistido por computadora | desenho assistido por computador (CAD) | Use *desenhos em CAD* para `planos CAD`, *plantas* para as peças de um projeto de obra. `04-tecnologia.qmd`. |
| OGC | Open Geospatial Consortium (OGC) | Preserve o nome da organização. `04-tecnologia.qmd`. |
| WMS / WFS / WCS | serviço de mapas na web (WMS) / serviço de feições na web (WFS) / serviço de coberturas na web (WCS) | São *Web Map Service*, *Web Feature Service* e *Web Coverage Service*. Use *WFS transacional* para a modalidade de edição. `04-tecnologia.qmd`. |
| CSW | serviço de catálogo na web (CSW) | O nome em inglês é *Catalogue Service for the Web*. `04-tecnologia.qmd`. |
| servidor de mapas / servidor de bases de datos | servidor de mapas / servidor de banco de dados | São funções distintas na arquitetura. `04-tecnologia.qmd`. |
| base de datos geográfica / base de datos relacional espacial / base de datos de producción | banco de dados geográficos / banco de dados relacional espacial / banco de dados de produção | Use **banco de dados** como forma genérica. Quando o autor nomear os dois componentes, escreva *PostgreSQL com a extensão PostGIS*. `03-gestion-operativa.qmd`, `04-tecnologia.qmd`. |
| pila tecnológica / stack tecnológico | stack tecnológico | Apresente como *conjunto de tecnologias (stack tecnológico)* na primeira ocorrência explicativa. Depois, use *stack* quando estiver claro. `04-tecnologia.qmd`. |
| stack empaquetado / stack modular | stack integrado / stack modular | A primeira opção agrupa os componentes em uma instalação, como o GeoNode. `04-tecnologia.qmd`. |
| datos geoespaciales nativos de la nube / nubes estáticas | dados geoespaciais nativos da nuvem / hospedagem estática na nuvem | No segundo caso, publicam-se arquivos, como GeoParquet ou PMTiles, em armazenamento estático. `04-tecnologia.qmd`. |
| despliegue / puesta en marcha / implementación | implantação / entrada em operação / implantação | Use *implantar* para IDE, servidor, geoportal e plataforma. Para funcionalidades, normas e procedimentos, conforme a ação, use *implementar*, *adotar* ou *aplicar*. `01-concepto-ide.qmd`, `04-tecnologia.qmd`, `05-sostenibilidad.qmd`. |
| OpenStreetMap (OSM) / etiqueta / ruteo | OpenStreetMap (OSM) / etiqueta / roteamento | Preserve chaves e valores literais, como `highway:*`, `name:Ovidio Lagos` e `NAM=Ovidio Lagos`. `04-tecnologia.qmd`. |
| extensión del lienzo | extensão da tela do mapa | Refere-se ao recorte geográfico exibido no QGIS para a consulta QuickOSM. `04-tecnologia.qmd`, `fig-4-18`. |
| librerías / complementos | bibliotecas / complementos | *Bibliotecas* para JavaScript, *complementos* para extensões do SIG. `04-tecnologia.qmd`. |
| arquitectura servidora / edición transaccional / capa de compatibilidad | infraestrutura de servidores / edição transacional / camada de compatibilidade | O último termo se refere à mediação entre os modelos de OSM e dos serviços OGC. `04-tecnologia.qmd`. |
| trazabilidad / reproyectar | rastreabilidade / reprojetar | Em `04-tecnologia.qmd`, os metadados dão rastreabilidade ao arquivo e a reprojeção é uma operação sobre as geometrias. |
| IA / inteligencia artificial generativa | inteligência artificial (IA) / inteligência artificial generativa | Nas fontes de figuras, siga as fórmulas abaixo. |
| API / GPS / CSV | interface de programação de aplicações (API) / sistema de posicionamento global (GPS) / valores separados por vírgulas (CSV) | Use *arquivo CSV* para o formato de intercâmbio. `04-tecnologia.qmd`, `05-sostenibilidad.qmd`. |
| Infraestructura(s) de Conocimiento Geoespacial (GKI) | infraestrutura(s) de conhecimento geoespacial (GKI) | Mantenha a sigla de *Geospatial Knowledge Infrastructure*. Preserve o nome inglês quando for o título do artigo citado. `05-sostenibilidad.qmd`. |
| protocolos de contexto para modelos de lenguaje (MCP) | protocolo de contexto para modelos de linguagem (MCP) | Nome da tecnologia citada e vinculada em `05-sostenibilidad.qmd`. Mantenha a sigla de *Model Context Protocol*. |
| Gemelos Digitales / BIM | gêmeos digitais / modelagem da informação da construção (BIM) | Conceitos comuns em minúsculas. `05-sostenibilidad.qmd`. |
| Marco Integrado de Información Geoespacial (IGIF / UN-IGIF) | Marco Integrado de Informação Geoespacial (IGIF / UN-IGIF) | Acrescente *das Nações Unidas* onde o original o faz e mantenha a forma da sigla usada em cada ocorrência. `02-gobernanza.qmd`, `05-sostenibilidad.qmd`. |
| Comité de Expertos de las Naciones Unidas en Gestión Global de la Información Geoespacial (UN-GGIM) | Comitê de Especialistas das Nações Unidas em Gestão Global da Informação Geoespacial (UN-GGIM) | `02-gobernanza.qmd`, nota 6. |
| vías estratégicas | vias estratégicas | Use **nove vias estratégicas** em prosa e preserve o numeral **9** no rótulo citado da figura. `05-sostenibilidad.qmd`, `fig-5-5`. |
| riesgo / amenaza | risco / ameaça | Na taxonomia, *ameaças meteorológicas, hídricas ou geológicas* são analisadas para mapear o risco. `03-gestion-operativa.qmd`. |
| cuenca de drenaje | bacia de drenagem | Camada usada no cruzamento de dados. `04-tecnologia.qmd`. |

## Governo e administração

| Español | Português (BR) | Notas |
| --- | --- | --- |
| municipio / comuna | município | Para a jurisdição, o território ou o ente municipal. Use *prefeitura* quando a ação ou o vínculo apontar especificamente para a administração executiva. `01-concepto-ide.qmd`, `04-tecnologia.qmd`, `05-sostenibilidad.qmd`. |
| Municipalidad de Pergamino / Municipalidad | Prefeitura de Pergamino / prefeitura | Instituição em que o autor trabalha. Em `_index.qmd`, a segunda menção também se refere à Prefeitura de Pergamino. |
| gobierno local / gobierno municipal / gobierno comunal | governo local / governo municipal / governo municipal | Preserve *governo local* no título e quando a referência for à esfera local de governo. |
| intendente / jefe comunal | prefeito / chefe do Executivo municipal | Ambos designam a liderança do governo local no exemplo. `02-gobernanza.qmd`. |
| Concejo Deliberante | Câmara Municipal | Na primeira menção, **Câmara Municipal (Concejo Deliberante)**. A tradução nomeia o Legislativo municipal argentino pela sua função. `05-sostenibilidad.qmd`. |
| Departamento Ejecutivo / Poder Ejecutivo / Poder Legislativo | Executivo municipal / Poder Executivo / Poder Legislativo | *Departamento Ejecutivo* designa o Executivo local como instituição. `01-concepto-ide.qmd`, `05-sostenibilidad.qmd`. |
| ordenanza / decreto / decreto reglamentario | lei municipal / decreto / decreto regulamentar | Na primeira menção, **lei municipal (ordenanza)**. É a norma legislativa aprovada pela Câmara no exemplo argentino. Traduza *sanción de una ordenanza en el Concejo* como *aprovação de uma lei municipal pela Câmara*. O decreto é ato do Executivo e pode regulamentar essa lei. `01-concepto-ide.qmd`, `02-gobernanza.qmd`, `05-sostenibilidad.qmd`. |
| bloque del Concejo Deliberante | bancada da Câmara Municipal | Agrupamento político do Legislativo. `05-sostenibilidad.qmd`. |
| secretaría / dependencia / área | secretaria municipal / unidade administrativa / área | *Secretaria* basta onde o âmbito estiver claro. *Dependencia* é uma unidade da estrutura. *Área* pode ser uma unidade ou equipe referida pela função. `02-gobernanza.qmd`, `03-gestion-operativa.qmd`. |
| departamento técnico / dirección / oficina | setor técnico / diretoria / setor | Use *departamento* se o original identificar uma unidade formal com esse nível. Para *oficina IDE*, siga a seção de papéis. `_index.qmd`, `01-concepto-ide.qmd`, `02-gobernanza.qmd`. |
| funcionario / funcionario de perfil técnico | integrante da administração / gestor de perfil técnico | Use *servidor* quando o foco for o trabalho técnico de rotina e *autoridade municipal* quando o foco for poder decisório. Preserve a distinção do original entre funcionários e agentes quando ambos aparecem. `introduccion.qmd`, `01-concepto-ide.qmd`, `03-gestion-operativa.qmd`. |
| agente municipal / personal municipal | servidor municipal / equipe municipal | *Servidor* cobre o pessoal municipal nos exemplos, sem especificar o regime de contratação. `03-gestion-operativa.qmd`, `04-tecnologia.qmd`. |
| decisor político / autoridad decisora | autoridade política com poder de decisão / autoridade responsável pela decisão | O primeiro inclui os eleitos a quem o livro se dirige. `introduccion.qmd`, `05-sostenibilidad.qmd`. |
| expediente / expediente analógico en papel | processo administrativo / processo administrativo em papel | Quando o foco for o conjunto de documentos físicos, use *autos do processo* ou *documentação do processo*, conforme o trecho. `03-gestion-operativa.qmd`, `04-tecnologia.qmd`. |
| trámite / trámite burocrático | procedimento administrativo / procedimento burocrático | Use *abrir um processo* para iniciar um trâmite formal, *formalidade burocrática* quando se tratar do mero cumprimento de uma exigência. `01-concepto-ide.qmd`, `03-gestion-operativa.qmd`. |
| ventanilla / silencio administrativo / prórroga | balcão de atendimento / silêncio administrativo / prorrogação de prazo | A prorrogação diz respeito ao prazo legal de resposta. `01-concepto-ide.qmd`. |
| vía formal / nota | por via formal / ofício | Na nota 14 de `04-tecnologia.qmd`, *nota* é uma comunicação administrativa assinada, em papel ou digital. |
| gestión / cambio de gestión / gestión entrante | gestão / mudança de governo / nova gestão | Use *gestão* para administrar processos ou governar e *mandato* para o período no cargo. *Otras gestiones* na escolha do modelo são *outras gestões municipais*. `introduccion.qmd`, `02-gobernanza.qmd`, `05-sostenibilidad.qmd`. |
| gestión operativa / gestión municipal | gestão operacional / gestão municipal | Use *administração municipal* quando o sujeito for a organização. `03-gestion-operativa.qmd`. |
| gobierno de turno | governo da vez | Use no argumento de continuidade entre gestões. `01-concepto-ide.qmd`, `05-sostenibilidad.qmd`. |
| política pública / política de Estado | política pública / política de Estado | A segunda deve atravessar mandatos. Preserve *Estado* com maiúscula e o caráter municipal da política. `01-concepto-ide.qmd`, `04-tecnologia.qmd`, `05-sostenibilidad.qmd`. |
| decisión política / respaldo político / respaldo gerencial | decisão política / apoio político / apoio da direção | Preserve *decisão política* como fórmula do autor. *Respaldo* indica apoio para sustentar o trabalho. `introduccion.qmd`, `02-gobernanza.qmd`, `palabras-finales.qmd`. |
| institucionalidad / arquitectura institucional | estrutura institucional / estrutura institucional | Abrange as regras e a organização que dão sustentação à IDE. `introduccion.qmd`, `02-gobernanza.qmd`. |
| articulación institucional / convenio de adhesión | articulação institucional / convênio de adesão | Convênio para participar da plataforma hospedada pela província. `04-tecnologia.qmd`, `05-sostenibilidad.qmd`. |
| transversal / interdepartamental | transversal / entre áreas | Use *transversal* para temas ou recursos que atravessam a administração. Em trabalho e fluxos, diga *entre áreas* ou *entre secretarias* segundo o trecho. `01-concepto-ide.qmd`, `03-gestion-operativa.qmd`. |
| top-down / bottom-up | top-down / bottom-up | Preserve o itálico do original. Os rótulos em `02-gobernanza.qmd` são **Por impulso político (top-down)** e **Por iniciativa técnico-administrativa (bottom-up)**. |
| modelo centralizado / descentralizado / federado | modelo centralizado / descentralizado / federado | Preserve a combinação *modelo descentralizado e federado* onde o autor a emprega. `02-gobernanza.qmd`. |
| toma de decisiones / decisiones basadas en datos | tomada de decisão / decisões baseadas em dados | Use *tomar decisões* em prosa quando o verbo deixar clara a ação. |
| capacitación / capacitación continua | capacitação / capacitação contínua | Desenvolver capacidade técnica da equipe ao longo do tempo. `01-concepto-ide.qmd`, `03-gestion-operativa.qmd`. |
| jornadas / asistencia a jornadas | encontros / participação em encontros | Use *oficinas* quando a atividade for explicitamente de capacitação prática. `01-concepto-ide.qmd`, `03-gestion-operativa.qmd`, `05-sostenibilidad.qmd`. |
| rendición de cuentas | prestação de contas | Dever de prestar contas à sociedade no exemplo. `03-gestion-operativa.qmd`. |
| Obras Públicas / Obras Privadas | Obras Públicas / Obras Particulares | Maiúsculas para o nome da área. Em prosa genérica, use *obras públicas* ou *obras particulares*. `02-gobernanza.qmd`, `04-tecnologia.qmd`, `fig-4-4`. |
| servicios públicos / redes de servicios públicos | serviços públicos / redes de serviços públicos | As redes incluem água, esgoto, eletricidade e gás. A categoria maior inclui também transporte e coleta de resíduos. `03-gestion-operativa.qmd`, `05-sostenibilidad.qmd`. |
| concesionaria de servicios públicos | concessionária de serviços públicos | `05-sostenibilidad.qmd`. |
| atención al vecino / vecinos | atendimento à população / moradores | Use *moradores* para quem vive no município. `05-sostenibilidad.qmd`, `fig-4-4`. |
| hacienda / rentas | finanças municipais / arrecadação | Use *Fazenda* para a unidade e *arrecadação* para a função de obter receitas tributárias. `03-gestion-operativa.qmd`, `fig-2-1`, `fig-4-4`. |
| Planeamiento urbano y servicios públicos | Planejamento urbano e serviços públicos | Eixo temático fixo em `03-gestion-operativa.qmd`. |
| Salud y desarrollo social | Saúde e desenvolvimento social | Eixo temático fixo em `03-gestion-operativa.qmd`. |
| Educación y cultura | Educação e cultura | Eixo temático fixo em `03-gestion-operativa.qmd`. |
| Seguridad y gestión del riesgo | Segurança e gestão de riscos | Eixo temático fixo em `03-gestion-operativa.qmd`. |
| Producción y hacienda | Produção e finanças municipais | Eixo temático fixo em `03-gestion-operativa.qmd`. |
| Geografía y ambiente | Geografia e meio ambiente | Eixo temático fixo em `03-gestion-operativa.qmd`. |
| Movilidad y transporte | Mobilidade e transporte | Eixo temático fixo em `03-gestion-operativa.qmd`. |
| Población y demografía | População e demografia | Eixo temático fixo em `03-gestion-operativa.qmd`. |

## Instituições, leis e termos locais da Argentina

| Español | Português (BR) | Notas |
| --- | --- | --- |
| IDERA | Infraestrutura de Dados Espaciais da República Argentina (IDERA) | Traduza o nome e mantenha IDERA. A INDE é referência brasileira para a terminologia da equipe. No livro, cite IDERA. `01-concepto-ide.qmd`, `02-gobernanza.qmd`. [Portal da INDE](https://inde.gov.br/). |
| IDEBA | Infraestrutura de Dados Espaciais da Província de Buenos Aires (IDEBA) | Traduza o nome e mantenha a sigla. Preserve a distinção entre a província e a cidade autônoma. `03-gestion-operativa.qmd`, `04-tecnologia.qmd`. |
| IDECOR | Infraestrutura de Dados Espaciais da Província de Córdoba (IDECOR) | Traduza o nome e mantenha a sigla. O nome do portal *Mapas Córdoba* fica em espanhol. `04-tecnologia.qmd`. |
| IDE Pergamino | IDE Pergamino | Preserve o nome da plataforma, inclusive no link. Para descrever a iniciativa, use *IDE de Pergamino*. `_index.qmd`. |
| IGN / IGN Argentina | Instituto Geográfico Nacional da Argentina (IGN) | Traduza o nome e mantenha IGN. Mantenha **Argenmap**, nome do mapa-base. IBGE cabe apenas como referência interna para a equipe. `04-tecnologia.qmd`. |
| INDEC | Instituto Nacional de Estatística e Censos da Argentina (INDEC) | Traduza o nome e mantenha INDEC. IBGE pode orientar a escolha do vocabulário censitário. Atribua os censos citados ao INDEC. `03-gestion-operativa.qmd`, `04-tecnologia.qmd`. |
| INTA | Instituto Nacional de Tecnologia Agropecuária da Argentina (INTA) | Traduza o nome e mantenha INTA. `04-tecnologia.qmd`, `fig-4-10`. |
| POSGAR 2007 | POSGAR 2007 | Preserve o identificador. Na primeira menção, acrescente *referencial geodésico oficial da Argentina*. SIRGAS 2000 serve como analogia interna para a equipe. `04-tecnologia.qmd`. [IGN sobre o POSGAR 2007](https://www.ign.gob.ar/NuestrasActividades/Geodesia/Posgar/faq). |
| Ley N.° 25.326 de Protección de Datos Personales | Lei argentina nº 25.326, de Proteção de Dados Pessoais | Traduza a designação e preserve o número. A LGPD é referência de vocabulário brasileiro para a equipe. Mantenha a lei argentina no texto e preserve o alcance que o autor lhe atribui. `04-tecnologia.qmd`. |
| Ley N.° 17.622 (Secreto Estadístico) | Lei argentina nº 17.622 (sigilo estatístico) | Preserve o identificador e traduza o parêntese como descrição. `04-tecnologia.qmd`. |
| Documento Nacional de Identidad (DNI) / DNI del titular | documento nacional de identidade argentino (DNI) / número do DNI do titular | A sigla é argentina. No registro de débitos, a associação é com o número. `04-tecnologia.qmd`. |
| Impuesto Inmobiliario / tasas | imposto sobre imóveis / taxas municipais | Em pedidos de cópias, basta *taxas*. Preserve o tributo argentino. `01-concepto-ide.qmd`, `04-tecnologia.qmd`. |
| cordón cuneta | meio-fio e sarjeta | Traduz o conjunto de borda e drenagem da via no plano de pavimentação. `01-concepto-ide.qmd`. |
| cloacas / red cloacal | esgoto / rede de esgoto | Para a prestação do serviço, use *serviço de esgotamento sanitário*. `01-concepto-ide.qmd`, `05-sostenibilidad.qmd`. |
| desagües pluviales / pluviales | drenagem pluvial | Use *rede de drenagem pluvial* quando se tratar da infraestrutura mapeada. `01-concepto-ide.qmd`, `03-gestion-operativa.qmd`. |
| Servicios Sanitarios / Obras Sanitarias / Redes de Saneamiento Sanitarios | Serviços de Saneamento / Obras de Saneamento / Redes de Saneamento | Traduza as denominações locais. Aqui são as áreas que cuidam das redes de água e esgoto. Na taxonomia de saúde, *infraestructura sanitaria* é *infraestrutura de saúde*. `01-concepto-ide.qmd`, nota 7, e `03-gestion-operativa.qmd`. |
| catastro / Catastro | cadastro territorial / setor de Cadastro | O primeiro é o cadastro de imóveis e parcelas, o segundo é a unidade responsável. Use *Cadastro* isolado quando o contexto institucional estiver claro. `02-gobernanza.qmd`, `03-gestion-operativa.qmd`, `04-tecnologia.qmd`. |
| mensura | levantamento cadastral | Medição de imóveis cujos resultados são apresentados ou registrados. `02-gobernanza.qmd`, `05-sostenibilidad.qmd`. |
| parcela / parcelamiento | parcela / parcelamento do solo | *Parcela* é a unidade cadastral. *Parcelamento* descreve a divisão do solo. `03-gestion-operativa.qmd`. |
| parcelario (catastral) / parcelario base | malha de parcelas cadastrais / malha cadastral de base | Use *malha cadastral* em contexto inequívoco e *planta cadastral* para o desenho em DXF. `02-gobernanza.qmd`, `03-gestion-operativa.qmd`, `04-tecnologia.qmd`. |
| nomenclatura catastral | código de identificação cadastral | Chave que liga registros à geometria da parcela. `04-tecnologia.qmd`. |
| radio censal | setor censitário argentino | Na primeira menção de cada capítulo, acrescente *(radio censal)*. Depois use *setor censitário* no contexto argentino. A expressão brasileira pode traduzir a unidade por analogia funcional. Mantenha o INDEC como referência, inclusive em `tbl-3-1`. `03-gestion-operativa.qmd`, `04-tecnologia.qmd`. [Unidades geoestatísticas do INDEC](https://redatam.indec.gob.ar/redarg/CENSOS/CPV2022/Docs/Redatam_unidades_geoestad%C3%ADsticas.pdf#page=5). |
| fracción censal | fração censitária | Na primeira menção, **fração censitária (fracción censal)**. É a unidade argentina que reúne setores censitários. Preserve os dois níveis no exemplo da agregação. `04-tecnologia.qmd`. [Unidades geoestatísticas do INDEC](https://redatam.indec.gob.ar/redarg/CENSOS/CPV2022/Docs/Redatam_unidades_geoestad%C3%ADsticas.pdf#page=5). |
| manzana | quadra | Use diretamente o termo brasileiro no contexto urbano. *Dados agregados por quadra* no exemplo. `04-tecnologia.qmd`, `fig-4-11`. |
| unidad geoestadística / división censal | unidade geoestatística / divisão censitária | Use as formas plurais nos rótulos correspondentes de `tbl-3-1`. `03-gestion-operativa.qmd`. |
| padrones tributarios / registros dominiales / transferencias dominiales | cadastros tributários / registros de titularidade de imóveis / transferências de propriedade | *Dominial* se refere à propriedade. Preserve a distinção entre titularidade e cadastro fiscal. `04-tecnologia.qmd`, `05-sostenibilidad.qmd`. |
| agrimensor / agrimensura | agrimensor / agrimensura | Use diretamente os termos brasileiros, sem atribuir a esses profissionais uma credencial brasileira. `03-gestion-operativa.qmd`, `04-tecnologia.qmd`, `05-sostenibilidad.qmd`. |
| escribano | tabelião | Na primeira menção, **tabelião (escribano)**. A tradução designa a pessoa que atua nos atos de transferência imobiliária. *Cartório* é referência interna para a equipe e designa um estabelecimento. `05-sostenibilidad.qmd`. |
| colegios profesionales | entidades de classe | No convênio, são as entidades profissionais de agrimensores, arquitetos e tabeliães. Use o termo neutro para manter o contexto argentino. `05-sostenibilidad.qmd`. |
| Técnico Maestro Mayor de Obras | técnico em edificações (Maestro Mayor de Obras) | Glosa funcional da formação argentina. Preserve o nome da habilitação na apresentação do autor. `_index.qmd`. |
| Director de Sistemas de Información Georreferenciada | diretor de Sistemas de Informações Georreferenciadas | Traduza o cargo na apresentação. `_index.qmd`. |
| Instituto 122 de Pergamino | Instituto 122 de Pergamino | Preserve o nome. `_index.qmd`. |
| Ciudad Autónoma de Buenos Aires / Conurbano Bonaerense | Cidade Autônoma de Buenos Aires / entorno metropolitano de Buenos Aires | A primeira é a cidade autônoma. O segundo é o conjunto de municípios urbanizados no seu entorno, dentro da província de Buenos Aires. `04-tecnologia.qmd`, `fig-4-17`. |
| Geoinquietos / Geoinquietos de Argentina | Geoinquietos / Geoinquietos de Argentina | Preserve os nomes e links. Use *comunidade da área geoespacial* se a primeira menção em um capítulo precisar de uma identificação curta. `_index.qmd`, `03-gestion-operativa.qmd`. |
| QGIS Argentina / OpenStreetMap Argentina | QGIS Argentina / OpenStreetMap Argentina | Preserve os nomes das comunidades. `_index.qmd`. |
| Cafecito / invitándome un café | Cafecito / me pagando um café | Preserve o nome, o cabeçalho e o link do serviço. Em frase corrida, *Se você gosta do que escrevo, pode me apoiar me pagando um café*. `_index.qmd`. |
| arbolado urbano / material de calzada | arborização urbana / tipo de revestimento da via | Para equipamentos e redes mapeados na taxonomia. `03-gestion-operativa.qmd`, `04-tecnologia.qmd`, `05-sostenibilidad.qmd`. |
| alumbrado público / luminaria | iluminação pública / luminária | No catálogo, **Iluminação pública / luminárias**. Para *altura del poste*, use *altura do poste*. `03-gestion-operativa.qmd`, `fig-4-23`. |
| Operativo / En mantenimiento / Fuera de servicio / Apagada | Em funcionamento / Em manutenção / Fora de serviço / Apagada | Use estes rótulos na coluna de domínio e nas menções em prosa. *Apagada* e *Fora de serviço* são valores do mesmo atributo. `03-gestion-operativa.qmd`, `tbl-3-2`. |
| Sodio / Haluro metálico / Mercurio | Sódio / Haleto metálico / Mercúrio | Rótulos dos tipos de lâmpada em `03-gestion-operativa.qmd`, `tbl-3-2`. |

## Papéis definidos no livro

| Español | Português (BR) | Notas |
| --- | --- | --- |
| Coordinador/Administrador IDE | coordenador/administrador da IDE | Um único papel na lista formal, responsável por padrões, plataforma e articulação entre secretarias. `03-gestion-operativa.qmd`, `fig-3-1`. |
| Coordinador de la IDE / Coordinador IDE | coordenador da IDE | Forma curta. Também responde pelo catálogo de objetos e pelo controle de qualidade. `03-gestion-operativa.qmd`. |
| nodos editores | nós editores | Equipes ou técnicos das secretarias que inserem e atualizam na origem os dados que produzem. `03-gestion-operativa.qmd`, `fig-3-1`. |
| usuarios de consulta interna | usuários internos de consulta | Pessoal municipal que consulta as informações para tomar decisões no dia a dia. `03-gestion-operativa.qmd`, `fig-3-1`. |
| referente de comunicación | ponto de contato | Pessoa designada em cada área para a comunicação com a IDE. `03-gestion-operativa.qmd`. |
| productor de datos / proveedor de datos / proveedor de servicios | produtor de dados / provedor de dados / provedor de serviços | O produtor gera o dado. O provedor pode apenas fornecê-lo ou oferecer um serviço. `01-concepto-ide.qmd`, `03-gestion-operativa.qmd`. |
| oficina IDE / oficina de coordinación IDE | setor da IDE / setor de coordenação da IDE | São a unidade e sua equipe. *Coordenador da IDE* é a pessoa. `02-gobernanza.qmd`, `04-tecnologia.qmd`. |
| administrador del sistema / administrador de sistemas informáticos / sysadmin | administrador de sistemas | Papel técnico que mantém a infraestrutura. Distinto da coordenação quando o original nomeia os dois papéis. `02-gobernanza.qmd`, `03-gestion-operativa.qmd`, `04-tecnologia.qmd`. |
| ciudadanía / usuarios externos | população / usuários externos | Entre os usuários externos estão profissionais, instituições científicas e a população em geral. `03-gestion-operativa.qmd`. |

## Expressões, metáforas e fórmulas do autor

| Español | Português (BR) | Notas |
| --- | --- | --- |
| oscurantismo del dato | obscurantismo dos dados | Expressão do autor para a retenção deliberada de dados. Use no título, na prosa e na legenda. `01-concepto-ide.qmd`. |
| falsas excusas | pretextos | Justificativas de segurança invocadas para reter dados. `01-concepto-ide.qmd`. |
| bajada de línea | ordem de cima | Diretiva obrigatória das autoridades municipais. Preserve a expressão coloquial destacada pelo autor. `01-concepto-ide.qmd`. |
| acuerdos transversales | acordos entre áreas | Use também na menção aos acordos da gestão municipal. `01-concepto-ide.qmd`, `02-gobernanza.qmd`, `fig-1-6`. |
| cascarón vacío | casca vazia | Plataforma aparentemente pronta, sem dados úteis e atualizados. `02-gobernanza.qmd`, `04-tecnologia.qmd`. |
| llave en mano | pronto para usar | Pacote tecnológico adquirido pronto para operação. `02-gobernanza.qmd`. |
| fierros | máquinas | Forma coloquial para o hardware, preservada entre aspas em `introduccion.qmd`. |
| reinventar la rueda / inventar la rueda | reinventar a roda | Use a mesma expressão nas duas formas do espanhol. |
| parálisis por el análisis | paralisia por análise | Aperfeiçoar o catálogo a ponto de atrasar a publicação. `03-gestion-operativa.qmd`. |
| feudos de datos / feudos de información | feudos de dados | Use nas duas variantes da metáfora. `01-concepto-ide.qmd`, `02-gobernanza.qmd`, `04-tecnologia.qmd`. |
| feudalismo de la información | feudalismo da informação | Conceito citado de Drahos e Braithwaite. Preserve o inglês *information feudalism* onde consta no original. `01-concepto-ide.qmd`, nota 6. |
| silos / silos organizacionales | silos / silos organizacionais | Preserve a imagem e o qualificativo nas ocorrências correspondentes. `01-concepto-ide.qmd`. |
| portadores de carpetas | entregadores de papelada | Cidadãos ou servidores incumbidos de levar os documentos de balcão em balcão. `01-concepto-ide.qmd`. |
| laberinto procedimental | labirinto burocrático | Exigências excessivas de procedimento para acessar dados. `01-concepto-ide.qmd`. |
| cultura de la información espacial | cultura da informação espacial | Cultura de uso e compartilhamento de informação espacial na administração. `_index.qmd`, `01-concepto-ide.qmd`, `02-gobernanza.qmd`. |
| esqueleto geográfico | esqueleto geográfico | Malha cadastral e malha viária que sustentam as outras camadas. `03-gestion-operativa.qmd`. |
| aliadas estratégicas | aliadas estratégicas | Áreas dispostas a começar, com capacidade técnica para estruturar seus dados. `03-gestion-operativa.qmd`. |
| victorias tempranas | primeiras vitórias | Ganhos práticos que dão credibilidade à etapa inicial. `03-gestion-operativa.qmd`. |
| obra de esquive | obra para contornar as redes existentes | A obra é projetada para evitar interferências de redes subterrâneas. `01-concepto-ide.qmd`. |
| capacitación en cascada | capacitação em cascata | O primeiro grupo capacitado repassa o que aprendeu a outros servidores. `03-gestion-operativa.qmd`. |
| publicar o perecer | publicar ou perecer | Preserve a máxima e a expressão inglesa *Publish or perish* na nota em que é citada. `05-sostenibilidad.qmd`. |
| Lo que no se muestra, no existe | O que não se mostra não existe | Use esta redação no título e na máxima repetida em prosa. `05-sostenibilidad.qmd`. |
| el dato del dato / datos acerca de los datos | dados sobre dados | Use na explicação e no título de metadados. `04-tecnologia.qmd`. |
| cédula de identidad del dato | documento de identidade do dado | Metáfora para autoria e condições de uso registradas nos metadados. `04-tecnologia.qmd`. |
| pasaporte del dato / pasaporte técnico | passaporte do dado / passaporte técnico | Preserve a imagem da documentação que acompanha o arquivo. `04-tecnologia.qmd`. |
| Nobleza obliga | É justo reconhecer que | Integre à frase que apresenta a contrapartida da hospedagem por terceiros. `04-tecnologia.qmd`. |
| mundo geo / mundillo geo / comunidad geo | mundo geo / meio geo / comunidade geo | Preserve o tom informal e as aspas onde o autor destaca “geo”. `_index.qmd`, `01-concepto-ide.qmd`, `04-tecnologia.qmd`. |
| hoja de ruta | roteiro | Use desde o subtítulo e na retomada em `palabras-finales.qmd`. |
| soberanía territorial / soberanía tecnológica | soberania territorial / soberania tecnológica | A primeira abrange a capacidade de gerir o próprio território com dados. A segunda diz respeito ao controle de dados, software e infraestrutura. `_index.qmd`, `04-tecnologia.qmd`. |
| transferencia tecnológica / saber hacer / know-how | transferência de tecnologia / saber fazer / know-how | Preserve *saber fazer* como glosa para *know-how*. O texto distingue a transferência da capacidade prática resultante. `04-tecnologia.qmd`. |
| mecanismos de «ida y vuelta» de información | mecanismos de troca de informações de “mão dupla” | Uma área disponibiliza seus dados e recebe camadas processadas por outras. `03-gestion-operativa.qmd`. |
| Peor que no tener un dato es tener un mal dato | Pior do que não ter dado é ter dado ruim | Use como máxima citada. `03-gestion-operativa.qmd`. |
| de la intuición a la evidencia | da intuição à evidência | Preserve a passagem de percepções para evidências. `01-concepto-ide.qmd`. |
| Pirámide Cognitiva de Gestión del Conocimiento | pirâmide cognitiva da gestão do conhecimento | Rótulo da figura que apresenta dados, informação, conhecimento e sabedoria. `05-sostenibilidad.qmd`, `fig-5-4`. |
| fuente única de verdad territorial | fonte única da verdade sobre o território | Metáfora para o papel do banco de dados geográficos central. `04-tecnologia.qmd`. |
| a rajatabla / ensayo y error | à risca / tentativa e erro | Fórmulas do encerramento em `palabras-finales.qmd`. |
| constancia, capacitación y decisión política | constância, capacitação e decisão política | Preserve a ordem dos três fatores em `introduccion.qmd`. |

## Falsos cognatos e armadilhas de contexto

| Español | Português (BR) | Notas |
| --- | --- | --- |
| relevamiento / levantamiento / relevar | levantamento / levantamento / levantar | Para saber que dados já existem, use *inventário dos dados existentes*. Em campo, use *coleta de dados em campo* para a atividade e *levantamento de campo* para o trabalho concluído. Em *relevar censos*, use *coletar dados censitários*. `01-concepto-ide.qmd`, `03-gestion-operativa.qmd`, `04-tecnologia.qmd`, `05-sostenibilidad.qmd`. |
| oficina | setor | Em *oficina del catastro municipal*, use *setor municipal de Cadastro*. Para *jornadas* práticas, *oficina* em português designa a atividade de formação. `02-gobernanza.qmd`, `03-gestion-operativa.qmd`. |
| apellido / nombre y apellido | sobrenome / nome e sobrenome | Ficha de assistência social em `04-tecnologia.qmd`. |
| a largo plazo / a lo largo de | a longo prazo / ao longo de | *Largo* denota extensão no tempo. `01-concepto-ide.qmd`, `02-gobernanza.qmd`, `04-tecnologia.qmd`. |
| todavía / aún | ainda | *Todavía no reemplaza* é *ainda não substitui*. `04-tecnologia.qmd`, `05-sostenibilidad.qmd`. |
| embarcarse en | se lançar a | Na redação de um catálogo, use *se lançar à elaboração*. Na instalação de software, use *se lançar à instalação*. `03-gestion-operativa.qmd`, `04-tecnologia.qmd`. |
| cuadros técnicos y administrativos | equipes técnicas e administrativas | Trata do pessoal a capacitar. Para o rótulo de tabela *Cuadro*, veja as fórmulas de publicação. `03-gestion-operativa.qmd`. |
| planilla de cálculo / planilla en papel / planilla de recolección | planilha eletrônica / formulário em papel / planilha de coleta | Na legenda de ODK Central é uma planilha de dados coletados. Na coleta manual em campo, é formulário. `04-tecnologia.qmd`. |
| ordenamiento territorial / planeamiento urbano / gestión del suelo | ordenamento territorial / planejamento urbano / gestão do uso do solo | *Ordenamento territorial* é o termo técnico brasileiro para a organização dos usos do território. *Planejamento urbano* é mais específico. `01-concepto-ide.qmd`, `02-gobernanza.qmd`, `03-gestion-operativa.qmd`. |
| desarrollo / desarrollos informáticos | desenvolvimento / soluções de software | Use *desenvolvimento* para o processo ou para desenvolvimento econômico/social. Para produto já criado, nomeie a *solução* ou o *sistema*. *Desarrollo de turno* é *a aplicação da vez*. `03-gestion-operativa.qmd`, `04-tecnologia.qmd`. |
| éxito / Éxitos | sucesso / Boa sorte | A despedida formula um voto ao leitor. Preserve também o incentivo expresso no restante da frase. `introduccion.qmd`, `palabras-finales.qmd`. |
| en gabinete / cambio de gabinete | no escritório / mudança na equipe de governo | *En gabinete* se opõe à coleta em campo. *Cambio de gabinete* é mudança de comando ou de equipe. `01-concepto-ide.qmd`, `04-tecnologia.qmd`, `05-sostenibilidad.qmd`. |
| en terreno | em campo | Coleta ou edição no local. `04-tecnologia.qmd`. |
| asistir a / asistencia técnica / asistencia social | participar de / assistência técnica / assistência social | Para eventos e fóruns, use *participar de*. Nas outras ocorrências, trata-se de apoio técnico ou de serviços de assistência. `introduccion.qmd`, `03-gestion-operativa.qmd`, `04-tecnologia.qmd`. |
| capital humano / recurso humano / perfiles técnicos | pessoal / equipe / profissionais de perfil técnico | Use *capital humano* só onde o autor enfatiza as competências como recurso. *Disponibilidad del recurso humano* é *disponibilidade de pessoal*. `01-concepto-ide.qmd`, `02-gobernanza.qmd`, `04-tecnologia.qmd`. |
| capturar / digitalizar / carga / tipeo | capturar / digitalizar / inserção / digitação | Na coleta, *digitalizar* pode significar *digitar* dados de papel. *Carga de luminarias* trata do registro de luminárias na base. `04-tecnologia.qmd`. |
| puntual | específico / pontual | *Necesidad puntual* é *necessidade específica*. *Capas puntuales* são *camadas de pontos* e *mapas epidemiológicos puntuales*, *mapas epidemiológicos com dados pontuais*. Na figura da coleta de luminárias, significa *de cada luminária*. `04-tecnologia.qmd`, `fig-4-23`. |
| arteria / código de arteria | via / código da via | Identificação viária em banco de dados e nas fichas de luminárias. `01-concepto-ide.qmd`, `03-gestion-operativa.qmd`, `04-tecnologia.qmd`. |
| equipamiento / equipamiento comunitario / equipamiento informático | equipamentos / equipamentos comunitários / equipamentos de informática | Em urbanismo e saúde, *equipamentos* são instalações que prestam serviços. No código de objetos `tbl-3-1`, use **EQUIPAMENTOS**. `01-concepto-ide.qmd`, `03-gestion-operativa.qmd`, `04-tecnologia.qmd`, `05-sostenibilidad.qmd`. |
| infraestructura sanitaria / servicios sanitarios | infraestrutura de saúde / serviços de saneamento | A primeira aparece junto de hospitais e farmácias. Os segundos aparecem nas redes de água e esgoto. `03-gestion-operativa.qmd`, `01-concepto-ide.qmd`. |
| contención comunitaria / áreas programáticas de cobertura sanitaria | apoio comunitário / áreas de cobertura dos programas de saúde | São serviços de apoio e áreas atendidas por programas. `03-gestion-operativa.qmd`. |
| tendido / traza | traçado da rede / traçado | *Tendido* pode designar a própria rede em *tendido eléctrico*. Na descrição espacial, use *traçado* e preserve a distinção entre localização e material. `01-concepto-ide.qmd`, `04-tecnologia.qmd`. |
| densidad habitacional frentista | densidade de moradias ao longo da via | Densidade das moradias de frente para a via no exemplo da pavimentação. `01-concepto-ide.qmd`. |
| pérdida de agua | vazamento de água | Na caricatura do reparo na rede. `01-concepto-ide.qmd`, `fig-1-5`. |
| reclamos urbanos / comercios habilitados | reclamações sobre serviços urbanos / estabelecimentos licenciados | Exemplos de aplicações isoladas. `04-tecnologia.qmd`. |
| particulares / sistemas estancos | particulares / sistemas isolados | Em obras, *particulares* descreve a iniciativa privada. Para sistemas informáticos, *estanco* caracteriza o isolamento dos dados. `04-tecnologia.qmd`. |
| concurrencia | trabalho simultâneo | Em *concurrencia entre secretarías*, descreve o uso simultâneo da infraestrutura pelas secretarias. `04-tecnologia.qmd`. |
| programador de turno | programador da vez | O programador disponível na ocasião, no exemplo de software feito sob medida. Para o governo, veja a entrada própria. `04-tecnologia.qmd`. |
| profesorados / instituciones secundarias | instituições de formação de professores / escolas de ensino médio | Na parceria educacional, *profesorados* designa os centros de formação docente. `05-sostenibilidad.qmd`. |
| gacetillas | comunicados à imprensa | Materiais de divulgação institucional. `05-sostenibilidad.qmd`. |
| sustentabilidad / sostenibilidad | sustentabilidade | Use um termo nas duas grafias do original, inclusive nos títulos. `02-gobernanza.qmd`, `04-tecnologia.qmd`, `05-sostenibilidad.qmd`. |
| cláusulas de reserva / exenciones de responsabilidad | cláusulas de sigilo / isenções de responsabilidade | As primeiras limitam o acesso à informação, as segundas tratam da responsabilidade no licenciamento. `01-concepto-ide.qmd`, `04-tecnologia.qmd`. |
| patrimonio geográfico / patrimonio de datos abiertos | patrimônio de dados geográficos / patrimônio de dados abertos | Conjunto de dados com valor coletivo nos exemplos de licenciamento e de colaboração com OSM. `04-tecnologia.qmd`. |
| tildes y eñes | acentos e letras ñ | Exemplo sobre codificação de caracteres. Preserve a referência ao exemplo espanhol. `04-tecnologia.qmd`, nota 9. |

## Fórmulas de publicação

| Español | Português (BR) | Notas |
| --- | --- | --- |
| Fuente: elaboración propia. | Fonte: elaboração própria. | Crédito ao autor da obra. |
| Fuente: elaboración propia con asistencia de inteligencia artificial generativa (OpenIA). | Fonte: elaboração própria com o auxílio de inteligência artificial generativa (OpenAI). | Corrija *OpenIA*. Use o mesmo texto com *(Google)* ou *(Google e OpenAI)* onde for o crédito do original. |
| Fuente: Imagen generada con IA (Google). | Fonte: imagem gerada por IA (Google). | A imagem é gerada por IA neste crédito. A fórmula anterior indica elaboração pelo autor com auxílio de IA. `04-tecnologia.qmd`. |
| Fuente: elaboración propia a partir de X. | Fonte: elaboração própria com base em X. | Preserve as fontes, as datas, os links e os créditos de adaptação complementares. `01-concepto-ide.qmd`. |
| Fuente: elaboración propia con íconos de X. | Fonte: elaboração própria com ícones de X. | Preserve o link do crédito. `03-gestion-operativa.qmd`. |
| Fuente: edición propia con íconos obtenidos de X. | Fonte: edição própria com ícones obtidos de X. | `04-tecnologia.qmd`, `fig-4-13`. |
| Fuente: captura de pantalla de X. / Fuente: Capturas de pantalla de X. | Fonte: captura de tela de X. / Fonte: capturas de tela de X. | Mantenha o singular ou o plural do original e o nome da fonte com seu link. |
| Fuente: Página web de X. | Fonte: site de X. | Preserve o link do nome. `04-tecnologia.qmd`, `fig-4-8`. |
| Fuente: Logo oficial del proyecto. | Fonte: logotipo oficial do projeto. | `04-tecnologia.qmd`, `fig-4-15`. |
| Fuente: traducción propia a partir de X con asistencia de inteligencia artificial generativa (OpenIA). | Fonte: tradução do autor com base em X, com o auxílio de inteligência artificial generativa (OpenAI). | Crédito pela tradução que o autor fez para a figura original, mantido o link para X. `05-sostenibilidad.qmd`, `fig-5-5`. |
| Imágenes de SVGRepo / SVG Repo | Imagens do SVG Repo | Padronize a grafia visível e preserve o destino de cada link. Use *ícones* quando o espanhol disser *íconos*. |
| Véase X / Ver X | Veja X | Fórmula das notas. Preserve a sintaxe do link, da citação ou da referência cruzada e a pontuação da frase. |
| Izq. / Cen. / Der. | À esquerda / Ao centro / À direita | Na legenda, use `À esquerda:`, `Ao centro:` e `À direita:`, na ordem dos painéis. `04-tecnologia.qmd`. |
| Cuadro | Tabela | Rótulo de tabela na edição pt-BR. O Quarto gera o rótulo das referências cruzadas. Preserve `{#tbl-...}` e traduza o texto da legenda. |
| Acceso Público / Uso Interno Municipal / Confidencial/Restringido | Acesso público / Uso interno municipal / Confidencial/restrito | Rótulos fixos de acesso nas fichas de metadados. A barra de *Confidencial/restrito* faz parte do rótulo. `04-tecnologia.qmd`. |
| Acceso Restringido | Acesso restrito | Forma avulsa usada na figura, distinta do rótulo combinado. `04-tecnologia.qmd`, `fig-4-11`. |
| Atribución / CompartirIgual / No Comercial / Sin Derivadas | Atribuição / CompartilhaIgual / NãoComercial / SemDerivações | Nomes das condições das licenças Creative Commons. Preserve os códigos `CC BY 4.0`, `CC BY-SA`, `NC` e `ND`. `04-tecnologia.qmd`. [Terminologia da Creative Commons](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.pt-br). |

## Termos acrescentados durante a tradução

Os três tradutores propuseram estes termos durante a tradução. Use-os em todos os capítulos.

| Español | Português (BR) | Onde |
| --- | --- | --- |
| procedimientos de trabajo | procedimentos de trabalho | `_index.qmd`, resumo; `01-concepto-ide.qmd`, O que é uma IDE? |
| procesos de trabajo | rotinas de trabalho | `introduccion.qmd`, perguntas dos municípios |
| dinámica demográfica | dinâmica demográfica | `_index.qmd`, resumo |
| en línea / virtual (evento) | online; pela internet quando se trata de acesso | `introduccion.qmd`, perguntas dos municípios; `01-concepto-ide.qmd`, O que é uma IDE?; `02-gobernanza.qmd`, Sustentabilidade, aprendizado e evolução do modelo |
| portal de datos espaciales / mapa web | portal de dados espaciais / mapa web | `01-concepto-ide.qmd`, O que é uma IDE? |
| casos de uso | casos de uso | `01-concepto-ide.qmd`, O que é uma IDE? |
| flujos de información / flujo de datos | fluxos de informação / fluxo de dados | `01-concepto-ide.qmd`, O que é uma IDE?; `02-gobernanza.qmd`, A decisão de se organizar |
| flujos de trabajo | fluxos de trabalho | `01-concepto-ide.qmd`, O caminho para a abertura, o consenso e a decisão política; `02-gobernanza.qmd`, Modelos de organização |
| activo transversal / activo compartido | ativo transversal / ativo compartilhado | `01-concepto-ide.qmd`, O que é uma IDE? e O desafio da governança local |
| comunidades de práctica | comunidades de prática | `01-concepto-ide.qmd`, Os quatro pilares de uma IDE |
| apertura del dato / apertura de la información pública | abertura dos dados / abrir a informação pública | `01-concepto-ide.qmd`, O “obscurantismo dos dados”; `02-gobernanza.qmd`, Como escolher um modelo |
| asimetría de información / retención deliberada del dato | assimetria de informação / retenção deliberada dos dados | `01-concepto-ide.qmd`, O “obscurantismo dos dados” |
| secreto burocrático / secreto profesional / secreto del servicio | segredo burocrático / segredo profissional / segredo do serviço | `01-concepto-ide.qmd`, O “obscurantismo dos dados” e nota 5 |
| presupuestos ejecutados | dados de execução orçamentária | `01-concepto-ide.qmd`, O “obscurantismo dos dados” |
| perfiles de acceso / políticas de visibilidad | perfis de acesso / políticas de visibilidade | `01-concepto-ide.qmd`, Os pretextos para reter dados; `02-gobernanza.qmd`, Como escolher um modelo |
| ciudades intermedias | cidades intermediárias | `02-gobernanza.qmd`, nota 2 |
| canales de comunicación | canais de comunicação | `02-gobernanza.qmd`, O modelo centralizado e Como escolher um modelo |
| cuellos de botella operativos / escalabilidad | gargalos operacionais / capacidade de ampliar a operação | `02-gobernanza.qmd`, O modelo centralizado |
| madurez institucional / madurez técnica | maturidade institucional / maturidade técnica | `02-gobernanza.qmd`, O modelo descentralizado e Como escolher um modelo |
| capacidad operativa / capacidad técnica | capacidade operacional / capacidade técnica | `02-gobernanza.qmd`, Como escolher um modelo, Sustentabilidade, aprendizado e evolução do modelo e nota 4 |
| técnicos SIG / coordinador institucional | técnicos em SIG / coordenador institucional | `02-gobernanza.qmd`, Como escolher um modelo |
| gestión gráfica de sus datos | gerenciar a representação de seus dados | `02-gobernanza.qmd`, Como escolher um modelo |
| gobernanza geoespacial / gobernanza distribuida y federada | governança geoespacial / governança distribuída e federada | `02-gobernanza.qmd`, Como escolher um modelo e nota 6 |
| software propietario / código fuente | software proprietário / código-fonte | `02-gobernanza.qmd`, Sustentabilidade, aprendizado e evolução do modelo e nota 8 |
| sistemas socio-técnicos | sistemas sociotécnicos | `02-gobernanza.qmd`, nota 4 |
| generación de datos | produção de dados | §3.1, normas e acordos, e §3.2, fig-3-4 |
| validez legal | validade jurídica | §3.1, normas e acordos |
| retornos operativos | ganhos operacionais | §3.1, normas e acordos |
| red socio-técnica | rede sociotécnica | §3.1, papéis |
| frontend / backend | frontend / backend | §3.1, nota 1 |
| redes de conocimiento entre pares | redes de troca de conhecimento entre pares | §3.1, aprendizado |
| códigos urbanos | códigos urbanísticos | §3.2, planejamento urbano |
| centros de atención primaria | centros de atenção primária | §3.2, saúde |
| interfaz periurbana o rural | área urbana que faz fronteira com zonas periurbanas ou rurais | §3.2, produção |
| rutas de transporte público urbano | linhas de transporte público urbano | §3.2, mobilidade |
| rutas y caminos rurales | rodovias e estradas rurais | §3.2, mobilidade |
| encuestas de hogares | pesquisas domiciliares | §3.2, população; §4.6 |
| registros vectoriales | registros vetoriais | §3.2, primeiros dados |
| madurez técnica / institucional | maturidade técnica / institucional | §3.2, primeiros dados, e §4.2, metadados |
| hogares y viviendas | unidades domésticas e domicílios | §3.2, tbl-3-1 |
| punto de soporte | ponto de apoio | §3.2, ficha de luminárias |
| brazo adosado | braço acoplado | §3.2, tbl-3-2 |
| superficies tributarias | áreas para fins tributários | §3.2, controle de qualidade |
| motor de base de datos | mecanismo do banco de dados | §3.2, controle de qualidade |
| procedimiento operativo estándar | procedimento operacional padrão | §3.2, controle de qualidade |
| etapa de instrumentalización | etapa de montar a infraestrutura tecnológica | Abertura do cap. 4 |
| compatibilidad georreferencial | compatibilidade quanto ao georreferenciamento | §4.1, CAD |
| mapas incrustados | mapas incorporados | §4.1, sistemas isolados |
| zonificación tributaria | zoneamento tributário | §4.1, sistemas isolados |
| gobierno abierto | governo aberto | §4.1, sistemas isolados |
| sistemas informáticos verticales | sistemas setoriais | §4.1, sistemas isolados |
| contenedor SQLite | contêiner SQLite | §4.2, armazenamento local |
| tablas no espaciales | tabelas não espaciais | §4.2, armazenamento local |
| truncamiento de campos | truncamento de campos | §4.2, armazenamento local |
| celdas combinadas | células mescladas | §4.2, armazenamento local |
| campo clave unívoco | campo-chave com um identificador inequívoco | §4.2, armazenamento local |
| suites institucionales | suítes institucionais | §4.2, repositório centralizado |
| gestión fina de permisos | controle detalhado de permissões | §4.2, repositório centralizado |
| control de transacciones | controle de transações | §4.2, repositório centralizado |
| proyección plana local | projeção plana local | §4.2, referenciais geodésicos |
| transformación homogénea | transformação uniforme | §4.2, referenciais geodésicos |
| gestor de metadatos | gerenciador de metadados | §4.2, metadados |
| catálogo dedicado | catálogo dedicado | §4.2, metadados |
| trabajo fuera de línea | trabalho offline | §4.2, metadados |
| motor CSW | motor para o serviço de catálogo na web (CSW) | §4.2, metadados |
| reglas de juego | regras do jogo | `04-tecnologia.qmd` §4.3 |
| información geoestadística | informação geoestatística | §4.3, Dados públicos e dados sensíveis |
| códigos de zonificación urbana | códigos de zoneamento urbano | §4.3, Dados públicos e dados sensíveis |
| rutas de transporte público | itinerários do transporte público | §4.3, Dados públicos e dados sensíveis |
| dominio público | domínio público | §4.3, Licenças consolidadas |
| términos de uso | termos de uso | §4.3, Licenças consolidadas |
| asesoría letrada | assessoria jurídica | §4.3, Licenças consolidadas |
| firma analógica | assinatura de próprio punho | §4.3, note 14 |
| relicenciamiento | relicenciamento | §4.3, note 16 |
| quedar cautivo de un proveedor informático | ficar refém de um fornecedor de tecnologia | §4.4, opening |
| imagen comprimida | imagem compactada | §4.4, Serviços padronizados |
| ancho de banda | largura de banda | §4.4, Serviços padronizados |
| filtros temáticos | filtros temáticos | §4.4, Serviços padronizados |
| modelos digitales de elevación | modelos digitais de elevação | §4.4, Serviços padronizados |
| mapas de pendientes | mapas de declividade | §4.4, Serviços padronizados |
| suite integrada | suíte integrada | §4.4, Stack integrado ou modular and Planejar a sustentabilidade |
| contenedores | contêineres | §4.4, fig-4-13 |
| hosting web a medida | hospedagem web sob medida | §4.4, Stack na nuvem |
| parches de seguridad | correções de segurança | §4.4, Planejar a sustentabilidade |
| copias de respaldo | cópias de segurança | §4.4, Planejar a sustentabilidade |
| cartografía con coberturas generales | cartografia de cobertura geral | §4.5 |
| numeración domiciliaria | numeração dos imóveis | §4.5 |
| infraestructura peatonal | infraestrutura para pedestres | §4.5 |
| geocodificación | geocodificação | §4.5 |
| retroalimentación virtuosa | círculo virtuoso | §4.5 |
| matriz espacial pública | referência espacial pública | §4.5 |
| atributos condicionales | campos condicionais | §4.6 |
| dominios cerrados | domínios fechados | §4.6 |
| integridad geométrica | integridade geométrica | §4.6 |
| saltos de preguntas | pular perguntas | §4.6, note 20 |
| proyectos edilicios | projetos de edificações | `05-sostenibilidad.qmd`, Articulação institucional |
| capas de contexto | camadas de contexto | Articulação institucional |
| legitimidad social | legitimidade social | Articulação institucional and O que não se mostra não existe |
| sustento institucional | respaldo institucional | Consolidação de uma IDE |
| desmantelamiento institucional | desmonte institucional | O que não se mostra não existe |
| conocimiento contextualizado a demanda | conhecimento contextualizado sob demanda | Da IDE ao conhecimento geoespacial |
| agentes informáticos | agentes de software | Da IDE ao conhecimento geoespacial |
| análisis predictivo | análise preditiva | Da IDE ao conhecimento geoespacial |
| consumo automatizado de contexto | consumo automatizado de contexto | Da IDE ao conhecimento geoespacial |
| herencia institucional | legado institucional | `palabras-finales.qmd`, last paragraph |

## Títulos na ordem do livro

Use a redação portuguesa literalmente, inclusive em links que citem o título da seção. Preserve as marcas Markdown e os atributos Quarto do original. Os seis rótulos em negrito assinalados abaixo continuam em negrito.

| Español | Português (BR) | Notas |
| --- | --- | --- |
| Agradecimientos | Agradecimentos | `_index.qmd`, H2. |
| Dedicaciones | Dedicatória | `_index.qmd`, H2. |
| Revisores | Revisores | `_index.qmd`, H2. |
| Sobre el autor | Sobre o autor | `_index.qmd`, H2. |
| Cafecito | Cafecito | `_index.qmd`, H2. |
| Licencia de uso | Licença de uso | `_index.qmd`, H2. |
| Versión | Versão | `_index.qmd`, H2. |
| Introducción | Introdução | `introduccion.qmd`, H1. |
| Aproximación al concepto de IDE | Entendendo o conceito de IDE | `01-concepto-ide.qmd`, H1. |
| ¿Qué es una IDE? | O que é uma IDE? | `01-concepto-ide.qmd`, H2. |
| Jerarquía de una IDE municipal | O lugar da IDE municipal na hierarquia | `01-concepto-ide.qmd`, H2. |
| Los cuatro pilares de una IDE | Os quatro pilares de uma IDE | `01-concepto-ide.qmd`, H2. |
| Decisiones basadas en datos | Decisões baseadas em dados | `01-concepto-ide.qmd`, H2. |
| El «oscurantismo del dato» | O “obscurantismo dos dados” | `01-concepto-ide.qmd`, H2. |
| Las falsas excusas de la opacidad del dato | Os pretextos para reter dados | `01-concepto-ide.qmd`, H3. |
| El camino hacia la apertura, el consenso y la decisión política | O caminho para a abertura, o consenso e a decisão política | `01-concepto-ide.qmd`, H3. |
| El desafío de la gobernanza local | O desafio da governança local | `01-concepto-ide.qmd`, H2. |
| Modelo de gobernanza | Modelo de governança | `02-gobernanza.qmd`, H1. |
| La decisión de organizarse | A decisão de se organizar | `02-gobernanza.qmd`, H2. |
| Modelos de organización | Modelos de organização | `02-gobernanza.qmd`, H2. |
| El modelo centralizado | O modelo centralizado | `02-gobernanza.qmd`, H3. |
| El modelo descentralizado | O modelo descentralizado | `02-gobernanza.qmd`, H3. |
| Elección de un modelo | Como escolher um modelo | `02-gobernanza.qmd`, H2. |
| Sostenibilidad, aprendizaje y evolución del modelo | Sustentabilidade, aprendizado e evolução do modelo | `02-gobernanza.qmd`, H2. |
| La gestión operativa | Gestão operacional | `03-gestion-operativa.qmd`, H1. |
| Marco legal, consensos y capacitación | Marco legal, consensos e capacitação | `03-gestion-operativa.qmd`, H2. |
| Normas y acuerdos | Normas e acordos | `03-gestion-operativa.qmd`, H3. |
| Roles, usuarios y capacitación | Papéis, usuários e capacitação | `03-gestion-operativa.qmd`, H3. |
| Aprendizaje colaborativo y redes de práctica | Aprendizado colaborativo e redes de prática | `03-gestion-operativa.qmd`, H3. |
| Identificación y taxonomía de los datos territoriales | Como identificar e classificar os dados sobre o território | `03-gestion-operativa.qmd`, H2. |
| Los primeros datos | Por quais dados começar | `03-gestion-operativa.qmd`, H3. |
| Catálogo de Objetos Geográficos (COG) | Catálogo de objetos geográficos | `03-gestion-operativa.qmd`, H3. |
| Control de calidad de los datos | Controle de qualidade dos dados | `03-gestion-operativa.qmd`, H3. |
| Tecnología, estándares y despliegue | Tecnologia, padrões e implantação | `04-tecnologia.qmd`, H1. |
| Cómo gestionar la información geoespacial | Como gerenciar a informação geoespacial | `04-tecnologia.qmd`, H2. |
| SIGs de escritorio | SIGs de desktop | `04-tecnologia.qmd`, H3. |
| Qué no es un SIG | O que não é um SIG | `04-tecnologia.qmd`, H3. |
| Visores geoespaciales | Visualizadores geoespaciais | `04-tecnologia.qmd`, rótulo em negrito. |
| Programas de Diseño Asistido por Computadora (CAD) | Programas de desenho assistido por computador (CAD) | `04-tecnologia.qmd`, rótulo em negrito. |
| Desarrollos ad-hoc y sistemas estancos | Soluções para demandas pontuais e sistemas isolados | `04-tecnologia.qmd`, rótulo em negrito. |
| Dónde y cómo almacenar la información geoespacial | Onde e como armazenar a informação geoespacial | `04-tecnologia.qmd`, H2. |
| Formatos de almacenamiento local | Formatos de armazenamento local | `04-tecnologia.qmd`, H3. |
| Repositorio centralizado | Repositório centralizado | `04-tecnologia.qmd`, H3. |
| Marcos de referencia | Referenciais geodésicos | `04-tecnologia.qmd`, H3. |
| Metadatos: el dato del dato | Metadados são dados sobre dados | `04-tecnologia.qmd`, H3. |
| Marco legal y licencias de los datos | Marco legal e licenças de dados | `04-tecnologia.qmd`, H2. |
| Datos públicos y datos sensibles | Dados públicos e dados sensíveis | `04-tecnologia.qmd`, H3. |
| Licencias consolidadas | Licenças consolidadas | `04-tecnologia.qmd`, H3. |
| Creative Commons | Creative Commons | `04-tecnologia.qmd`, rótulo em negrito. |
| Open Data Commons | Open Data Commons | `04-tecnologia.qmd`, rótulo em negrito. |
| Licencia a medida | Licença sob medida | `04-tecnologia.qmd`, rótulo em negrito. |
| Infraestructura geoespacial, stack tecnológico | Infraestrutura geoespacial e stack tecnológico | `04-tecnologia.qmd`, H2. |
| Servicios estandarizados | Serviços padronizados | `04-tecnologia.qmd`, H3. |
| Stack empaquetado o modular | Stack integrado ou modular | `04-tecnologia.qmd`, H3. |
| Stack en la nube | Stack na nuvem | `04-tecnologia.qmd`, H3. |
| Nubes estáticas | Hospedagem estática na nuvem | `04-tecnologia.qmd`, H3. |
| Pensar la sustentabilidad | Planejar a sustentabilidade | `04-tecnologia.qmd`, H3. |
| OpenStreetMap como base de datos para una IDE | OpenStreetMap como banco de dados para uma IDE | `04-tecnologia.qmd`, H2. |
| Tecnologías de recolección de datos | Tecnologias de coleta de dados | `04-tecnologia.qmd`, H2. |
| Sostenibilidad institucional | Sustentabilidade institucional | `05-sostenibilidad.qmd`, H1. |
| Articulación institucional | Articulação institucional | `05-sostenibilidad.qmd`, H2. |
| Consolidación de una IDE | Consolidação de uma IDE | `05-sostenibilidad.qmd`, H2. |
| Consolidación legal | Consolidação jurídica | `05-sostenibilidad.qmd`, H3. |
| Lo que no se muestra, no existe | O que não se mostra não existe | `05-sostenibilidad.qmd`, H3. |
| De la IDE al Conocimiento Geoespacial | Da IDE ao conhecimento geoespacial | `05-sostenibilidad.qmd`, H3. |
| Palabras finales | Palavras finais | `palabras-finales.qmd`, H1. |
| Bibliografía | Bibliografia | `referencias.qmd`, H1. Mantenha o bloco de referências gerado pelo Quarto. |
