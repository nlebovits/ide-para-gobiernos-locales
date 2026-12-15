# Figures with Spanish text

## Translated figures

These diagrams have a translated image in each edition, at
`images/<lang>/<figure>.png`. The edition's text points to that image,
and the figure gets no language note:

`fig-licencia`, `fig-1-1`, `fig-1-2`, `fig-1-3`, `fig-1-6`, `fig-2-1`, `fig-2-2`, `fig-3-1`, `fig-3-2`, `fig-3-3`, `fig-3-4`, `fig-4-4`, `fig-4-5`, `fig-4-6`, `fig-4-11`, `fig-4-12`, `fig-4-13`, `fig-4-16`, `fig-5-2`, `fig-5-4`, `fig-5-5`.

They were regenerated from the Spanish originals with an image
generation model, which kept the layout, icons, and colors and replaced
the text. Each one was checked label by label against the original by a
second reviewer.

## Figures that keep the Spanish image

For the other figures marked **Yes** below, mostly screenshots, the
edition keeps the Spanish image and adds the language note.

Add the figure language note for every **Yes** in the **Spanish text?** column. The panel letters indicate the order of the images in each Quarto figure. If any panel is marked **Yes**, add one note after the whole figure.

The last column records whether an English image would help readers follow the figure. For screenshots, general menus, browser tabs, search boxes, account controls, attribution links, and map place names are incidental unless the passage relies on them. The table identifies relevant exceptions, such as layer names, query controls, or metadata fields.

| Figure | Spanish text? | What the text says (short English gloss) | Needs an English version? |
| --- | --- | --- | --- |
| `fig-licencia` | Yes | Attribution-ShareAlike 4.0 International (CC BY-SA 4.0). | Yes, use the English license badge. |
| `fig-1-1` | Yes | An SDI connects technologies, institutional agreements, resources, policies, and rules and standards. | Yes |
| `fig-1-2` | Yes | SDIs and decisions at global, regional, national, provincial, municipal, and organizational levels. Data is simpler and less detailed near the top and more detailed toward the base. | Yes |
| `fig-1-3` | Yes | Interoperability connects four components. Political covers law, training, policies, and agreements. Technology covers hardware and software, shared language, rules, and standards. Geography covers services, metadata, and basic and fundamental geospatial data. The social component covers producers, providers, developers, users, and SDI communities. | Yes |
| `fig-1-4` | No | Wordless illustrations of locked files, a paper shredder, and a maze of filing cabinets. | No |
| `fig-1-5` | No | Wordless water-main repair cartoon. Water, electricity, and uncertainty are shown with symbols. | No |
| `fig-1-6` | Yes | Political decision and cross-departmental agreements. | Yes |
| `fig-2-1` | Yes | In the centralized model, the Cadastral Office, Public Works, and Revenue send raw data to the SDI office, which processes, integrates, and publishes a unified map. In the decentralized model, each department manages its own database and works with the SDI coordinator on training and metadata validation. Both show a web map viewer for municipal users. | Yes |
| `fig-2-2` | Yes | Choosing an SDI model. Political leadership can initiate it from the top down, or operational units can propose it from the bottom up. Centralization depends on institutional maturity and available resources. | Yes |
| `fig-3-1` | Yes | SDI coordinator/administrator, editing nodes, and internal data users. | Yes |
| `fig-3-2` | Yes | Urban planning and public services, health and social development, education and culture, public safety and risk management, economic activity and finance, geography and environment, mobility and transportation, and population and demographics. | Yes |
| `fig-3-3` | Yes | Layer 0 is the urban base (parcels, street centerlines, boundaries, localities, waterways, and terrain). Layer 1 covers public services. Layer 2 covers health and social well-being. Layer 3 covers socioeconomic, environmental, and fiscal data. The picture lists examples for each layer. | Yes |
| `fig-3-4` | Yes | Line self-intersection, polygon overlap and misaligned vertices, and missing or inconsistent attribute values. The table illustrates inconsistent ways of writing *sodium*. | Yes |
| `fig-4-1` | Yes | Province and local government are the two overlaid layers, with Argenmap IGN as the basemap. Browser-tree items, menus, and styling controls are incidental. | No. The caption identifies the layers. |
| `fig-4-2` (a) | No | The gvSIG screenshot uses English for the main interface and sample map legend. Sample attribute headers such as *Name* and *Type*, and local map labels, are incidental. | No |
| `fig-4-2` (b) | No | GeoLibre example with English labels for Manhattan building heights and NYC subway layers. | No |
| `fig-4-2` (c) | No | RustGIS globe and AI assistant screenshot, with English tools. Basemap labels are incidental. | No |
| `fig-4-3` | Yes | The displayed CAD file is an example parcel map, with a cadastral parcel layer. Drawing commands and the properties sidebar are incidental. | No. The caption identifies the parcel map and format. |
| `fig-4-4` | Yes | Municipal SDI as the source for Finance, the Cadastral Office, Private Construction, Electronic Case Files, and Resident Services. | Yes |
| `fig-4-5` | Yes | Shapefile uses several files, with a 2 GB limit and ten-character field names. GeoPackage uses one standard SQLite file without that 2 GB limit and can contain multiple layers, vector and raster data, and metadata. | Yes |
| `fig-4-6` | Yes | PostgreSQL is the relational database. PostGIS is its spatial extension. | Yes |
| `fig-4-7` | No | Wordless icon for looking up map metadata. | No |
| `fig-4-8` (a) | No | GeoNetwork catalog interface in English, with French result titles for elevation and surface models in Wallonia. | No |
| `fig-4-8` (b) | No | GeoNetwork map interface in English, with French sample layer and feature content, including live bike-share availability. | No |
| `fig-4-8` (c) | No | GeoNetwork metadata editor in English, with French sample metadata for Walloon aerial imagery. | No |
| `fig-4-9` | Yes | QGIS layer metadata tabs and fields, including Identification, Categories, Keywords, Access, Extent, Contact, Links, History, Validation, and Title and Abstract. Background menus and map styling controls are incidental. The window title shows QGIS 4.0, while the caption says 4.2. | Yes, capture the relevant QGIS version in English. |
| `fig-4-10` | Yes | INTA’s GeoNode metadata record covers the soils of Villa Mercedes, San Luis, at 1:100,000. It shows a summary, license status, date, keywords, attribution, and responsible party. Browser tabs and site navigation are incidental. | No. Keep the example of a real published record. |
| `fig-4-11` | Yes | Municipal database access. The restricted intranet holds social assistance records, debtors identified by national ID number (DNI), and health data. The public geoportal shows the base parcel layer, utility networks, and data aggregated by block. | Yes |
| `fig-4-12` | Yes | CC BY 4.0 is recommended for general open data. ODbL or ODC-BY is recommended for databases. | Yes |
| `fig-4-13` | Yes | Integrated GeoNode suite and a modular stack with a web map viewer, map server, metadata catalog, and spatial database. Product logos retain their names. | Yes |
| `fig-4-14` (a) | Yes | IDECOR’s *Mapas Córdoba* portal shows a featured map for Cruz Alta and examples such as Online Cadastre, Agricultural Information, and Cities. Search and account navigation are incidental. | No. Keep the original portal screenshot. |
| `fig-4-14` (b) | Yes | IDEBA viewer layer groups include cadastre, physical and social geography, hydrography, industry and services, territorial boundaries, geodetic networks, and transportation. Search and map controls are incidental. | No. Keep the original portal screenshot. |
| `fig-4-15` | No | GeoParquet logo. | No |
| `fig-4-16` | Yes | Time, supported by long-term public policy and a regulatory framework. | Yes |
| `fig-4-17` (a) | No | World map. Search, history, export, account controls, and attribution links are incidental. | No |
| `fig-4-17` (b) | No | Zoomed-in map of Buenos Aires and surrounding suburbs. Place names, general controls, and attribution links are incidental to showing the change in detail. | No |
| `fig-4-18` (a) | No | QGIS with an OpenStreetMap basemap centered on Rosario. General application menus and map place names are incidental. | No |
| `fig-4-18` (b) | Yes | The QuickOSM query dialog uses the `highway` key, with the map canvas extent defining the area to query. Background QGIS menus and toolbars are incidental. | Yes, capture the query dialog in English. |
| `fig-4-18` (c) | No | The output is the Rosario street layer. OSM tag values are already in their original form. The surrounding layer styling menus and settings are incidental. | No |
| `fig-4-19` (a) | Yes | iD’s feature editor shows a secondary road, name, one-way status, speed limit, lanes, surface, structure, and road reference. Site navigation is incidental. | Yes, capture the editor in English. |
| `fig-4-19` (b) | Yes | JOSM shows layers, tags and members, relations, and validation results. The selected road has a secondary highway tag. Standard menus and the aerial-image warning are incidental. | Yes, capture the editor in English. |
| `fig-4-20` | No | Paper-based capture versus digital collection. The digital form already uses English (*Asset ID*, *Location*, *Condition*). The small marks on the paper slips are incidental. | No |
| `fig-4-21` (a) | No | The ODK Patient Intake Form and submissions table are in English. | No |
| `fig-4-21` (b) | No | The KoboToolbox Health Needs Survey and results are in English. | No |
| `fig-4-22` (a) | No | The mobile beekeeping form and attachment controls are in English. | No |
| `fig-4-22` (b) | No | The mobile tree inventory and map tools are in English. Basemap labels are incidental. | No |
| `fig-4-23` | Yes | QField streetlight form with positive integer ID, lamp type (LED, sodium, other), operating status (operational, under maintenance, out of service), height in meters, GPS coordinates and accuracy, and a Save button. | Yes |
| `fig-5-1` | No | Wordless picture of utilities and public services becoming spatial data layers. | No |
| `fig-5-2` | Yes | Primary and secondary schools, universities and other postsecondary institutes, professional associations, industrial technical institutes, statistical institutes, and agricultural technical institutes. | Yes |
| `fig-5-3` | No | Wordless iceberg illustration. | No |
| `fig-5-4` | Yes | Data (facts, signals, or symbols), information (organized data), knowledge (contextualized information), and wisdom. Processing, understanding, and judgment move toward greater value, prediction, decisions, and action. | Yes |
| `fig-5-5` | Yes | UN-IGIF puzzle with nine pathways. Governance and institutions, policy and legal framework, finance, data, innovation, standards, partnerships, capacity and education, and communication and engagement. The small labels cover topics such as accountability, open data, predictive analytics, digital twins, and capacity building. Border labels connect the pathways to technology, decisions, development, applications, value, users, citizens, access, society, economy, and the environment. | Yes |
