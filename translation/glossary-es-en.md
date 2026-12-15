# Spanish–English translation glossary

Use the English wording given here. Where a Spanish term has several senses, use the context in Notes. Use the titles in the final table verbatim.

## Core SDI and GIS terms

| Spanish | English | Notes |
| --- | --- | --- |
| Infraestructura de Datos Espaciales (IDE) | spatial data infrastructure (SDI) | Use SDIs in the plural. Retain local names and institutional acronyms as specified below. |
| Sistema de Información Geográfica (SIG) | geographic information system (GIS) | Use GIS for the discipline or software in general and GIS systems if a plural of the system is needed. |
| SIG de escritorio / cliente SIG | desktop GIS / GIS client | A GIS client connects to data or services. A desktop GIS is the application used locally. See `04-tecnologia.qmd`. |
| capa / capa de datos / capa de información | layer / data layer | A map or GIS layer. A dataset can underpin a layer or exist without being displayed as one. See `03-gestion-operativa.qmd` and `04-tecnologia.qmd`. |
| conjunto de datos / dataset | dataset | A collection of data, including a resource to which a license applies. See `04-tecnologia.qmd`. |
| dato / datos | data | Use *record*, *value*, or *data point* when the singular identifies an individual item. Preserve the data → information → knowledge progression in `05-sostenibilidad.qmd`. |
| información | information | Keep the distinction from data where the author makes it, especially in `05-sostenibilidad.qmd`. |
| datos espaciales / geoespaciales / geodatos | spatial data / geospatial data / geospatial data | Retain the generic *spatial* in SDI. Use *geospatial* for data explicitly about places on Earth. |
| datos / información territorial | data about the municipality / information about the municipality | Use *spatial data* or *spatial information* where the context is technical. Use *land data* only where the subject is land. See `01-concepto-ide.qmd` and `03-gestion-operativa.qmd`. |
| geoservicio | geospatial web service | For network services such as WMS, WFS, and WCS. See `04-tecnologia.qmd`. |
| visor / visor cartográfico / visor web | map viewer / map viewer / web map viewer | The viewing tool. See `01-concepto-ide.qmd` and `04-tecnologia.qmd`. |
| geoportal | geoportal | The gateway to datasets, metadata, services, and maps. A map viewer can be part of it. See `02-gobernanza.qmd` and `04-tecnologia.qmd`. |
| metadatos espaciales | spatial metadata | Use *metadata* alone where the spatial context is already clear. |
| ficha de metadatos / perfil de metadatos | metadata record / metadata profile | The first describes an individual resource. The second specifies metadata requirements. See `04-tecnologia.qmd`. |
| catálogo de metadatos | metadata catalog | Searchable resource records. See `04-tecnologia.qmd`. |
| Catálogo de Objetos Geográficos (COG) / catálogo de objetos | feature catalog | Use the ISO 19110 term throughout, including the heading. Omit COG in English because it denotes Cloud Optimized GeoTIFF in GIS. Keep all source URLs and literal labels intact. See `03-gestion-operativa.qmd` and `04-tecnologia.qmd`. |
| objeto geográfico / objeto espacial / entidad vectorial | geographic feature / spatial feature / vector feature | Use *feature* on its own when clear. In CAD or BIM, use *object* for a CAD or BIM object. See `03-gestion-operativa.qmd`, `04-tecnologia.qmd`, and `05-sostenibilidad.qmd`. |
| Datos Básicos y Fundamentales (DByF) | basic and fundamental geospatial data (DByF) | Retain IDERA’s Spanish shorthand for the named data category. The municipal examples include the cadastre and street network. See `01-concepto-ide.qmd` and `03-gestion-operativa.qmd`. |
| diccionario de datos geoespaciales | geospatial data dictionary | Defines the schema, attributes, and permitted values. See `03-gestion-operativa.qmd`. |
| campo / atributo / dominio de valores | field / attribute / value domain | A field is a schema column. An attribute is a feature property. In the data dictionary, use *Domain / allowed values*. See `03-gestion-operativa.qmd`. |
| geometría / punto / línea / polígono | geometry / point / line / polygon | Use these terms for the feature catalog’s geometry types. |
| marco de referencia (geodésico) | (geodetic) reference frame | A geodetic reference frame underpins a coordinate reference system. Keep *reference frame* for the concept in `04-tecnologia.qmd`. |
| Sistema de Referencia de Coordenadas (SRC) | coordinate reference system (CRS) | Keep CRS distinct from a projection and a geodetic reference frame. See `04-tecnologia.qmd`. |
| georreferenciar / georreferenciado | georeference / georeferenced | Where the action is simply adding a location to a record, a verb such as *map* can fit the sentence if it preserves the method described. See `03-gestion-operativa.qmd`. |
| geoproceso / geoprocesamiento | geoprocessing operation / geoprocessing | Use the former for a discrete operation. |
| relevamiento / levantamiento | survey / inventory / field data collection | Use *inventory* for finding what data the municipality already has. Use *field data collection* for mobile capture and *survey* for a defined survey or measurement. See `03-gestion-operativa.qmd` and `04-tecnologia.qmd`. See also *mensura* below. |
| captura / recolección / carga de datos | data capture / data collection / data entry | Use *upload* for loading a file to a portal or platform. Use *data entry* for entering records or attributes. See `03-gestion-operativa.qmd` and `04-tecnologia.qmd`. |
| ajuste (snapping) | snapping | For geometric editing and validation. Use *adjustment* for other kinds of change. See `03-gestion-operativa.qmd` and `04-tecnologia.qmd`. |
| validación topológica / control de calidad | topology validation / quality control | Keep topology validation distinct from attribute and logical validation. See `03-gestion-operativa.qmd`. |
| normalización / estandarización | standardization | Use *database normalization* where the text refers to the structure of relational databases. In `03-gestion-operativa.qmd`, data and layer normalization generally means applying common standards. See also `05-sostenibilidad.qmd`. |
| normativa / norma / estándar | rules or regulations / rule or standard / standard | Use *regulations* for binding requirements, *standards* for technical specifications, and *rules* for local working procedures. See `03-gestion-operativa.qmd` and `04-tecnologia.qmd`. |
| nodo | node | In SDI governance, a participating institution, team, or unit. In topology, a feature’s geometric node. See `02-gobernanza.qmd` and `03-gestion-operativa.qmd`. |
| custodio / organismo custodio / custodia | custodian / data custodian / stewardship | Use *custody* where the text stresses formal responsibility, legal handling, or restricted access. See `01-concepto-ide.qmd`, `03-gestion-operativa.qmd`, and `04-tecnologia.qmd`. |
| dato autoritativo / fuente única de verdad territorial | authoritative data / single source of truth for spatial data | The first refers to validated data from the responsible office. The second describes the central database’s architectural role. See `01-concepto-ide.qmd` and `04-tecnologia.qmd`. |
| interoperabilidad | interoperability | Exchange and reuse across systems or organizations. |
| consumo / consumir datos o servicios | use / use data or services | For application behavior, use *read*, *access*, or *consume* when a technical distinction matters. See `04-tecnologia.qmd`. |
| publicación / liberación / des-publicación | publication / release / unpublishing | In prose use the verbs *publish*, *release*, and *unpublish* where natural. See `03-gestion-operativa.qmd` and `04-tecnologia.qmd`. |
| datos públicos / datos abiertos / datos sensibles | public data / open data / sensitive data | Public describes the status or accessibility of data. Open carries reuse implications. Sensitive describes the content. See `04-tecnologia.qmd`. |
| Acceso Público / Uso Interno Municipal / Confidencial/Restringido | Public access / Internal municipal use / Confidential/restricted | Fixed access labels used in metadata in `04-tecnologia.qmd`. |
| disociación / agregación territorial | de-identification / spatial aggregation | Preserve *anonymized* for *anonimizada*. See `04-tecnologia.qmd`. |
| dato crudo / datos brutos | raw data | Inputs supplied by departments in the centralized model. See `02-gobernanza.qmd`. |
| cartografía / cartografía base / mapa base | mapping / basemap data / basemap | Use *maps* for finished products and *mapping* for the work. *Basemap data* emphasizes source data, as in the OSM section of `04-tecnologia.qmd`. |
| trama vial / red vial / callejero / eje de calle | street network / road network / street map / street centerline | In the feature catalog, render *Eje de Calle / Callejero* as *Street centerline / street network*, since it describes line features. See `03-gestion-operativa.qmd` and `04-tecnologia.qmd`. |
| ráster / raster / vectorial | raster / raster / vector | As nouns or modifiers. |
| software libre y abierto / de código abierto y libre (FOSS) | free and open-source software (FOSS) | Use *open source* as a noun and *open-source* before a noun. *Free* here concerns software freedoms. Use *free of charge* where price is the point. See `02-gobernanza.qmd` and `04-tecnologia.qmd`. |
| CAD / diseño asistido por computadora | computer-aided design (CAD) | Use CAD drawings for *planos CAD*. |
| OGC / WMS / WFS / WCS | Open Geospatial Consortium (OGC) / Web Map Service (WMS) / Web Feature Service (WFS) / Web Coverage Service (WCS) | Expand each at its first prose use. Use *transactional WFS* for the transactional variant. See `04-tecnologia.qmd`. |
| CSW | Catalogue Service for the Web (CSW) | Keep the standard’s spelling in its name. In ordinary prose, use *catalog service*. See `04-tecnologia.qmd`. |
| servidor de mapas / servidor de bases de datos | map server / database server | Preserve the architecture distinction in `04-tecnologia.qmd`. |
| base de datos geográfica / base de datos relacional espacial | spatial database / spatial relational database | Use *PostgreSQL with the PostGIS extension* when both are named. See `04-tecnologia.qmd`. |
| pila tecnológica / stack tecnológico | technology stack | Use *stack* after the first mention where clear. |
| datos geoespaciales nativos de la nube | cloud-native geospatial data | Use *static cloud hosting* for *nubes estáticas*, the architecture based on publishing files to static storage. See `04-tecnologia.qmd`. |
| OpenStreetMap (OSM) / etiqueta / ruteo | OpenStreetMap (OSM) / tag / routing | Preserve tags, keys, and values as given, e.g. `highway:*`, `name:Ovidio Lagos`, and `NAM=Ovidio Lagos`. See `04-tecnologia.qmd`. |
| IA / inteligencia artificial generativa | artificial intelligence (AI) / generative AI | In source lines, use the fixed formula below. |
| Infraestructura(s) de Conocimiento Geoespacial (GKI) | geospatial knowledge infrastructure (GKI) | Use lower case for the concept and title capitalization for a named article. See `05-sostenibilidad.qmd`. |
| protocolos de contexto para modelos de lenguaje (MCP) | Model Context Protocol (MCP) | Use the English name for the linked protocol. See `05-sostenibilidad.qmd`. |
| Gemelos Digitales / BIM | digital twins / building information modeling (BIM) | Use sentence case for the common concepts. See `05-sostenibilidad.qmd`. |
| Marco Integrado de Información Geoespacial de las Naciones Unidas (UN-IGIF) | United Nations Integrated Geospatial Information Framework (UN-IGIF) | Shorten to *Integrated Geospatial Information Framework* when the source uses its short title. See `02-gobernanza.qmd` and `05-sostenibilidad.qmd`. |
| Comité de Expertos de las Naciones Unidas en Gestión Global de la Información Geoespacial (UN-GGIM) | United Nations Committee of Experts on Global Geospatial Information Management (UN-GGIM) | Keep the acronym in `02-gobernanza.qmd`. |
| vías estratégicas | strategic pathways | For the nine pathways of the UN-IGIF in `05-sostenibilidad.qmd`. |
| riesgo / peligro / amenaza | risk / hazard / hazard | The safety and risk management section maps risk from weather, water-related, and geological hazards. Elsewhere use *threat* for *amenaza* when it means an actor or an impending harm. See `03-gestion-operativa.qmd`. |
| cuenca / cuenca de drenaje | watershed / drainage basin | In `04-tecnologia.qmd`, drainage basins are the layers used in spatial analyses. |

## Government and administration

| Spanish | English | Notes |
| --- | --- | --- |
| municipio / comuna | municipality | In this book both refer to the municipality. Use *municipal government* when the text specifically means its administration. Avoid *commune*. See `01-concepto-ide.qmd`, `04-tecnologia.qmd`, and `05-sostenibilidad.qmd`. |
| gobierno local / gobierno comunal / gobierno municipal | local government / municipal government / municipal government | Preserve *local governments* for the target audience and *municipality* for a jurisdiction. |
| Municipalidad de Pergamino / Municipalidad | Municipality of Pergamino / municipality | Capitalize the full institutional name. In the author bio the shorthand still refers to the same employer. See `_index.qmd`. |
| gestión | management / administration / term in office | *Management* for running a system or process, *administration* for governing or the team in power, and *term in office* for its time in power. *Cambio de gestión* is *change of administration*. See `introduccion.qmd`, `02-gobernanza.qmd`, and `05-sostenibilidad.qmd`. |
| gestión operativa / gestión municipal | day-to-day operations / municipal administration | Use *municipal administration* for the activity or organization, and *municipal management* when the text emphasizes how work is run. See `03-gestion-operativa.qmd`. |
| gobierno de turno / gestión entrante | administration in office / incoming administration | The political leadership at the time. See `01-concepto-ide.qmd` and `05-sostenibilidad.qmd`. |
| intendente / jefe comunal | mayor / head of the municipal government | In the example of political sponsorship, both denote local executive leadership. See `02-gobernanza.qmd`. |
| Concejo Deliberante | municipal council | Translate the Argentine institution’s title. For a specific council, use *Pergamino Municipal Council* if the source identifies it. Its role is legislative. See `05-sostenibilidad.qmd`. |
| Departamento Ejecutivo / Poder Ejecutivo / Poder Legislativo | municipal executive branch / executive branch / legislative branch | *Departamento Ejecutivo* refers to the municipal executive as an institution. See `01-concepto-ide.qmd` and `05-sostenibilidad.qmd`. |
| ordenanza / decreto / decreto reglamentario | ordinance / decree / implementing decree | The council passes the ordinance. The executive issues a decree. Use *pass an ordinance* for *sancionar una ordenanza*. See `05-sostenibilidad.qmd`. |
| bloque (del Concejo Deliberante) | council bloc | The council’s political groupings. See `05-sostenibilidad.qmd`. |
| política pública / política de Estado | public policy / long-term public policy | *Política de Estado* is meant to survive changes of administration. The local sense requires no reference to a US state. See `01-concepto-ide.qmd` and `05-sostenibilidad.qmd`. |
| secretaría / dependencia / área | department / office or unit / department, unit, or team | A *secretaría* is a formal department. Use *office*, *unit*, or *team* for smaller or generic units when hierarchy matters. See `02-gobernanza.qmd` and `03-gestion-operativa.qmd`. |
| departamento técnico / dirección / oficina | technical division / division / office | Use *department* for *departamento* when it is itself a full department. A *dirección* can be a formal division. See `_index.qmd`, `01-concepto-ide.qmd`, and `02-gobernanza.qmd`. |
| funcionario / funcionario de perfil técnico | official / official with a technical role | The broader term can include appointed staff. See `introduccion.qmd` and `03-gestion-operativa.qmd`. |
| agente municipal / personal municipal | municipal employee / municipal staff | Use *staff member* if natural for an individual. See `03-gestion-operativa.qmd` and `04-tecnologia.qmd`. |
| decisor político | policymaker | In `introduccion.qmd`, this part of the audience includes elected officials. Use *decision-maker* for *autoridad decisora* in `05-sostenibilidad.qmd`. |
| expediente / expediente analógico en papel | case file / paper case file | For a formal administrative record. Use *records* where the source refers broadly to a body of files. See `03-gestion-operativa.qmd` and `04-tecnologia.qmd`. |
| trámite / trámite burocrático | administrative procedure / bureaucratic procedure | When referring to the act of filing or following up, translate it as a verb where natural. See `01-concepto-ide.qmd` and `03-gestion-operativa.qmd`. |
| ventanilla | service counter | The offices where someone is sent to obtain records. See `01-concepto-ide.qmd`. |
| silencio administrativo / prórroga | administrative silence / extension | Use *failure to respond* if the construction describes behavior rather than naming the practice. See `01-concepto-ide.qmd`. |
| vía formal / nota | through official channels / formal letter | *Nota* is a signed letter or written request in `04-tecnologia.qmd` footnote 14. |
| articulación institucional / convenio de adhesión | coordination across institutions / participation agreement | The participation agreement is for access to a provincial platform. See `04-tecnologia.qmd` and `05-sostenibilidad.qmd`. |
| transversal / interdepartamental | cross-cutting or cross-departmental / interdepartmental | Use *cross-departmental* for work across municipal departments and *cross-cutting* for a theme or shared asset. See `01-concepto-ide.qmd` through `03-gestion-operativa.qmd`. |
| top-down / bottom-up | top-down / bottom-up | Keep the source italics where present. In `02-gobernanza.qmd`, top-down is driven by political leadership and bottom-up by technical or administrative staff. |
| modelo centralizado / descentralizado / federado | centralized / decentralized / federated model | Preserve the distinctions and combinations in `02-gobernanza.qmd`. |
| ordenamiento territorial / planeamiento urbano / gestión del suelo | land use planning / urban planning / land management | Land use planning concerns the organization and use of territory. Urban planning is the more specifically urban discipline or office. See `01-concepto-ide.qmd` through `03-gestion-operativa.qmd`. |
| toma de decisiones / decisiones basadas en datos | decision-making / data-driven decisions | Use the verb *make decisions* where it reads naturally. The section title is fixed below. |
| capacitación / capacitación continua | training / ongoing training | Use *capacity building* for institutional capability development and *training* for instruction. See `01-concepto-ide.qmd` and `03-gestion-operativa.qmd`. |
| jornadas | workshops or events | Use *workshops* where training is the focus, *events* or *conferences* for professional gatherings. See `01-concepto-ide.qmd`, `03-gestion-operativa.qmd`, and `05-sostenibilidad.qmd`. |
| rendición de cuentas | accountability | Public accountability where the subject needs specifying. |
| Obras Públicas / Obras Privadas | Public Works / Private Construction | When used as office names. In general prose, use *public works* and *private construction*. See `02-gobernanza.qmd`, `04-tecnologia.qmd`, and `fig-4-4`. |
| servicios públicos / redes de servicios públicos | public services / utility networks | Use *utilities* for water, sewer, power, and gas. The broader category in `03-gestion-operativa.qmd` and `05-sostenibilidad.qmd` includes services such as transit and waste collection. |
| concesionaria de servicios públicos | utility concessionaire | For a provider operating under a public service concession in `05-sostenibilidad.qmd`. |
| atención al vecino / vecinos | resident services / residents | Use *residents* for the municipal constituency. See `fig-4-4` and `05-sostenibilidad.qmd`. |
| hacienda / rentas | finance / revenue | In `03-gestion-operativa.qmd` and the `fig-2-1` and `fig-4-4` diagrams, these refer to municipal functions or offices. |
| Planeamiento urbano y servicios públicos | Urban planning and public services | Taxonomy label in `03-gestion-operativa.qmd` and `fig-3-2`. |
| Salud y desarrollo social | Health and social development | Taxonomy label in `03-gestion-operativa.qmd` and `fig-3-2`. |
| Educación y cultura | Education and culture | Taxonomy label in `03-gestion-operativa.qmd` and `fig-3-2`. |
| Seguridad y gestión del riesgo | Public safety and risk management | Taxonomy label in `03-gestion-operativa.qmd` and `fig-3-2`. |
| Producción y hacienda | Economic activity and finance | Taxonomy label in `03-gestion-operativa.qmd` and `fig-3-2`. |
| Geografía y ambiente | Geography and environment | Taxonomy label in `03-gestion-operativa.qmd` and `fig-3-2`. |
| Movilidad y transporte | Mobility and transportation | Taxonomy label in `03-gestion-operativa.qmd` and `fig-3-2`. |
| Población y demografía | Population and demographics | Taxonomy label in `03-gestion-operativa.qmd` and `fig-3-2`. |

## Argentine institutions, laws, and local specifics

| Spanish | English | Notes |
| --- | --- | --- |
| IDERA | Argentina’s Spatial Data Infrastructure (IDERA) | Translate the expansion and keep IDERA. The book cites the national network for definitions, guidelines, and catalogs. See `01-concepto-ide.qmd` and `02-gobernanza.qmd`. |
| IDEBA | Buenos Aires Province’s Spatial Data Infrastructure (IDEBA) | Translate and keep the acronym. Distinguish the province from the autonomous city. See `03-gestion-operativa.qmd` and `04-tecnologia.qmd`. |
| IDECOR | Córdoba Province’s Spatial Data Infrastructure (IDECOR) | Translate and keep the acronym. Keep *Mapas Córdoba* as the portal’s branded name. See `04-tecnologia.qmd`. |
| IDE Pergamino | Pergamino’s spatial data infrastructure (IDE Pergamino) | Keep the official platform name, including IDE, when naming or linking to it. For generic descriptions use *Pergamino’s SDI*. See `_index.qmd`. |
| IGN / IGN Argentina | Argentina’s National Geographic Institute (IGN) | Translate the expansion and keep IGN. Preserve *Argenmap* as its basemap name. See `04-tecnologia.qmd`. |
| INDEC | National Institute of Statistics and Censuses (INDEC) | Translate the expansion and keep INDEC. See `03-gestion-operativa.qmd` and `04-tecnologia.qmd`. |
| INTA | National Institute of Agricultural Technology (INTA) | Translate the expansion and keep INTA. See `04-tecnologia.qmd` and `fig-4-10`. |
| POSGAR 2007 | POSGAR 2007 (Argentina’s 2007 geodetic reference framework) | Keep the official identifier and use the gloss on first mention. See `04-tecnologia.qmd`. |
| Ley N.° 25.326 de Protección de Datos Personales | Personal Data Protection Law (Law No. 25.326) | Translate the title and preserve the Argentine law identifier, including its period. See `04-tecnologia.qmd`. |
| Ley N.° 17.622 (Secreto Estadístico) | Law No. 17.622 (statistical confidentiality) | Retain the law identifier and translate the parenthetical as a description. Use *statistical confidentiality* for *secreto estadístico*. See `04-tecnologia.qmd`. |
| Documento Nacional de Identidad (DNI) / DNI del titular | national identity document (DNI) / owner’s national ID number (DNI) | Keep DNI. In the debtor-record example the data field is the number. See `04-tecnologia.qmd`. |
| Impuesto Inmobiliario / Tasas | property tax / municipal fees | Translate both. Use *fees* for *tasas* when the charge is for a municipal service or record copy. See `01-concepto-ide.qmd` and `04-tecnologia.qmd`. |
| cordón cuneta | curb and gutter | Translate as the combined curb and roadside drainage feature. See `01-concepto-ide.qmd` and `fig-3-3`. |
| cloacas / red cloacal | sewers / sewer network | Use *sewer service* when discussing provision of the service. See `01-concepto-ide.qmd` and `05-sostenibilidad.qmd`. |
| desagües pluviales / pluviales | stormwater drainage | Use *storm drains* for individual mapped facilities. See `01-concepto-ide.qmd` and `03-gestion-operativa.qmd`. |
| Servicios Sanitarios / Obras Sanitarias / Redes de Saneamiento Sanitarios | Water and Sewer Services / Water and Sewer Works / Water and Sewer Networks | Translate the source’s alternative office labels. These offices concern water and sewer utilities. *Infraestructura sanitaria* in the health category is *health care infrastructure*. See `01-concepto-ide.qmd` and `03-gestion-operativa.qmd`. |
| catastro / Catastro | cadastre / Cadastral Office | Use *cadastre* for the register or system and *Cadastral Office* for the unit. See `02-gobernanza.qmd` through `04-tecnologia.qmd`. |
| mensura | land survey | In `02-gobernanza.qmd` and `05-sostenibilidad.qmd`, this is a cadastral survey that can be registered or submitted. |
| parcela / parcelamiento | parcel / parcel layout | Use *subdivision* if the text refers to the act of dividing up land. See `03-gestion-operativa.qmd`. |
| parcelario (catastral) / parcelario base | cadastral parcel layer / base parcel layer | Use *parcel map* for the map or drawing, including the CAD example in `04-tecnologia.qmd`. See also `02-gobernanza.qmd`, `03-gestion-operativa.qmd`, and `fig-4-11`. |
| nomenclatura catastral | cadastral parcel ID | A unique key for joining tabular data to parcel geometry in `04-tecnologia.qmd`. |
| radio censal / fracción censal | census area / census district | Add *(radio censal)* or *(fracción censal)* at first use of each in a chapter. A census area is the finer unit in this pair. These are Argentine units, and the English glosses avoid suggesting equivalence with US census geographies. See `03-gestion-operativa.qmd` and `04-tecnologia.qmd`. |
| manzana | city block | Use *block* where the urban context is clear. *Datos agregados por manzana* is *data aggregated by block*. See `04-tecnologia.qmd` and `fig-4-11`. |
| unidad geoestadística / división censal | geostatistical unit / census division | Use these labels in the IDERA-based feature catalog table. See `03-gestion-operativa.qmd`. |
| ejido urbano / localidad | urban boundary / locality | The labels in `fig-3-3` refer to the defined urban area and named settlements. |
| padrones tributarios / registros dominiales | tax rolls / property ownership records | *Dominial* refers to legal title or ownership. *Transferencias dominiales* is *transfers of property title*. See `04-tecnologia.qmd` and `05-sostenibilidad.qmd`. |
| agrimensor / agrimensura | land surveyor / land surveying | Translate the regulated profession and field. See `03-gestion-operativa.qmd` through `05-sostenibilidad.qmd`. |
| escribano | civil-law notary | Translate with the qualifier to convey the Argentine role in property transfers. See `05-sostenibilidad.qmd`. |
| colegio profesional | professional association | Translate the local professional bodies in the partnership examples. See `05-sostenibilidad.qmd`. |
| Técnico Maestro Mayor de Obras | qualified building technician (Maestro Mayor de Obras) | Gloss the Argentine credential and keep its distinctive title on first use. See `_index.qmd`. |
| Director de Sistemas de Información Georreferenciada | Director of Georeferenced Information Systems | Translate the author’s named municipal position. See `_index.qmd`. |
| Instituto 122 de Pergamino | Instituto 122 in Pergamino | Keep the institution’s name. See `_index.qmd`. |
| Ciudad Autónoma de Buenos Aires / Conurbano Bonaerense | Autonomous City of Buenos Aires / Greater Buenos Aires suburbs | Keep the distinction between the city and its surrounding suburbs. See `04-tecnologia.qmd`, `fig-4-17`. |
| Geoinquietos / Geoinquietos de Argentina | Geoinquietos / Geoinquietos de Argentina | Keep the names. Briefly identify the network as a geospatial peer community at first mention where useful. See `_index.qmd` and `03-gestion-operativa.qmd`. |
| QGIS Argentina / OpenStreetMap Argentina | QGIS Argentina / OpenStreetMap Argentina | Keep both community names. |
| Cafecito | Cafecito | Keep the service name and link. Translate the invitation idiomatically as *buy me a coffee*. See `_index.qmd`. |
| alumbrado público / luminaria | street lighting / light fixture | Use *Street lighting / light fixtures* for the named feature. Use *pole height* for *altura del poste*. See `03-gestion-operativa.qmd` and `fig-4-23`. |
| Operativo / En mantenimiento / Fuera de servicio / Apagada | Operational / Under maintenance / Out of service / Off | Use the same domain labels in the data dictionary, the prose example, and the figure gloss. *Off* is the example of inconsistent naming in `03-gestion-operativa.qmd`. |

## Roles defined in the book

| Spanish | English | Notes |
| --- | --- | --- |
| Coordinador/Administrador IDE | SDI coordinator/administrator | One role in the formal list. It covers standards, platform administration, and coordination across departments. See `03-gestion-operativa.qmd` and `fig-3-1`. |
| Coordinador de la IDE / Coordinador IDE | SDI coordinator | Short form of the role. It also oversees the feature catalog and data quality. See `03-gestion-operativa.qmd`. |
| nodos editores | editing nodes | Departmental teams or technicians who enter and update the data they produce. See `03-gestion-operativa.qmd` and `fig-3-1`. |
| usuarios de consulta interna | internal data users | Municipal staff and officials who consult data for day-to-day decisions. See `03-gestion-operativa.qmd` and `fig-3-1`. |
| referente de comunicación | designated point of contact | One in each department. See `03-gestion-operativa.qmd`. |
| productor de datos / proveedor de datos / proveedor de servicios | data producer / data provider / service provider | A provider may supply data it does not create. The producer is the source and may also be the custodian. See `01-concepto-ide.qmd` and `03-gestion-operativa.qmd`. |
| oficina IDE / oficina de coordinación IDE | SDI office / SDI coordination office | The office and its staff. The coordinator is an individual role. See `02-gobernanza.qmd` and `04-tecnologia.qmd`. |
| administrador del sistema / administrador de sistemas informáticos | system administrator | The ongoing technical infrastructure role. Keep it distinct from the coordinator when both roles appear. See `02-gobernanza.qmd` and `04-tecnologia.qmd`. |
| ciudadanía / usuarios externos | the public / external users | External users include professionals and scientific institutions as well as the general public. See `03-gestion-operativa.qmd`. |

## Coined phrases, metaphors, and set expressions

| Spanish | English | Notes |
| --- | --- | --- |
| oscurantismo del dato | data gatekeeping | Deliberately withholding public data to preserve control. Use this wording in the heading, prose, and caption in `01-concepto-ide.qmd`. |
| falsas excusas | pretexts | The asserted security grounds for withholding data in `01-concepto-ide.qmd`. |
| bajada de línea | directive from the top | A binding direction from municipal leadership in `01-concepto-ide.qmd`. |
| acuerdos transversales | cross-departmental agreements | Use in `01-concepto-ide.qmd`, `02-gobernanza.qmd`, and `fig-1-6`. |
| cascarón vacío | empty shell | A platform that looks finished but lacks useful, maintained data. See `02-gobernanza.qmd` and `04-tecnologia.qmd`. |
| llave en mano | turnkey | For purchased packages in `02-gobernanza.qmd`. |
| fierros | hardware | The colloquial reference to physical equipment in `introduccion.qmd`. Retain the source quotation marks. |
| reinventar la rueda / inventar la rueda | reinvent the wheel | Use the established English idiom for both Spanish variants. |
| parálisis por el análisis | analysis paralysis | The risk of delaying publication to perfect the catalog in `03-gestion-operativa.qmd`. |
| feudos de datos / feudos de información | data fiefdoms | The separate domains created by departments hoarding data. See `01-concepto-ide.qmd`, `02-gobernanza.qmd`, and `04-tecnologia.qmd`. |
| feudalismo de la información | information feudalism | Established wording for the cited Drahos and Braithwaite concept in `01-concepto-ide.qmd`. |
| silos / silos organizacionales | silos / organizational silos | Retain the silo metaphor. See `01-concepto-ide.qmd`. |
| portadores de carpetas | paperwork couriers | Residents or staff made to shuttle paper records between counters. See `01-concepto-ide.qmd`. |
| laberinto procedimental | bureaucratic maze | Excess hurdles for accessing information in `01-concepto-ide.qmd`. |
| cultura de la información espacial | culture of using and sharing spatial information | Use the same phrase in `_index.qmd`, `01-concepto-ide.qmd`, and `02-gobernanza.qmd`. |
| esqueleto geográfico | geographic backbone | The parcel and street layers supporting other themes in `03-gestion-operativa.qmd`. |
| aliadas estratégicas | strategic allies | The departments with the capacity and willingness to start. See `03-gestion-operativa.qmd`. |
| victorias tempranas | early wins | The early results that establish credibility in `03-gestion-operativa.qmd`. |
| obra de esquive | work that avoids existing utilities | The physical works designed around buried lines in `01-concepto-ide.qmd`. |
| capacitación en cascada | cascade training | The first trainees pass what they learn on to other staff. See `03-gestion-operativa.qmd`. |
| publicar o perecer | publish or perish | Retain the academic wording in `05-sostenibilidad.qmd` and its first footnote. |
| Lo que no se muestra, no existe | If no one sees it, it doesn’t exist | Use exactly this wording in the heading and the repeated maxim in `05-sostenibilidad.qmd`. |
| el dato del dato / datos acerca de los datos | data about data | Keep the same expression in the heading and the explanatory passage in `04-tecnologia.qmd`. |
| cédula de identidad del dato | the data’s ID card | The metadata metaphor for provenance and terms of use in `04-tecnologia.qmd`. |
| pasaporte del dato / pasaporte técnico | the data’s passport / technical passport | The distinct metadata metaphor for documentation that travels with the data. See `04-tecnologia.qmd`. |
| Nobleza obliga | To be fair | The author acknowledges the trade-off of hosted platforms in `04-tecnologia.qmd`. |
| mundo geo / mundillo geo / comunidad geo | geospatial world / geospatial world / geospatial community | Preserve the conversational register without inventing a nickname. See `_index.qmd`, `01-concepto-ide.qmd`, and `04-tecnologia.qmd`. |
| hoja de ruta | roadmap | Use in the subtitle and throughout the book. |
| soberanía territorial / soberanía tecnológica | control over their own territorial data / technological sovereignty | The first emphasizes municipal control through data and planning. The second emphasizes control over software, data, and infrastructure. See `_index.qmd` and `04-tecnologia.qmd`. |
| transferencia tecnológica / saber hacer / know-how | technology transfer / know-how / know-how | The book distinguishes formal transfer from practical knowledge. When it glosses *know-how* as *saber hacer*, express that as its practical sense. See `04-tecnologia.qmd`. |
| mecanismos de «ida y vuelta» de información | two-way data sharing | Departments get usable layers back when they share their own data. See `03-gestion-operativa.qmd`. |
| Peor que no tener un dato es tener un mal dato | The only thing worse than no data is bad data | Retain as the quoted maxim in `03-gestion-operativa.qmd`. |
| de la intuición a la evidencia | from intuition to evidence | Preserve the shift from perceptions to evidence in `01-concepto-ide.qmd`. |
| Pirámide Cognitiva de Gestión del Conocimiento | cognitive pyramid for knowledge management | The diagram’s four levels are data, information, knowledge, and wisdom. See `05-sostenibilidad.qmd`, `fig-5-4`. |

## Recurring formulas

| Spanish | English | Notes |
| --- | --- | --- |
| Fuente: elaboración propia. | Source: Author’s own work. | Use for captions crediting Gazaba directly. |
| Fuente: elaboración propia con asistencia de inteligencia artificial generativa (OpenIA). | Source: Created by the author with generative AI assistance (OpenAI). | Silently correct OpenIA. Keep the corresponding source attribution as given when it says Google or Google and OpenAI. |
| Fuente: Imagen generada con IA (Google). | Source: AI-generated image (Google). | Preserve the difference between AI-generated and author-created with assistance. See `04-tecnologia.qmd`. |
| Fuente: elaboración propia a partir de X. | Source: Adapted by the author from X. | Preserve links, source names, dates, and any more specific adaptation credit. See `01-concepto-ide.qmd`. |
| Fuente: elaboración propia con íconos de X. | Source: Created by the author using icons from X. | Preserve the link on the credit. See `03-gestion-operativa.qmd`. |
| Fuente: captura de pantalla de X. | Source: Screenshot from X. | Use *Screenshots from X* if the source is plural. Keep the named site or software and link. |
| Fuente: Página web de X. | Source: X website. | Keep the link on X. See `04-tecnologia.qmd`, `fig-4-8`. |
| Fuente: Logo oficial del proyecto. | Source: Official project logo. | See `04-tecnologia.qmd`, `fig-4-15`. |
| Fuente: traducción propia a partir de X con asistencia de inteligencia artificial generativa (OpenIA). | Source: Translated by the author from X with generative AI assistance (OpenAI). | This credits the author’s original adaptation. Preserve the linked source for `fig-5-5`. |
| Imágenes de SVGRepo / SVG Repo | Images from SVG Repo. | Standardize the displayed brand to *SVG Repo* and preserve the link. Retain *icons* where the source says *íconos*. |
| Véase X / Ver X | See X. | Keep any link, citation, or cross-reference syntax. Match the surrounding sentence punctuation. |
| Izq. / Cen. / Der. | Left / Center / Right | Use `Left:`, `Center:`, and `Right:` in captions, keeping the panel order. |
| Acceso Público / Acceso Restringido | Public access / Restricted access | Use these labels in `fig-4-11` glosses. Preserve the combined *Confidential/restricted* metadata label when used in prose. |

## Terms added during translation

The three translators proposed these while translating. Use them in every chapter.

| Spanish | English | Where |
| --- | --- | --- |
| dinámica demográfica | population change | `_index.qmd`, summary |
| tecnología libre | free and open technology | `_index.qmd`, About the author |
| teledetección | remote sensing | `_index.qmd`, About the author |
| mapeo colaborativo | collaborative mapping | `_index.qmd`, About the author |
| proceso / flujo de trabajo | workflow | `introduccion.qmd`; `01-concepto-ide.qmd`, The path to openness, consensus, and political commitment; `02-gobernanza.qmd`, Organizational models |
| institucionalidad / arquitectura institucional | institutional arrangements / organizational structure | `introduccion.qmd`; `02-gobernanza.qmd`, Deciding how to organize |
| decisión política | political decision for the choice to act; political commitment for the backing required to follow through | `introduccion.qmd`; `01-concepto-ide.qmd`, What is an SDI? and The path to openness, consensus, and political commitment |
| constancia | persistence | `introduccion.qmd`, final paragraph |
| consolidar / consolidación de una IDE | establish an SDI / become established in running prose | `introduccion.qmd`; `01-concepto-ide.qmd`, Data-driven decisions; `02-gobernanza.qmd`, The centralized model |
| capital humano / recurso humano | staff / staffing | `01-concepto-ide.qmd`, What is an SDI?; `02-gobernanza.qmd`, The centralized model and Choosing a model |
| flujos de información / flujo de datos | how information will flow / keep the data flowing | `01-concepto-ide.qmd`, What is an SDI?; `02-gobernanza.qmd`, Deciding how to organize |
| comunidades de práctica | communities of practice | `01-concepto-ide.qmd`, The four pillars of an SDI |
| en gabinete | at your desk / from the office | `01-concepto-ide.qmd`, Data-driven decisions and Pretexts for withholding data |
| densidad habitacional frentista | how densely homes are built along the street | `01-concepto-ide.qmd`, Data-driven decisions |
| secreto burocrático / secreto del servicio | bureaucratic secrecy / official secrecy | `01-concepto-ide.qmd`, “Data gatekeeping” and note 5 |
| asimetría de información | information asymmetry | `01-concepto-ide.qmd`, “Data gatekeeping” |
| cláusulas de reserva / excepciones | exemptions from disclosure, shortened to exemptions in context | `01-concepto-ide.qmd`, “Data gatekeeping” |
| presupuestos ejecutados | budget execution records | `01-concepto-ide.qmd`, “Data gatekeeping” |
| perfil de acceso / permiso de acceso | access profile / access permission | `01-concepto-ide.qmd`, Pretexts for withholding data; `02-gobernanza.qmd`, Choosing a model |
| tendido eléctrico / red eléctrica | power network | `01-concepto-ide.qmd`, Pretexts for withholding data |
| interferencias subterráneas | underground utility conflicts | `01-concepto-ide.qmd`, Pretexts for withholding data |
| depuración del dato | data cleaning, expressed as cleaning data | `02-gobernanza.qmd`, The centralized model |
| insumos alfanuméricos | alphanumeric records | `02-gobernanza.qmd`, The centralized model |
| base gráfica | underlying map data | `02-gobernanza.qmd`, The centralized model |
| madurez institucional | institutional maturity | `02-gobernanza.qmd`, The decentralized model |
| SIG web | web-based GIS | `02-gobernanza.qmd`, Choosing a model |
| ciudades intermedias | intermediate cities | `02-gobernanza.qmd`, The centralized model, note 2 |
| sistemas socio-técnicos | sociotechnical systems | `02-gobernanza.qmd`, Choosing a model, note 4 |
| capacidad operativa / capacidad técnica | operational capacity / technical capacity | `02-gobernanza.qmd`, Choosing a model and note 4 |
| respaldo político / respaldo gerencial | political backing / backing from senior management | `02-gobernanza.qmd`, The decentralized model and Sustaining, learning from, and adapting the model |
| red socio-técnica | sociotechnical network | Roles, users, and training |
| plataforma IDE | SDI platform | Roles, users, and training |
| cuadros técnicos y administrativos | technical and administrative staff | Roles, users, and training |
| redes de conocimiento entre pares | peer networks | Collaborative learning and peer networks |
| mapeo colaborativo / cartografía colaborativa | collaborative mapping | Collaborative learning and peer networks / Which data to start with |
| eje / eje temático | category / theme | Identifying and classifying municipal spatial data / Which data to start with |
| arbolado urbano | urban trees | Identifying and classifying municipal spatial data |
| material de calzada | road surface materials | Identifying and classifying municipal spatial data |
| centros de contención comunitaria | community support centers | Identifying and classifying municipal spatial data |
| áreas programáticas de cobertura sanitaria | areas served by health programs | Identifying and classifying municipal spatial data |
| equipamiento cultural | cultural facilities | Identifying and classifying municipal spatial data |
| puntos de nivelación | elevation benchmarks | Identifying and classifying municipal spatial data |
| señalización vial | road signs and markings | Identifying and classifying municipal spatial data |
| capa matriz / base territorial | base layer / spatial base | Which data to start with |
| predisposición política | political buy-in | Which data to start with |
| ficha técnica / ficha propia | specification | Feature catalog |
| sodio / haluro metálico / mercurio (lamp types) | Sodium / Metal halide / Mercury | Feature catalog, `tbl-3-2` |
| arteria / código de arteria | street / street code | Feature catalog, `tbl-3-2` / `04-tecnologia.qmd`, Local storage formats |
| superficies tributarias | taxable areas | Data quality control |
| análisis de cobertura | coverage analyses | Data quality control |
| rutina de auditoría automatizada | automated audit | Data quality control |
| base de datos de producción | production database | Data quality control |
| complemento | plugin | Desktop GIS |
| herramientas nativas | built-in tools | Metadata, or data about data / `03-gestion-operativa.qmd`, Data quality control |
| formatos vectoriales de edición | editable vector formats | What a GIS isn’t |
| obras públicas ejecutadas | completed public works | What a GIS isn’t |
| reclamos urbanos | complaints about city services | What a GIS isn’t |
| comercios habilitados | licensed businesses | What a GIS isn’t |
| zonificación tributaria | tax zones | What a GIS isn’t |
| sistemas informáticos verticales | department-specific applications | What a GIS isn’t |
| planilla de cálculo | spreadsheet | Local storage formats |
| tendido de la red de agua | layout of the water network | Metadata, or data about data |
| anteproyecto | preliminary design | Metadata, or data about data |
| trazabilidad | traceability (phrased as “keeping the data traceable”) | Metadata, or data about data |
| exenciones de responsabilidad | disclaimers of liability | `04-tecnologia.qmd` §4.3 |
| patrimonio geográfico / patrimonio de datos abiertos | geographic data assets / shared body of open data | `04-tecnologia.qmd` §§4.3, 4.5 |
| equipamiento comunitario / equipamientos de barrio | community facilities / neighborhood facilities. *Relevamientos de equipamiento* is *inventories of facilities*. | `04-tecnologia.qmd` §§4.3, 4.5–4.6 and `05-sostenibilidad.qmd` §5.1 |
| plaza | public square | `04-tecnologia.qmd` §§4.3, 4.5 |
| mapas / capas puntuales | point maps / point layers | `04-tecnologia.qmd` §4.3 |
| arquitectura servidora | server infrastructure | `04-tecnologia.qmd` §4.4 |
| quedar cautivo de un proveedor | get locked into a single technology vendor | `04-tecnologia.qmd` §4.4 |
| personal informático / equipo de sistemas | IT staff / IT team | `04-tecnologia.qmd` §§4.4, 4.6 |
| edición transaccional | transactional editing | `04-tecnologia.qmd` §4.4 |
| concurrencia entre secretarías | concurrent work across departments | `04-tecnologia.qmd` §4.4 |
| hosting web a medida | custom web hosting | `04-tecnologia.qmd` §4.4 |
| sostenibilidad / sustentabilidad | sustainability | `04-tecnologia.qmd` §4.4 and `05-sostenibilidad.qmd` |
| capa de compatibilidad | compatibility layer | `04-tecnologia.qmd` §4.5 |
| arbolado (urbano) | urban trees | `04-tecnologia.qmd` §4.6 and `05-sostenibilidad.qmd` §5.1 |
| profesorados | teacher training colleges | `05-sostenibilidad.qmd` §5.1 |
| capas de contexto | layers for context | `05-sostenibilidad.qmd` §5.1 |
| blindarse normativamente / blindar lo conquistado | legal protections / protect the progress already made | `05-sostenibilidad.qmd` §5.2 and “Securing legal standing” |
| legitimidad social | public legitimacy, or public support where the emphasis is on acceptance of data use | `05-sostenibilidad.qmd` §5.1 and “If no one sees it, it doesn’t exist” |
| gacetillas | press releases | `05-sostenibilidad.qmd`, “If no one sees it, it doesn’t exist” |
| conocimiento contextualizado a demanda | knowledge in context, on demand | `05-sostenibilidad.qmd`, “From SDI to geospatial knowledge” |
| agentes informáticos | software agents | `05-sostenibilidad.qmd`, “From SDI to geospatial knowledge” |
| APIs / API | application programming interfaces (APIs) / application programming interface (API) | `05-sostenibilidad.qmd`, “From SDI to geospatial knowledge” and `04-tecnologia.qmd` note 19 |
| análisis predictivo | predictive analytics | `05-sostenibilidad.qmd`, “From SDI to geospatial knowledge” |
| web semántica | Semantic Web | `05-sostenibilidad.qmd`, “From SDI to geospatial knowledge” and note 4 |

## Headings in book order

The English column gives the fixed wording. Copy heading markers and existing Quarto attributes from the source. The book title and summary heading come from the Spanish Quarto profile.

| Spanish | English | Notes |
| --- | --- | --- |
| Infraestructura de Datos Espaciales para Gobiernos Locales | Spatial Data Infrastructure for Local Governments | `_quarto-es.yml`, book title. Title case, since it is the book's title. |
| Hoja de ruta para los primeros pasos en la implementación de una IDE municipal | A Roadmap for Getting a Municipal SDI off the Ground | `_quarto-es.yml`, subtitle, in title case. The italic line that opens `_index.qmd` uses the same wording in sentence case. |
| Resumen | Summary | `_quarto-es.yml`, home title rendered by `index.qmd`. |
| Agradecimientos | Acknowledgments | `_index.qmd` · H2. |
| Dedicaciones | Dedication | `_index.qmd` · H2. |
| Revisores | Reviewers | `_index.qmd` · H2. |
| Sobre el autor | About the author | `_index.qmd` · H2. |
| Cafecito | Cafecito | `_index.qmd` · H2. |
| Licencia de uso | License | `_index.qmd` · H2. |
| Versión | Version | `_index.qmd` · H2. |
| Introducción | Introduction | `introduccion.qmd` · H1. |
| Aproximación al concepto de IDE | Understanding spatial data infrastructure | `01-concepto-ide.qmd` · H1. |
| ¿Qué es una IDE? | What is an SDI? | `01-concepto-ide.qmd` · H2. |
| Jerarquía de una IDE municipal | Where municipal SDIs fit in the hierarchy | `01-concepto-ide.qmd` · H2. |
| Los cuatro pilares de una IDE | The four pillars of an SDI | `01-concepto-ide.qmd` · H2. |
| Decisiones basadas en datos | Data-driven decisions | `01-concepto-ide.qmd` · H2. |
| El «oscurantismo del dato» | “Data gatekeeping” | `01-concepto-ide.qmd` · H2. |
| Las falsas excusas de la opacidad del dato | Pretexts for withholding data | `01-concepto-ide.qmd` · H3. |
| El camino hacia la apertura, el consenso y la decisión política | The path to openness, consensus, and political commitment | `01-concepto-ide.qmd` · H3. |
| El desafío de la gobernanza local | The challenge of local governance | `01-concepto-ide.qmd` · H2. |
| Modelo de gobernanza | Governance model | `02-gobernanza.qmd` · H1. |
| La decisión de organizarse | Deciding how to organize | `02-gobernanza.qmd` · H2. |
| Modelos de organización | Organizational models | `02-gobernanza.qmd` · H2. |
| El modelo centralizado | The centralized model | `02-gobernanza.qmd` · H3. |
| El modelo descentralizado | The decentralized model | `02-gobernanza.qmd` · H3. |
| Elección de un modelo | Choosing a model | `02-gobernanza.qmd` · H2. |
| Sostenibilidad, aprendizaje y evolución del modelo | Sustaining, learning from, and adapting the model | `02-gobernanza.qmd` · H2. |
| La gestión operativa | Day-to-day operations | `03-gestion-operativa.qmd` · H1. |
| Marco legal, consensos y capacitación | Legal framework, consensus, and training | `03-gestion-operativa.qmd` · H2. |
| Normas y acuerdos | Rules and agreements | `03-gestion-operativa.qmd` · H3. |
| Roles, usuarios y capacitación | Roles, users, and training | `03-gestion-operativa.qmd` · H3. |
| Aprendizaje colaborativo y redes de práctica | Collaborative learning and peer networks | `03-gestion-operativa.qmd` · H3. |
| Identificación y taxonomía de los datos territoriales | Identifying and classifying municipal spatial data | `03-gestion-operativa.qmd` · H2. |
| Los primeros datos | Which data to start with | `03-gestion-operativa.qmd` · H3. |
| Catálogo de Objetos Geográficos (COG) | Feature catalog | `03-gestion-operativa.qmd` · H3. |
| Control de calidad de los datos | Data quality control | `03-gestion-operativa.qmd` · H3. |
| Tecnología, estándares y despliegue | Technology, standards, and deployment | `04-tecnologia.qmd` · H1. |
| Cómo gestionar la información geoespacial | How to manage geospatial information | `04-tecnologia.qmd` · H2. |
| SIGs de escritorio | Desktop GIS | `04-tecnologia.qmd` · H3. |
| Qué no es un SIG | What a GIS isn’t | `04-tecnologia.qmd` · H3. |
| Visores geoespaciales | Geospatial viewers | `04-tecnologia.qmd` · standalone bold label. |
| Programas de Diseño Asistido por Computadora (CAD) | Computer-aided design (CAD) software | `04-tecnologia.qmd` · standalone bold label. |
| Desarrollos ad-hoc y sistemas estancos | One-off applications and isolated systems | `04-tecnologia.qmd` · standalone bold label. |
| Dónde y cómo almacenar la información geoespacial | Where and how to store geospatial information | `04-tecnologia.qmd` · H2. |
| Formatos de almacenamiento local | Local storage formats | `04-tecnologia.qmd` · H3. |
| Repositorio centralizado | Centralized repository | `04-tecnologia.qmd` · H3. |
| Marcos de referencia | Reference frames | `04-tecnologia.qmd` · H3. |
| Metadatos: el dato del dato | Metadata, or data about data | `04-tecnologia.qmd` · H3. |
| Marco legal y licencias de los datos | Legal framework and data licensing | `04-tecnologia.qmd` · H2. |
| Datos públicos y datos sensibles | Public and sensitive data | `04-tecnologia.qmd` · H3. |
| Licencias consolidadas | Established licenses | `04-tecnologia.qmd` · H3. |
| Creative Commons | Creative Commons | `04-tecnologia.qmd` · standalone bold label. |
| Open Data Commons | Open Data Commons | `04-tecnologia.qmd` · standalone bold label. |
| Licencia a medida | Custom license | `04-tecnologia.qmd` · standalone bold label. |
| Infraestructura geoespacial, stack tecnológico | Geospatial infrastructure and the technology stack | `04-tecnologia.qmd` · H2. |
| Servicios estandarizados | Standardized services | `04-tecnologia.qmd` · H3. |
| Stack empaquetado o modular | Integrated or modular stack | `04-tecnologia.qmd` · H3. |
| Stack en la nube | Cloud-hosted stack | `04-tecnologia.qmd` · H3. |
| Nubes estáticas | Static cloud hosting | `04-tecnologia.qmd` · H3. |
| Pensar la sustentabilidad | Planning for sustainability | `04-tecnologia.qmd` · H3. |
| OpenStreetMap como base de datos para una IDE | OpenStreetMap as a database for an SDI | `04-tecnologia.qmd` · H2. |
| Tecnologías de recolección de datos | Data collection tools | `04-tecnologia.qmd` · H2. |
| Sostenibilidad institucional | Institutional sustainability | `05-sostenibilidad.qmd` · H1. |
| Articulación institucional | Working with other institutions | `05-sostenibilidad.qmd` · H2. |
| Consolidación de una IDE | Putting the SDI on a lasting footing | `05-sostenibilidad.qmd` · H2. |
| Consolidación legal | Securing legal standing | `05-sostenibilidad.qmd` · H3. |
| Lo que no se muestra, no existe | If no one sees it, it doesn’t exist | `05-sostenibilidad.qmd` · H3. |
| De la IDE al Conocimiento Geoespacial | From SDI to geospatial knowledge | `05-sostenibilidad.qmd` · H3. |
| Palabras finales | Closing remarks | `palabras-finales.qmd` · H1. |
| Bibliografía | Bibliography | `referencias.qmd` · H1, generated bibliography. |
