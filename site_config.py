"""
What the website contains: its tabs, the figures on each tab (in order), their short titles and
captions, and the page text. `update_site.py` reads this file; edit here to add, remove or reorder
figures.

Each page's `figures` list holds a section heading, ("section", "Heading"[, "short introduction"]),
the computed "Why this El Niño stands out" list, ("differences",), or a figure,
(script, uses_downloads, short title, caption), where `uses_downloads` means the script accepts
--refresh to re-download its NOAA data.
"""

REPO_URL = "https://github.com/DylHahn/SCIL-ENSO"
SITE_URL = "https://dylhahn.github.io/SCIL-ENSO/"
AUTHOR = "Dylan Hahn"

EL_NINO_EXTRA = """<section class="note next">
  <h2>More on this El Niño</h2>
  <ul>
    <li><a href="surface/">Sea surface temperature</a>: the warm water spreading east, compared with 2023/2024,
      2015/2016, 1997/1998 and 1982/1983.</li>
    <li><a href="ocean/">Ocean heat below the surface</a>: the warm water stored in the upper 200 m, in 3D and by
      temperature layer.</li>
    <li><a href="kelvin/">Kelvin waves &amp; sea level</a>: the pulses of warm water that crossed the Pacific.</li>
    <li><a href="records/">Records &amp; forecasts</a>: how this event ranks, how well it was forecast, and global
      temperature.</li>
  </ul>
  <h2>What this means for Southern California</h2>
  <p>El Niño's effects reach California mainly through winter storms and coastal ocean temperatures. See
  <a href="socal/">Southern California heat</a> for this year's summer and marine heat, and
  <a href="socal-precip/">Southern California rainfall</a> for NOAA's winter outlook and what past strong El
  Niño winters brought.</p>
</section>"""

PAGES = [
    dict(
        key='el-nino', slug='', tab='Overview', group='El Niño 2026/2027',
        title='The 2026/2027 El Niño in historical context', kicker='El Niño 2026/2027 · Overview',
        h1='The 2026/2027 El Niño in historical context',
        lede="A strong El Niño is developing in the equatorial Pacific. This overview summarises how it compares "
             "with every El Niño since 1950 and what NOAA expects next; the other El Niño tabs look in detail at "
             "the sea surface, the ocean below it, Kelvin waves, and records and forecasts.",
        summary=True, explainer=True,
        figures=[
            ("section", 'Why this El Niño stands out',
             "The key findings, recomputed from the latest NOAA data at every update."),
            ("differences",),
            ("section", 'Compared with every El Niño since 1950',
             "How this event has developed compared with all 22 El Niño events since 1950, measured at the "
             "same point in the year."),
            ('anim_timeseries.py', True, 'Animation: development compared with every El Niño since 1950',
             "Monthly Niño 3.4, Niño 1+2 and upper-ocean anomalies for every El Niño since 1950, aligned by "
             "onset year and drawn month by month; the box in each panel ranks the current event against all "
             "past events at the same stage."),
            ('interactive_data.py', True, 'Interactive: explore every El Niño since 1950',
             "Choose a measure, then move across the chart to compare all events month by month; the bars rank "
             "every event at the selected month. Select any gray line, or use the menu, to highlight another "
             "event."),
            ("section", 'What comes next',
             "NOAA's official forecast for the coming months."),
            ('roni_vs_past_events.py', True, 'Event development vs. past very strong events',
             "Development of the 2026/2027 event in NOAA's Relative Oceanic Niño Index alongside the four "
             "strongest El Niño events since 1950, with NOAA's official forecast."),
        ],
        extra=EL_NINO_EXTRA,
        data=['Relative Oceanic Niño Index (RONI), outlook and strength probabilities: NOAA Climate Prediction Center',
              'ERSST v5 sea surface temperature: NOAA NCEI, via NOAA PSL',
              'NCEP GODAS ocean reanalysis: NOAA NCEP, via NOAA PSL'],
    ),
    dict(
        key='surface', slug='surface', tab='Sea Surface Temperature', group='El Niño 2026/2027',
        title='The 2026/2027 El Niño at the sea surface', kicker='El Niño 2026/2027 · Sea surface temperature',
        h1='Sea surface temperature: the 2026/2027 El Niño compared with past events',
        lede="El Niño begins with warm water spreading east along the equator. These figures show the sea surface "
             "across the tropical Pacific in 2026/2027, in 2023/2024 and in the very strong El Niños of 2015/2016, "
             "1997/1998 and 1982/1983.",
        figures=[
            ("section", 'The warm water spreading east'),
            ('anim_sst.py', True, 'Animation: sea surface temperature, 2026/2027 and past very strong events',
             "Animated month-by-month sea surface temperature across the tropical Pacific (NOAA OISST, 0.25°), "
             "from January of each El Niño's first year to December of the next, for 2026/2027, 2023/2024, "
             "2015/2016, 1997/1998, 1982/1983 and the 1991–2020 normal, with the Niño 3.4 average for each."),
            ('surface_comparison.py', True, 'Sea surface temperature by event',
             "Tropical Pacific sea surface temperature in the same month of 2026 and of each past strong El Niño year, with "
             "Niño 3.4 and tropical-mean anomalies."),
            ("section", 'Along the equator and by region'),
            ('nino_regions.py', True, 'Warming across the Niño regions',
             "Location of the four Niño regions and their monthly anomalies, showing where along the equator the "
             "warming is concentrated."),
            ('el_nino_type.py', True, 'Eastern Pacific or Central Pacific El Niño?',
             "Two indices that separate warming near South America (Eastern Pacific type) from warming near the "
             "date line (Central Pacific type), for 2026/2027 and four past strong events, and every El Niño since "
             "1950 at its peak."),
            ('hovmoller_sst.py', True, 'Equatorial SST evolution (Hovmöller)',
             "Sea surface temperature along the equator, month by month (rows, top to bottom) and from the "
             "western Pacific to South America (left to right), for 2026/2027 and four past strong events."),
        ],
        extra="",
        data=['OISST v2.1 and ERSST v5 sea surface temperature: NOAA NCEI, via NOAA PSL',
              'Monthly Niño region indices (OISST v2.1): NOAA Climate Prediction Center',
              'NOAAGlobalTemp v6: NOAA NCEI'],
    ),
    dict(
        key='ocean', slug='ocean', tab='Ocean Heat Below the Surface', group='El Niño 2026/2027',
        title='The 2026/2027 El Niño below the surface', kicker='El Niño 2026/2027 · Ocean heat below the surface',
        h1='Ocean heat below the surface: the warm water behind the 2026/2027 El Niño',
        lede="Most of an El Niño's heat is stored below the sea surface. These figures follow the warm water in "
             "the upper 200 metres of the equatorial Pacific, in 3D, by temperature layer and along the equator, "
             "using NOAA's ocean reanalysis.",
        figures=[
            ("section", 'The warm layer in 3D',
             "Rotatable and animated 3D views of the upper ocean."),
            ('anim_3d.py', False, 'Animation: the tropical Pacific in 3D',
             "Rotating 3D view of the tropical Pacific in a normal year and in 2026/2027: the top surface is the "
             "temperature at 5 m and the lower surface the base of the warm layer (the 20 °C isotherm), from "
             "January 2026 to the latest month."),
            ('interactive_3d_data.py', False, 'Interactive 3D: warm layer, temperature layers and hottest water',
             "Rotate and zoom a 3D model of the tropical Pacific for 2026/2027, 2023/2024, 2015/2016, 1997/1998, 1982/1983 "
             "or the 1991–2020 normal, month by month. Warm layer: the sea surface above the base of the warm "
             "layer (20 °C). Temperature layers: the ocean cut open along the equator, showing temperature to 205 m "
             "with the 20, 24, 26 and 28 °C isotherms. Hottest water: the volume of water above 28 and 29 °C, with "
             "its normal extent along the equator for comparison."),
            ("section", 'Warm water building up',
             "How much warm water is stored in the equatorial Pacific, and how much of it is the hottest "
             "water, above 28 °C."),
            ('warm_water_before_onset.py', True, 'Warm water stored before each El Niño began',
             "NOAA PMEL's equatorial warm water volume in the six months before every El Niño since 1980 began, and "
             "month by month from 18 months before to 12 months after."),
            ('anim_warm_water.py', False, 'Animation: warm water moving across the Pacific',
             "Animated maps of the depth of the 20 °C isotherm (the thickness of the warm upper layer) from "
             "January of each El Niño's first year to December of the next, for 2026/2027, 2023/2024, 2015/2016, "
             "1997/1998, 1982/1983 and the 1991–2020 normal, with the equatorial warm water volume (5°S–5°N) and its "
             "departure from normal."),
            ('anim_warm_layers.py', False, 'Animation: layers of warm water',
             "Equatorial sections coloured by temperature layer (20–24, 24–26, 26–28, 28–29 and above 29 °C) for "
             "2026/2027, 2023/2024, 2015/2016, 1997/1998, 1982/1983 and the 1991–2020 normal, with the volume of water in "
             "each layer between 5°S and 5°N, from January of each El Niño's first year to December of the next."),
            ("section", 'Along the equator',
             "Heat in the upper ocean along the equator, month by month, from Asia to South America."),
            ('hovmoller_upper_ocean.py', False, 'Upper-ocean heat content (Hovmöller)',
             "Average temperature of the upper 200 m along the equator, month by month (rows, top to bottom) and "
             "from the western Pacific to South America (left to right), for 2026/2027 and four past strong events; warm water "
             "spreading east beneath the surface marks Kelvin waves."),
        ],
        extra="",
        data=['NCEP GODAS ocean reanalysis: NOAA NCEP, via NOAA PSL'],
    ),
    dict(
        key='kelvin', slug='kelvin', tab='Kelvin Waves & Sea Level', group='El Niño 2026/2027',
        title='Kelvin waves and sea level', kicker='El Niño 2026/2027 · Kelvin waves & sea level',
        h1='Kelvin waves and sea level: the pulses that carried the warm water east',
        lede="Bursts of westerly wind send pulses of warm water east along the equator. Each raises sea level by a "
             "few centimetres, so daily satellite sea level shows every wave crossing the Pacific and the warm "
             "water piling up near South America; tide gauges then follow the waves up the coast to Washington.",
        figures=[
            ("section", 'The wind bursts',
             "Short bursts of westerly wind along the equator set off the Kelvin waves."),
            ('hovmoller_winds.py', True, 'Westerly wind bursts along the equator (Hovmöller)',
             "Daily surface wind along the equator compared with normal, from October of the year before each El "
             "Niño to January after its first year, for 2026/2027, 2023/2024, 2015/2016 and 1997/1998: red streaks "
             "are westerly wind bursts."),
            ("section", 'The Kelvin waves',
             "Each burst sends a pulse of warm water east, visible as a rise in sea level."),
            ('anim_kelvin.py', True, 'Animation: Kelvin waves',
             "Every Kelvin wave since October 2025 traced in daily satellite sea level along the equator: each "
             "pulse raises sea level by a few centimetres as it crosses the Pacific."),
            ('kelvin_speeds.py', True, 'How fast the Kelvin waves crossed the Pacific',
             "The speed of every Kelvin wave traced in satellite sea level since 2017, and the days each took to "
             "cross from 150°E to 95°W, against the ENSO state at the time."),
            ('hovmoller_kelvin_events.py', True, 'Kelvin waves in four El Niños (horizontal Hovmöller)',
             "Daily buoy measurements along the equator for 2026/2027, 2023/2024, 2015/2016 and 1997/1998, with time "
             "running left to right, so each Kelvin wave is a streak rising to the right. Buttons switch between "
             "warm-layer depth, buoy surface height and satellite sea level, and between the Kelvin-wave signal and "
             "its rate of change."),
            ('kelvin_variables.py', True, 'Animation: the 2026 Kelvin waves in five variables',
             "The Kelvin-wave signal in satellite sea level, warm-layer depth, sea surface temperature, sea surface "
             "salinity and east–west wind along the equator since October 2025, with the traced Kelvin waves drawn "
             "over each."),
            ('interactive_sealevel_data.py', True, 'Interactive 3D: sea level and Kelvin waves',
             "Daily satellite sea level height (SSH) across the tropical Pacific as a 3D landscape you can "
             "rotate, from October 2025 to the latest day: the rise as warm water piles up, or the Kelvin-wave "
             "signal alone."),
            ("section", 'Along the coast from Ecuador to Washington',
             "When a Kelvin wave reaches South America, part of it turns north and south along the coast."),
            ('coastal_sea_level.py', True, 'Coastal sea level from Ecuador to Washington',
             "Daily tide-gauge sea level along the Pacific coast of the Americas, from Peru and Ecuador to Neah Bay, "
             "Washington, for 2026/2027, 2023/2024, 2015/2016 and 1997/1998."),
            ('coastal_kelvin_signal.py', True, 'Animation: satellite sea level at each tide gauge',
             "Daily satellite sea level height (SSH) around each tide gauge from Ecuador to Washington since October "
             "2025, as an animated map, with the SSH near the gauge and its Kelvin-wave signal drawn day by day; one "
             "button per gauge."),
        ],
        extra="",
        data=['Daily satellite sea level (blended altimetry): NOAA NESDIS, via NOAA CoastWatch ERDDAP',
              'Daily surface winds (Blended Sea Winds v2): NOAA NCEI; gaps filled with CCMP v2.1 (Remote Sensing Systems)',
              'Daily tide-gauge sea level: University of Hawaii Sea Level Center',
              'Relative Oceanic Niño Index (RONI): NOAA Climate Prediction Center'],
    ),
    dict(
        key='records', slug='records', tab='Records', group='El Niño 2026/2027',
        title='Records', kicker='El Niño 2026/2027 · Records',
        h1='Records: how the 2026/2027 El Niño ranks among every El Niño since 1950',
        lede="Where this event ranks among every El Niño since 1950 by peak strength, duration and accumulated "
             "intensity, completed with NOAA's forecast for the months still to come.",
        figures=[
            ('event_ranking.py', True, 'Ranking of El Niño events since 1950',
             "El Niño events since 1950 ranked by peak strength, duration and accumulated intensity, with the "
             "current event completed by NOAA's median forecast."),
        ],
        extra="",
        data=['Relative Oceanic Niño Index (RONI) and outlook: NOAA Climate Prediction Center'],
    ),
    dict(
        key="socal-heat", slug="socal", tab="Heat & Coast", group="Southern California",
        title="Southern California Heat and Coast", kicker="Southern California Heat and Coast",
        h1="Southern California heat and coast",
        lede="How the summer of 2026 compared with past summers in Southern California, at weather stations and in "
             "the coastal ocean, where marine heatwaves have spread from Peru to California, and how high the tides "
             "are running along the San Diego coast.",
        figures=[
            ('socal_station_heat.py', True, 'Warm nights and hot days by station',
             "Station counts of warm nights (≥ 65 °F) and hot days (≥ 90 °F) each summer since 1950 at Los "
             "Angeles, San Diego, the Inland Empire and Santa Barbara."),
            ('socal_marine_heat.py', True, 'Marine heat in the Southern California Bight',
             "Daily sea surface temperature and marine heatwave days in the Southern California Bight since 1982 "
             "(NOAA OISST), with 2026 compared with 1997 and 2015."),
            ('anim_marine_heatwaves.py', True, 'Animation: marine heatwaves from California to Peru',
             "Daily marine heatwave category (I Moderate to IV Extreme) across the eastern Pacific from 25°S to "
             "45°N since January 2026 (NOAA OISST), with the share of the coastal waters off Southern California "
             "and off Ecuador and Peru in each category."),
            ('socal_high_tides.py', True, 'High tides and minor coastal flooding at San Diego',
             "Daily highest water at the NOAA San Diego tide gauge this season, predicted high tides for the "
             "coming weeks, and days at or above NOAA's minor flooding level each season since 1950."),
        ],
        extra="""<section class="note">
  <h2>El Niño and wildfire</h2>
  <p>The influence of El Niño on Southern California wildfire is indirect. Above-normal winter precipitation
  typically reduces fire activity during the wet season but increases the growth of grasses and fine fuels, which
  cure during the following summer and autumn and can elevate the potential for rapidly spreading grass fires.
  There is no robust relationship between ENSO and Santa Ana wind events, which drive the largest autumn fires.
  Fire danger on a given day depends on wind, humidity and fuel moisture; official fire-weather products should
  be used for decisions.</p>
  <h2>Official forecasts and warnings</h2>
  <ul>
    <li>Day-to-day weather, heat and Red Flag (fire weather) warnings:
      <a href="https://www.weather.gov/lox/">NWS Los Angeles/Oxnard</a> ·
      <a href="https://www.weather.gov/sgx/">NWS San Diego</a></li>
    <li>Wildfire outlooks for Southern California:
      <a href="https://gacc.nifc.gov/oscc/predictive/outlooks/">Predictive Services, South Ops</a></li>
    <li>Active fires and evacuations: <a href="https://www.fire.ca.gov/incidents">CAL FIRE incidents</a></li>
    <li>Heat safety: <a href="https://www.weather.gov/safety/heat">National Weather Service</a></li>
    <li>Coastal flood advisories: <a href="https://www.weather.gov/sgx/">NWS San Diego</a> ·
      high-tide flooding outlooks: <a href="https://tidesandcurrents.noaa.gov/high-tide-flooding/">NOAA Tides and Currents</a></li>
  </ul>
</section>""",
        data=["Daily station records (GHCN-Daily): NOAA NCEI",
              "Daily sea surface temperature (OISST v2.1): NOAA NCEI, via NOAA CoastWatch ERDDAP and NOAA PSL",
              "Tide gauge water levels, predictions and flood levels: NOAA CO-OPS (Tides and Currents)",
              "Relative Oceanic Niño Index (RONI): NOAA Climate Prediction Center"],
    ),
    dict(
        key="socal-precip", slug="socal-precip", tab="Rainfall", group="Southern California",
        title="Southern California Precipitation", kicker="Southern California Precipitation",
        h1="Southern California precipitation and El Niño",
        lede="Rain so far this season, NOAA's seasonal precipitation outlook for the coming winter, how El Niño "
             "reaches Southern California through tropical rain and the Pacific jet stream, and the precipitation "
             "Southern California received during past strong El Niño winters, region-wide and at individual "
             "stations.",
        figures=[
            ("socal_rain_so_far.py", True, "Rain so far this season",
             "Rain since 1 October at Los Angeles and San Diego this season, against the 1991–2020 normal and the "
             "very strong El Niño winters of 1982/1983, 1997/1998 and 2015/2016."),
            ("anim_rain_race.py", True, "Animation: rain season race",
             "Rain since 1 October at Los Angeles and San Diego drawn day by day to 31 May, for this season, the "
             "very strong El Niño winters of 1982/1983, 1997/1998 and 2015/2016, and the 1991–2020 normal."),
            ("socal_precip_outlook.py", True, "NOAA seasonal precipitation outlook",
             "NOAA Climate Prediction Center probability of above-, near- or below-normal precipitation for "
             "Southern California, with season-by-season values for Los Angeles."),
            ("anim_tropical_rain.py", True, "Animation: where the tropical Pacific rains",
             "30-day mean rain over the tropical Indian and Pacific Oceans since March 2026 (NOAA CPC CMORPH), "
             "against the same dates in 2015 and the 1991–2020 normal, with rain in the Niño 3.4 region."),
            ("anim_jet_stream.py", True, "Animation: the Pacific jet stream in El Niño winters",
             "30-day mean wind speed about 12 km up over the North Pacific, October to March, for this winter, "
             "1997/1998, 2015/2016 and the 1991–2020 normal, with the speed above Southern California."),
            ("socal_precip_el_nino_winters.py", True, "Precipitation in strong El Niño winters",
             "November–March precipitation across Southern California during the strong El Niño winters since "
             "1951 (NOAA nClimGrid, ~5 km), and the regional total for every winter."),
            ("socal_station_precip.py", True, "Station precipitation by ENSO phase",
             "Water-year precipitation by ENSO phase at Los Angeles, San Diego, Lake Elsinore and Santa Barbara, "
             "1951 to present."),
        ],
        extra="""<section class="note">
  <h2>Interpreting El Niño and Southern California rainfall</h2>
  <p>Strong El Niño winters have usually, but not always, brought above-normal precipitation to Southern
  California; the very strong 2015/2016 event was drier than normal. Heavy rain on recently burned slopes raises the
  risk of flooding and debris flows. Seasonal outlooks give probabilities for a whole season and are not forecasts
  of individual storms.</p>
  <h2>Official forecasts and warnings</h2>
  <ul>
    <li>Storm, flood and flash-flood forecasts and warnings:
      <a href="https://www.weather.gov/lox/">NWS Los Angeles/Oxnard</a> ·
      <a href="https://www.weather.gov/sgx/">NWS San Diego</a></li>
    <li>Seasonal outlook maps for the whole US:
      <a href="https://www.cpc.ncep.noaa.gov/products/predictions/long_range/seasonal.php">NOAA Climate Prediction Center</a></li>
  </ul>
</section>""",
        data=["Gridded monthly precipitation (nClimGrid) and daily station records (GHCN-Daily): NOAA NCEI",
              "Satellite rain estimates (CMORPH): NOAA CPC and NCEI; normal rain (GPCP v2.3): NOAA PSL",
              "Upper-level winds: NCEP/NCAR Reanalysis 1 (NOAA PSL) and NCEP GFS analyses (NOAA Open Data "
              "Dissemination)",
              "Official 3-month precipitation outlooks: NOAA Climate Prediction Center",
              "Relative Oceanic Niño Index (RONI): NOAA Climate Prediction Center"],
    ),
    dict(
        key="methods", slug="methods", tab="Methods & Data", group="About",
        title="Methods and data", kicker="Methods & data",
        h1="Methods and data",
        lede="Data sources, definitions and methods behind every figure on this site, with known limitations.",
        figures=[],
        extra="",            # filled from methods.html by update_site.py
        data=[],
    ),
]


# ---------------------------------------------------------------------------------------------
# Per-figure reading aids, keyed by script. `takeaway` is shown in bold above the caption and
# `how` in a collapsible "How to read this figure" note. Takeaways describe the current data:
# re-read them at each monthly update.
# ---------------------------------------------------------------------------------------------
FIGURE_NOTES = {
    "anim_timeseries.py": dict(
        takeaway="At the latest month, 2026/2027 is warmer than every El Niño since 1950 at the same stage, both at the "
                 "surface and in the upper ocean.",
        how="Each line is one El Niño. The horizontal axis runs from January of the year the event began to December "
            "of the following year; the vertical axis shows how much warmer than normal the water was. A line above the "
            "others at a given month means that event was further developed at that point in the year."),
    "interactive_data.py": dict(
        takeaway="Pick a measure and a month to see where 2026/2027 ranks among every El Niño since 1950."),
    "anim_sst.py": dict(
        takeaway="Water warmer than 28 °C, normally confined to the western Pacific, now reaches farther east along "
                 "the equator than in 2023/2024, 2015/2016, 1997/1998 or 1982/1983 at the same point in the year.",
        how="Each map shows the actual sea surface temperature for one month. Red and dark red are warmer than about "
            "28 °C (inside the black line), warm enough to fuel heavy tropical rainfall. Compare each year with the "
            "Normal panel at the bottom: during El Niño the warm area spreads east toward South America."),
    "anim_warm_layers.py": dict(
        takeaway="The hottest water has grown the most: the volume warmer than 28 °C is far above normal and above "
                 "2023/2024, 2015/2016, 1997/1998 and 1982/1983 at the same stage.",
        how="Each slice runs along the equator from Asia (left) to South America (right) and from 5 m down to 200 m. "
            "Colours mark temperature layers, from below 20 °C (dark blue) to above 29 °C (dark red); compare each "
            "year with the Normal panel at the bottom to see how much deeper and farther east the warm layers reach. "
            "The bar beside each slice adds up the volume in each layer, warmest on the left."),
    "anim_kelvin.py": dict(
        takeaway="A series of Kelvin waves has carried warm water from the western Pacific to South America since "
                 "late 2025, each one adding to the warm layer in the east.",
        how="Top: sea level height (SSH) along the equator on the day shown, rising in the east as warm water piles up. "
            "Bottom: the Kelvin-wave signal day by day, with time running down the page, so each "
            "wave is a red streak slanting down to the right. White dashed lines trace each wave once it has "
            "crossed the Pacific. Use the cm and inches buttons above the figure to switch units."),
    "interactive_sealevel_data.py": dict(
        takeaway="Sea level along the equator in the eastern Pacific has risen by about 40 cm (16 in) since mid-2025 as warm "
                 "water piled up; switch to the Kelvin-wave signal to watch the individual waves roll east.",
        how="Load the view, then drag to rotate and use + and − to zoom; the angle you choose is kept while the days "
            "play. Sea level height (SSH) shows the full rise; Kelvin-wave signal removes the slow build-up so that the "
            "waves stand out as red ridges travelling from left to right along the equator. The cm and inches "
            "buttons switch the units."),
    "anim_sealevel_3d.py": dict(
        takeaway="Sea level along the equator in the eastern Pacific has risen by about 40 cm (16 in) since mid-2025 as warm "
                 "water piled up, with Kelvin-wave ridges arriving one after another.",
        how="The landscape is the tropical Pacific seen from the south, with Asia to the left and South America to "
            "the right; its height and colour are the sea level anomaly. Watch the red ridge along the equator: "
            "bumps that move from left to right are Kelvin waves, and the ridge grows as warm water accumulates in "
            "the east."),
    "anim_upper_ocean.py": dict(
        takeaway="In 2026/2027 the 20 °C line is nearly flat across the Pacific: the cold water that normally lies close "
                 "to the surface in the east has been pushed down.",
        how="Each panel is a vertical slice through the ocean along the equator, from Asia (left) to South America "
            "(right) and from the surface (top) to 200 m depth (bottom). Warm colours above the black line are the "
            "warm upper layer. Normally the line rises toward the east; during El Niño it flattens."),
    "anim_3d.py": dict(
        takeaway="In a normal year the warm layer is thin near South America; in 2026/2027 it has thickened there, so "
                 "the cold water that normally cools the eastern Pacific stays far below the surface.",
        how="Each block is the tropical Pacific seen from the south-east, with Asia at the far left and South "
            "America at the right. The coloured lower surface is the base of the warm layer: red where it lies deep, "
            "blue where it is close to the surface. The thin top sheet is the sea surface temperature."),
    "interactive_3d_data.py": dict(
        takeaway="Switch to Hottest water: in 2026/2027 the water above 28 °C reaches much deeper and much farther east "
                 "along the equator than normal (dashed line).",
        how="Load the view, then drag to rotate and use + and − to zoom; the angle you choose is kept while the "
            "months play. Choose a view and a year above the model, and use the slider or play button to move "
            "through the months. The opacity sliders below fade or hide each layer, so you can look inside."),
    "anim_warm_water.py": dict(
        takeaway="More warm water is stored along the equator in 2026/2027 than at the same stage of 2023/2024, 2015/2016, "
                 "1997/1998 or 1982/1983.",
        how="Each map shows how far below the surface the warm upper layer reaches (the depth of the 20 °C "
            "isotherm). Dark red means warm water extends deep; blue means the warm layer is thin. Watch the band "
            "between the dashed lines: during El Niño the red area spreads east along the equator."),
    "roni_vs_past_events.py": dict(
        takeaway="NOAA's December outlook puts the middle estimate of this event's peak about level with 1997/1998 and "
                 "2015/2016 and just below 1982/1983, the strongest El Niño since 1950; its range includes both a "
                 "weaker peak and a new record."),
    "forecast_verification.py": dict(
        takeaway="NOAA's confidence in a very strong peak has risen with every forecast issued since April 2026."),
    "surface_comparison.py": dict(
        takeaway="In the same month, 2026/2027 is warmer than past very strong events both in the Niño 3.4 region and "
                 "across the tropical Pacific as a whole."),
    "subsurface_comparison.py": dict(
        takeaway="The upper ocean holds far more extra heat in 2026/2027 than in any past very strong event at the same "
                 "stage.",
        how="Each panel is a vertical slice along the equator, from Asia (left) to South America (right), down to "
            "200 m. Colours show how much warmer (red) or cooler (blue) than normal the water is."),
    "hovmoller_winds.py": dict(
        takeaway="From June to September 2026 the wind over the central Pacific was more westerly than normal on "
                 "almost every day, by 4.5 m/s on average: a larger weakening of the trade winds than in "
                 "1997 (3.8 m/s), 2015 (2.9 m/s) or 2023 (0.4 m/s) over the same months.",
        how="Time runs down the page, one row per day, from October of the year before each El Niño; position runs "
            "left to right from the western Pacific to South America. Red streaks are westerly wind bursts: spells of "
            "wind blowing toward South America, against the usual trade winds. Each strong burst is followed by a "
            "Kelvin wave in the figures below."),
    "hovmoller_kelvin_events.py": dict(
        takeaway="The Kelvin waves of 1997 were the largest of these four events: from January to October the signal in "
                 "the depth of the warm layer reached 31 m, against 25 m in 2015, 23 m in 2026 and 20 m in 2023, when "
                 "several eastern buoys were missing. At its fastest, the warm layer deepened by about 5–6 m per day in "
                 "every event.",
        how="Each row is one El Niño. Time runs left to right and longitude runs up the page, so a Kelvin wave moving east "
            "is a streak rising to the right; a steeper streak is a faster wave. In the signal views, red means deeper "
            "or higher than the 91-day average and blue means shallower or lower. In the rate-of-change views, red means "
            "rising or deepening and blue means falling or shoaling, with stronger colours for faster changes, so a "
            "wave's front is red and the water behind its peak is blue. Dark blocks are periods without buoy data. The "
            "satellite views have no such gaps from 2015 onward; their 1997/1998 row uses buoy surface height, because "
            "there is no daily satellite record for it here, and looks smoother because it has only 8 points across "
            "the Pacific."),
    "kelvin_variables.py": dict(
        takeaway="The 2026 waves are clearest in sea level and the depth of the warm layer. Bursts of westerly wind near "
                 "165°E line up with the start of waves 1 to 3, while the waves leave only a weak mark on sea surface "
                 "temperature and salinity: where a wave raises sea level the surface tends to be slightly fresher, "
                 "but rain and evaporation change salinity as much as the waves do.",
        how="Each row is one variable, with time running left to right and longitude running up the page. Each variable is "
            "shown as its departure from its own 91-day average, so red means above that average. The dashed lines "
            "are the Kelvin waves traced in satellite sea level, drawn at the same place in every row, so you can "
            "check whether each variable changes as a wave passes. Press play to watch the rows fill in day by day: a "
            "burst of westerly wind in the bottom row is followed by a wave rising through sea level and the warm "
            "layer."),
    "kelvin_speeds.py": dict(
        takeaway="The 2026 Kelvin waves were not unusually fast: they crossed at a median of 2.8 m/s, about 52 days "
                 "from 150°E to 95°W, the same as the median of all clear waves since 2017.",
        how="Each dot is one Kelvin wave, placed at the date it was halfway across and at its speed; the right-hand "
            "axis gives the same speed as days to cross. Bigger dots raised sea level more; the bars show how "
            "precisely each speed is known. The grey band is the speed theory predicts for the fastest type of "
            "Kelvin wave; red and blue shading mark El Niño and La Niña."),
    "coastal_sea_level.py": dict(
        takeaway="Coastal sea level rose first near the equator, in Ecuador and Costa Rica from mid-2026; by October the rise had "
                 "reached San Diego and San Francisco, while Oregon and Washington stayed closer to normal. In 1997 the "
                 "northern coast rose from the middle of the year.",
        how="Each row is one tide gauge, from Peru at the bottom to Washington at the top (numbered on the map); "
            "time runs from left to right. Red is higher sea level than normal. A rise that appears first in the "
            "lower rows and later in the upper rows is a wave travelling north along the coast. Grey rows had no "
            "working gauge at the time."),
    "anim_coastal_sea_level.py": dict(
        takeaway="Sea level along the coast rose first near the equator, in Ecuador and Costa Rica from May 2026, "
                 "and later and less in California; Oregon and Washington have barely risen so far.",
        how="Top: sea level at each tide gauge on the day shown, from Ecuador (left) to Washington (right). Bottom: "
            "the same day by day, with time running down the page, so a rise that travels north along the coast is "
            "a streak slanting down to the right. The map colours each gauge by its sea level on the day shown; "
            "the numbers match the columns."),
    "coastal_kelvin_signal.py": dict(
        takeaway="Satellite sea level is now well above normal along the whole coast, highest off Ecuador and Costa Rica and "
                 "lower toward Washington; off California the rise appears as a band of high water hugging the shore, "
                 "the signature of a coastally trapped wave.",
        how="Choose a tide gauge with the buttons above the figure; they are numbered from south to north. The map "
            "shows satellite sea level height (SSH) around the gauge (white star) day by day: a coastal Kelvin wave "
            "appears as a band of red along the shore. Below, the SSH at the satellite points nearest the gauge out "
            "at sea (black circles), its Kelvin-wave signal (SSH minus its 91-day average), so each passing wave "
            "stands out as a peak, and the rate of change of that signal in centimetres per day: red while sea level "
            "is rising and blue while it is falling, with larger values for a faster rise. Dashed lines appear as the numbered equatorial Kelvin waves of Figure 2 reach "
            "95°W; a coastal peak soon after may be that wave arriving."),
    "anim_marine_heatwaves.py": dict(
        takeaway="Marine heatwaves spread along the coast as the El Niño grew: by early December 2026 the whole "
                 "coastal ocean off Ecuador and Peru, and most of the waters off Southern California and northern "
                 "Baja, were in a marine heatwave.",
        how="Colours show the category of marine heatwave on each day: the more times the water exceeds its usual "
            "range for that time of year, the higher the category. Light grey-blue is ocean with no heatwave. The "
            "charts on the right show how much of each coastal box (A and B on the map) was in each category as "
            "the year went on."),
    "el_nino_type.py": dict(
        takeaway="So far 2026/2027 is a clear Eastern Pacific El Niño, like 1997/1998 and 1982/1983: the warming is "
                 "centred near South America, while the central Pacific is close to normal.",
        how="Orange shows warming near South America, blue warming near the date line. In the lower chart each dot "
            "is one El Niño at its peak: dots high and to the left warmed mostly in the east; dots below the dashed "
            "line warmed mostly in the central Pacific."),
    "warm_water_before_onset.py": dict(
        takeaway="2026/2027 began with more warm water stored along the equator than most El Niños; the store kept growing after "
                 "onset to a peak above any past El Niño, and has since begun to drain, as it does once an event is under way.",
        how="Top: one bar per El Niño since 1980, showing how much more warm water than normal was stored in the "
            "six months before it began. Bottom: the same measure month by month, with every event lined up on the "
            "month it began (dashed line). Warm water normally drains away once an El Niño is under way."),
    "hovmoller_sst.py": dict(
        takeaway="Surface warming in the eastern Pacific is stronger in 2026/2027 than at the same time in any past very "
                 "strong event.",
        how="Time runs down the page, one row per month; position runs left to right from the western Pacific to "
            "South America. Red marks warmer-than-normal water. Warmth that slants down and to the right is moving "
            "east over time."),
    "hovmoller_upper_ocean.py": dict(
        takeaway="Warm water spreading east beneath the surface has built a larger heat reservoir in 2026/2027 than in "
                 "past very strong events.",
        how="Time runs down the page, one row per month; position runs left to right from the western Pacific to "
            "South America. Colours show the average temperature anomaly of the top 200 m. Diagonal streaks "
            "running down and to the right are Kelvin waves: pulses of warm water that cross the Pacific beneath "
            "the surface in about two months."),
    "nino_regions.py": dict(
        takeaway="Warming is strongest near South America and weakest in the western Pacific, a pattern closest to "
                 "1997/1998.",
        how="The map shows the four standard boxes along the equator, from Niño 4 in the west to Niño 1+2 off South "
            "America. Each chart plots how much warmer than normal one box has been, month by month."),
    "event_ranking.py": dict(
        takeaway="If NOAA's median forecast is realised, 2026/2027 would rank second by peak strength among El Niño "
                 "events since 1950."),
    "global_temperature.py": dict(
        takeaway="Many of the record-warm years since 1950 coincided with El Niño, which temporarily adds to the "
                 "long-term warming."),
    "socal_warming_since_1895.py": dict(
        takeaway="Summer nights across Southern California have warmed more than summer days since the mid-20th "
                 "century."),
    "socal_marine_heat.py": dict(
        takeaway="Coastal waters off Southern California have had more marine heatwave days in 2026 than in any "
                 "year since 1982 by the same date.",
        how="A marine heatwave day is part of a spell of at least five days when the water is warmer than 90% of "
            "past values for that time of year. Each year is compared through the same calendar date."),
    "socal_summer_anomalies.py": dict(
        takeaway="Summer 2026 nights were among the warmest on record across the region; daytime highs were less "
                 "exceptional."),
    "socal_station_heat.py": dict(
        takeaway="Warm nights were far more frequent than usual in summer 2026 at every station, and Santa Barbara "
                 "had its most warm nights in 70 summers of record.",
        how="Top row: warm nights (low of 65 °F or more) each summer, June to September; bottom row: hot days (high of "
            "90 °F or more). Each bar is one summer: red is 2026, amber marks the summers before a strong El Niño winter "
            "and grey the others. The white line is a 10-year running mean, and the label gives 2026's count and its "
            "rank. Grey shading marks years without data: the Inland Empire station did not report from 1971 to 2011."),
    "socal_rain_so_far.py": dict(
        takeaway="The 2026/2027 season has started well above average in Los Angeles and San Diego. Early-season "
                 "totals say little about the rest of the winter: most rain normally falls from January to March, and in "
                 "2015/2016 San Diego was well above average in early January yet ended the season below it.",
        how="Each line adds up the rain since 1 October, day by day; a steep step is a single storm. The red line is "
            "this season so far, the coloured lines are the three very strong El Niño winters, the dashed line is "
            "the 1991–2020 average, and the grey band holds the middle half of the 1991–2020 seasons. The box gives "
            "this season's total and compares it with the average for the same date; early in the season a single "
            "storm can make that percentage very large."),
    "anim_rain_race.py": dict(
        takeaway="In 1982/1983 and 1997/1998 most of the extra rain came from January to March, while 2015/2016 "
                 "stayed close to or below normal. This season's early lead does not show which path it will take.",
        how="The lines grow day by day from 1 October to 31 May. The red line is this season and stops at the latest "
            "data; the coloured lines are the three very strong El Niño winters, the dashed line is the 1991–2020 "
            "average and the grey band holds the middle half of the 1991–2020 seasons. The numbers at the end of "
            "each line give the total so far."),
    "anim_tropical_rain.py": dict(
        takeaway="In 2026 heavy rain has spread east into the central and eastern equatorial Pacific, where it is normally dry. "
                 "In the 30 days to 9 December the Niño 3.4 region averaged about 10.6 mm of rain a day, against a "
                 "normal of about 1.3 and about 6 at the same time in 2015.",
        how="Darker blue means more rain, as a mean over the previous 30 days; the darkest grey is under 1 mm a day. "
            "The red box is the Niño 3.4 region, which is normally dry because the water beneath it is cool. Over "
            "warm water the air rises and forms rain clouds, so as El Niño warms the central and eastern Pacific "
            "the heavy rain follows it east. That shift moves the atmosphere's main source of heat and changes "
            "weather far away, including the North Pacific jet stream (next figure). The normal comes from a "
            "different, coarser NOAA dataset, so compare its patterns rather than exact values."),
    "anim_jet_stream.py": dict(
        takeaway="In the strong El Niño winters of 1997/1998 and 2015/2016 the jet stream was stronger than normal "
                 "and reached farther east toward California from January to March. So far this winter it is "
                 "somewhat stronger than normal above Southern California, but the main El Niño effect is usually "
                 "seen later in the winter.",
        how="Brighter colours are faster winds about 12 km up, as a mean over the previous 30 days; the bright "
            "band is the jet stream, which steers winter storms. Normally the strongest winds sit near Japan and "
            "weaken well before reaching California. In strong El Niño winters the extra tropical rain (previous "
            "figure) often strengthens the jet and stretches it east, steering more storms toward Southern "
            "California. The box in each map gives the speed above Southern California (32–36°N, 120–115°W). "
            "This winter's panel holds at the latest data once the animation passes that date."),
    "socal_high_tides.py": dict(
        takeaway="With sea level running well above the predicted tide, the San Diego gauge has already reached "
                 "NOAA's minor flooding level on more days this season than in any full season in its record since 1950. The "
                 "number has also grown over the decades as sea level has risen, so El Niño is not the only cause.",
        how="Top: the highest water of each day, in feet above the average daily high tide (MHHW). The grey line is "
            "the predicted astronomical tide; the red line is what was measured, and dots mark days at or above "
            "NOAA's minor flooding level (the white line), when low-lying streets and walkways near the bay can see "
            "water. The dashed line adds the past 30 days' extra height to the tide prediction for the coming weeks. "
            "It is not a forecast: storms, waves and changes in sea level are left out, and the extra height can "
            "fall or rise. Bottom: days at or above that level in each July–June season, coloured by the ENSO phase "
            "of the winter; crosses mark seasons with too little data. For flood warnings use the National Weather "
            "Service."),
    "socal_precip_outlook.py": dict(
        takeaway="NOAA's outlook favours a wetter-than-normal winter in Southern California, most strongly from "
                 "December to March, with the odds easing by spring.",
        how="The map shows NOAA's chance of a wetter-than-normal season for the three months named above it; darker "
            "green means higher odds, and “equal chances” means the outlook does not lean either way. The boxes below "
            "give the chance for Los Angeles in each overlapping three-month season. An outlook gives odds, not a "
            "guarantee: a 60% chance of a wetter season still leaves a 40% chance that it is not."),
    "socal_precip_el_nino_winters.py": dict(
        takeaway="Most strong El Niño winters, though not all, have been wetter than normal across Southern "
                 "California.",
        how="Top left: average November–March precipitation in the strong El Niño winters, as a percent of the 1991–2020 "
            "normal; green is wetter than normal and brown drier. Top right: how many of those winters were wetter than "
            "normal at each place. Bottom: the regional total for every winter since 1951, coloured by the El Niño or La "
            "Niña conditions of that winter; the dashed line is normal and the strong El Niño winters are labelled."),
    "socal_station_precip.py": dict(
        takeaway="Strong El Niño seasons have usually been wet in Los Angeles and San Diego; the signal is weaker "
                 "inland and farther north.",
        how="Top: each bar is one rainy season (October to September) in Los Angeles, as a percent of the 1991–2020 "
            "normal; the dashed line is normal. Red bars are strong El Niño seasons, pink weak-to-moderate El Niño, grey "
            "neutral and blue La Niña. The hatched bar on the right is the current season so far, compared with a whole "
            "normal season, so it keeps growing until September. Bottom: each dot is one season at each station, grouped "
            "by ENSO phase; the white line marks the middle (median) season, and the numbers below count how many "
            "seasons in each group were wetter than normal."),
}

# Terms explained on hover (first use on each page) and listed on the Methods page.
GLOSSARY = {
    "El Niño": "A periodic warming of the central and eastern equatorial Pacific Ocean, with related changes in "
               "winds and rainfall, recurring every two to seven years.",
    "La Niña": "The cool counterpart of El Niño: below-normal ocean temperatures in the central and eastern "
               "equatorial Pacific.",
    "ENSO": "El Niño–Southern Oscillation: the cycle of El Niño, neutral and La Niña conditions and the related "
            "swing in air pressure across the tropical Pacific.",
    "anomaly": "The difference from normal (the 1991–2020 average) for the same time of year; +2 °C means 2 °C "
               "warmer than usual.",
    "anomalies": "Differences from normal (the 1991–2020 average) for the same time of year.",
    "Relative Oceanic Niño Index": "NOAA's official El Niño index (RONI): the Niño 3.4 anomaly measured relative to "
                                   "the average of the whole tropical ocean, so that general warming is not counted "
                                   "as El Niño. Three-month averages.",
    "RONI": "Relative Oceanic Niño Index, NOAA's official El Niño index: the Niño 3.4 anomaly measured relative to "
            "the average of the whole tropical ocean. Three-month averages.",
    "Niño 3.4": "A region of the central equatorial Pacific (5°S–5°N, 170°W–120°W) whose temperature is the main "
                "measure of El Niño.",
    "Niño 1+2": "The region off the coasts of Peru and Ecuador (10°S–0°, 90°W–80°W).",
    "Niño 3": "The eastern equatorial Pacific, 5°S–5°N, 150°W–90°W.",
    "Niño 4": "The western-central equatorial Pacific, 5°S–5°N, 160°E–150°W.",
    "thermocline": "The layer where temperature drops quickly with depth, separating warm surface water from cold "
                   "deep water; in the tropics it is marked by the 20 °C isotherm.",
    "20 °C isotherm": "The depth at which the ocean is 20 °C, used to mark the base of the warm upper layer.",
    "warm water volume": "The volume of water warmer than 20 °C near the equator (5°S–5°N, 120°E–80°W). It builds "
                         "up before an El Niño and is drained by it.",
    "warm pool": "The large area of very warm water (above about 28 °C) normally found in the western tropical "
                 "Pacific.",
    "upwelling": "The rise of cold, deep water toward the surface, normally strong along the equator and off "
                 "South America.",
    "trade winds": "Steady easterly winds over the tropical Pacific that push warm surface water toward the west.",
    "Kelvin waves": "Pulses of warm water that travel east along the equator beneath the surface, crossing the "
                    "Pacific in about two months.",
    "Hovmöller": "A diagram with position on one axis and time on the other, used to follow features as they move.",
    "reanalysis": "A best estimate of past ocean or weather conditions, made by combining observations with a "
                  "numerical model.",
    "GODAS": "NOAA's Global Ocean Data Assimilation System, an ocean reanalysis that estimates temperature below "
             "the surface.",
    "OISST": "NOAA's Optimum Interpolation Sea Surface Temperature: a daily 0.25° analysis of satellite, ship and "
             "buoy data since 1981.",
    "ERSST": "NOAA's Extended Reconstructed Sea Surface Temperature: a monthly 2° record since 1854.",
    "nClimGrid": "NOAA's gridded (about 5 km) monthly temperature and precipitation for the United States since "
                 "1895.",
    "GHCN-Daily": "NOAA's Global Historical Climatology Network of daily weather-station records.",
    "marine heatwave": "A spell of at least five days when sea surface temperature is above the 90th percentile for "
                       "the time of year (Hobday et al., 2016).",
    "water year": "October to September, labelled by the year in which it ends.",
    "Santa Ana": "Dry, often strong offshore winds that blow from the interior toward the Southern California "
                 "coast, mainly in autumn and winter.",
}


# ---------------------------------------------------------------------------------------------
# Shown under every figure: how it relates to El Niño, and the data it is made from. (The figure's
# caption above serves as "What it shows".)
# ---------------------------------------------------------------------------------------------
FIGURE_INFO = {
    # El Niño 2026
    "anim_sst.py": (
        "El Niño is defined by unusually warm water in the central and eastern equatorial Pacific. As the warm "
        "water spreads east, the rising air and heavy rain that normally sit over the western Pacific move east "
        "with it, which shifts weather patterns around the world.",
        "NOAA OISST v2.1 monthly mean sea surface temperature (0.25°), via NOAA PSL; normal = OISST 1991–2020 "
        "monthly mean."),
    "anim_timeseries.py": (
        "Comparing every event at the same time of year shows whether 2026/2027 is an ordinary strong El Niño or is "
        "developing faster and further than past events, which helps judge how strong its peak may become.",
        "NOAA ERSST v5 (Niño 3.4 and Niño 1+2 sea surface temperature) and NCEP GODAS (upper-200 m temperature), "
        "anomalies from 1991–2020; El Niño events from NOAA CPC's Relative Oceanic Niño Index (RONI)."),
    "interactive_data.py": (
        "Each measure captures a different part of El Niño: Niño 3.4 is the official yardstick, Niño 1+2 tracks "
        "the coast of South America, Niño 4 the western-central Pacific, and the upper ocean the stored heat that "
        "feeds the surface in the months ahead.",
        "NOAA ERSST v5 (Niño region sea surface temperature), NCEP GODAS (upper-200 m temperature), and NOAA CPC "
        "RONI with its official outlook; anomalies from 1991–2020."),
    "event_ranking.py": (
        "Peak strength, length and total warmth each relate to impacts: stronger and longer events tend to have "
        "larger and more dependable effects on weather worldwide, including California's winter rainfall.",
        "NOAA CPC Relative Oceanic Niño Index (RONI), 1950–present, completed for the current event with NOAA's "
        "official median outlook."),
    "roni_vs_past_events.py": (
        "RONI is the index NOAA uses to declare an El Niño and its strength. The forecast shows how strong the event "
        "is likely to be at its winter peak, when its effects on North American weather are greatest.",
        "NOAA CPC Relative Oceanic Niño Index (RONI) and the official RONI outlook and strength probabilities."),
    "global_temperature.py": (
        "El Niño releases heat from the ocean into the atmosphere, temporarily raising global average temperature on "
        "top of long-term warming; the year during or after a strong El Niño is often a new record.",
        "NOAA NCEI global land and ocean surface temperature (NOAAGlobalTemp), relative to 1901–2000; El Niño "
        "winters from NOAA CPC RONI (December–February)."),
    # Below the surface
    "anim_3d.py": (
        "The trade winds normally hold the warm layer deep in the west and shallow in the east. When the winds weaken "
        "during El Niño, the warm layer flattens, so cold water no longer reaches the surface near South America "
        "and the eastern Pacific warms from below.",
        "NCEP GODAS ocean reanalysis, monthly temperature in 10 m levels to 205 m, via NOAA PSL; normal = 1991–2020 "
        "mean temperature."),
    "interactive_3d_data.py": (
        "El Niño is fuelled by heat stored in the upper ocean. Seeing the warm layer, its temperature layers and the "
        "volume of the hottest water in three dimensions shows where that heat is, and how much more there is than "
        "usual.",
        "NCEP GODAS ocean reanalysis, monthly temperature to 205 m, via NOAA PSL; volumes over 5°S–5°N, 120°E–80°W; "
        "normal = 1991–2020 mean temperature."),
    "anim_warm_water.py": (
        "Warm water volume is one of the earliest signs of El Niño: it builds up along the equator in the months "
        "before an event and is drained away from the equator as the event peaks and fades.",
        "NCEP GODAS ocean reanalysis, monthly temperature to 205 m, via NOAA PSL; warm water volume as defined by "
        "NOAA PMEL (above 20 °C, 5°S–5°N, 120°E–80°W)."),
    "anim_warm_layers.py": (
        "Water above about 28 °C fuels the deep thunderstorms of the tropics. The more of it there is and the farther "
        "east it reaches, the farther the tropical rainfall belt shifts, which drives El Niño's effects on weather "
        "elsewhere.",
        "NCEP GODAS ocean reanalysis, monthly temperature to 205 m, via NOAA PSL; sections 2°S–2°N, volumes 5°S–5°N, "
        "120°E–80°W; normal = 1991–2020 mean temperature."),
    "anim_kelvin.py": (
        "Kelvin waves carry warm water from the western to the eastern Pacific. Each one deepens the warm layer in the "
        "east and warms the surface there one to two months later, which helps forecasters anticipate further "
        "warming.",
        "NOAA blended satellite altimetry, daily sea surface height anomaly (0.25°), averaged over 1°S–1°N, via NOAA "
        "CoastWatch ERDDAP; anomalies from the 2017–2024 seasonal cycle."),
    "interactive_sealevel_data.py": (
        "Warm water takes up more space, so sea level rises where the warm layer thickens. Satellite sea level gives a "
        "daily, ocean-wide picture of where El Niño's heat is accumulating and of the Kelvin waves that carry it "
        "east; higher sea level along the coasts of the Americas is itself one of El Niño's effects.",
        "NOAA blended satellite altimetry, daily sea surface height anomaly over 12°S–12°N at 1°, via NOAA CoastWatch "
        "ERDDAP; anomalies from the 2017–2024 seasonal cycle; wave signal = anomaly minus its 91-day running mean."),
    "anim_sealevel_3d.py": (
        "Warm water takes up more space, so sea level rises where the warm layer thickens. Satellite sea level gives a "
        "daily, ocean-wide picture of where El Niño's heat is accumulating; higher sea level along the coasts of the "
        "Americas is itself one of El Niño's effects.",
        "NOAA blended satellite altimetry, daily sea surface height anomaly over 12°S–12°N, via NOAA CoastWatch "
        "ERDDAP; anomalies from the 2017–2024 seasonal cycle."),
    "anim_upper_ocean.py": (
        "The tilt of the warm layer along the equator is the clearest sign of El Niño below the surface: when it "
        "flattens, cold water no longer reaches the surface near South America, so the eastern Pacific warms.",
        "NCEP GODAS ocean reanalysis, monthly temperature to 205 m averaged over 2°S–2°N, via NOAA PSL; normal = "
        "1991–2020."),
    "subsurface_comparison.py": (
        "Heat stored below the surface tends to reach the surface over the following months, so more subsurface heat "
        "than in past events at the same stage points to continued warming.",
        "NCEP GODAS ocean reanalysis, monthly temperature to 205 m averaged over 2°S–2°N, via NOAA PSL; anomalies from "
        "1991–2020."),
    "hovmoller_upper_ocean.py": (
        "Following the upper-ocean heat month by month shows the Kelvin waves that carried warm water east, and the "
        "build-up below the surface that came before the surface warming.",
        "NCEP GODAS ocean reanalysis, monthly mean temperature of the top 200 m over 2°S–2°N, via NOAA PSL; anomalies "
        "from 1991–2020."),
    # Detailed comparisons
    "surface_comparison.py": (
        "Comparing the same month of each strong El Niño shows how far the warm water has spread in 2026/2027, and "
        "that the whole tropical ocean is warmer than in past events, which adds to El Niño's effect on global "
        "temperature.",
        "Maps: NOAA ERSST v5 monthly sea surface temperature (2°). Anomaly values: NOAAGlobalTemp v6, relative to "
        "1991–2020."),
    "nino_regions.py": (
        "Where the warming is strongest matters: El Niños that peak near South America and those that peak in the "
        "central Pacific affect weather in different ways.",
        "NOAA CPC monthly Niño region indices (from OISST v2.1), anomalies from 1991–2020."),
    "hovmoller_winds.py": (
        "The trade winds normally pile warm water up in the western Pacific. Westerly wind bursts briefly reverse "
        "them, sending pulses of warm water east as Kelvin waves; repeated bursts, and the weakening of the trade "
        "winds as the ocean warms, are what turn a developing El Niño into a strong one.",
        "NOAA NCEI Blended Sea Winds v2, daily 10 m zonal wind (0.25°), averaged over 5°S–5°N; anomalies from the "
        "NCEI 1991–2020 monthly climatology; 5-day running means. Days missing from NCEI's record (all of May 2026) "
        "are filled with CCMP v2.1 near-real-time winds (Remote Sensing Systems), adjusted to match NCEI."),
    "hovmoller_kelvin_events.py": (
        "Kelvin waves carry warm water east before and during an El Niño. Comparing the same months in each event shows "
        "how many waves there were, how large they were and how fast the ocean changed as each one arrived.",
        "TAO/TRITON moored buoys (NOAA PMEL, via NOAA CoastWatch ERDDAP), daily depth of the 20 °C isotherm and dynamic "
        "height (0/500 dbar), at 8 moorings on the equator; anomalies from each mooring's 1991–2020 seasonal cycle. "
        "Satellite views: NOAA blended altimetry (2026/2027, 2023/2024) and NOAA delayed-time altimetry (2015/2016)."),
    "kelvin_variables.py": (
        "Wind starts a Kelvin wave, the wave moves the warm layer and raises sea level, and the surface temperature "
        "responds later and more weakly. The eastward current of each wave also carries fresher water from the western "
        "Pacific, so salinity can change too. Seeing them together shows which measurements carry each wave most clearly.",
        "NOAA blended satellite altimetry (0.25°, daily), via NOAA CoastWatch ERDDAP; TAO/TRITON moored buoys (NOAA PMEL, "
        "via NOAA CoastWatch ERDDAP), daily depth of the 20 °C isotherm, sea surface temperature and zonal wind; NASA "
        "SMAP sea surface salinity (0.25°, daily), via NOAA CoastWatch ERDDAP."),
    "kelvin_speeds.py": (
        "The speed of a Kelvin wave sets how long the warm water takes to reach South America, and so how much "
        "warning the ocean gives before the eastern Pacific warms. Speed depends on how the ocean is layered: "
        "a thicker warm layer and eastward currents make waves faster.",
        "NOAA blended near-real-time altimetry (sea surface height anomaly, 0.25°, daily, from 2017), 1°S–1°N, via "
        "NOAA CoastWatch ERDDAP; ENSO state from NOAA CPC's RONI."),
    "coastal_sea_level.py": (
        "Coastal-trapped Kelvin waves carry El Niño's warm water poleward along the coasts of the Americas, raising "
        "sea level and warming coastal waters as far as California and the Pacific Northwest. Higher coastal sea "
        "level adds to flooding and erosion during winter storms and high tides.",
        "University of Hawaii Sea Level Center fast-delivery daily tide-gauge data; anomalies from each station's "
        "1991–2020 seasonal cycle, 10-day means, not corrected for air pressure."),
    "anim_coastal_sea_level.py": (
        "Coastal-trapped Kelvin waves carry El Niño's warm water poleward along the coasts of the Americas. Watching "
        "the rise move from gauge to gauge shows how far north the waves have reached and how quickly.",
        "University of Hawaii Sea Level Center fast-delivery daily tide-gauge data; anomalies from each station's "
        "1991–2020 seasonal cycle, 10-day means, not corrected for air pressure."),
    "coastal_kelvin_signal.py": (
        "Following the same waves from the equator to each stretch of coast shows how far along the Americas El "
        "Niño's Kelvin waves reach. Each one that arrives raises coastal sea level for a few weeks, adding to "
        "flooding risk at high tide, and warms the coastal ocean.",
        "NOAA blended near-real-time altimetry (sea surface height anomaly, 0.25°, daily), via NOAA CoastWatch "
        "ERDDAP; anomalies from the 2017–2024 seasonal cycle at each point."),
    "anim_marine_heatwaves.py": (
        "El Niño warms the coastal ocean of the Americas through coastal Kelvin waves and weaker winds. Prolonged "
        "marine heatwaves stress fisheries, kelp forests and coral, and can bring toxic algal blooms and unusual "
        "marine species to Southern California.",
        "NOAA OISST v2.1 daily sea surface temperature (0.25°, used every 1°), via NOAA PSL; marine heatwaves and "
        "categories after Hobday et al. (2016, 2018), with a 1991–2020 baseline."),
    "el_nino_type.py": (
        "El Niños centred near South America and those centred near the date line shift the atmosphere's heating "
        "to different places, so they affect rainfall and temperature around the world, including California, "
        "differently. The strongest past El Niños for California rainfall, 1982/1983 and 1997/1998, were Eastern "
        "Pacific events.",
        "NOAA ERSST v5 Niño 3 (5°S–5°N, 150°W–90°W) and Niño 4 (5°S–5°N, 160°E–150°W) anomalies from 1991–2020, "
        "combined as in Ren and Jin (2011): Eastern Pacific = Niño 3 − 0.4 × Niño 4, Central Pacific = Niño 4 − 0.4 "
        "× Niño 3 when both have the same sign; 3-month means."),
    "warm_water_before_onset.py": (
        "Warm water must build up along the equator before an El Niño can grow (the \"recharge\"), and El Niño then "
        "drains it toward higher latitudes (the \"discharge\"). A large store before and during an event provides "
        "the heat that sustains warming at the surface.",
        "NOAA PMEL warm water volume (above the 20 °C isotherm, 5°S–5°N, 120°E–80°W), monthly from 1980; anomalies "
        "from 1991–2020. Event start: the first month of each El Niño in NOAA CPC's RONI (+0.5 °C or more)."),
    "hovmoller_sst.py": (
        "Following the surface temperature month by month shows how El Niño spread east across the Pacific and how "
        "quickly the eastern Pacific warmed compared with past events.",
        "NOAA ERSST v5 monthly sea surface temperature (2°) along 2°S–2°N; anomalies from 1991–2020."),
    "forecast_verification.py": (
        "Knowing how NOAA's forecasts for this event have performed shows how much confidence to place in the current "
        "outlook for its peak.",
        "NOAA CPC official ENSO strength probabilities (monthly archive since April 2026) and the observed Relative "
        "Oceanic Niño Index (RONI)."),
    # Southern California heat
    "socal_summer_anomalies.py": (
        "El Niño's main influence on Southern California comes in winter. This summer's heat coincided with the "
        "developing event and record-warm coastal water, so these maps put summer 2026 in context.",
        "NOAA NCEI nClimGrid monthly (~5 km) mean daily maximum and minimum temperature, June–September, land only; "
        "anomalies from 1991–2020."),
    "socal_station_heat.py": (
        "Warm coastal water keeps nights warmer near the coast, and El Niño years can bring warm water to Southern "
        "California; the station records show how this summer compares with past El Niño and other years.",
        "NOAA NCEI GHCN-Daily station records (Los Angeles, San Diego, Inland Empire, Santa Barbara), June–September; "
        "El Niño strength from NOAA CPC RONI."),
    "socal_marine_heat.py": (
        "El Niño can warm the waters off California, through ocean waves travelling up the coast and changes in the "
        "winds. Marine heatwaves affect fisheries, kelp forests and coastal temperatures.",
        "NOAA OISST v2.1 daily sea surface temperature (0.25°), via NOAA CoastWatch ERDDAP, averaged over the Southern "
        "California Bight; marine heatwaves after Hobday et al. (2016)."),
    "socal_warming_since_1895.py": (
        "Long-term warming sets the baseline: any heat related to El Niño now comes on top of summers that are already "
        "warmer than in the past.",
        "NOAA NCEI nClimGrid monthly (~5 km) June–September mean daily maximum and minimum temperature since 1895; "
        "El Niño winters from NOAA CPC RONI."),
    # Southern California precipitation
    "socal_precip_outlook.py": (
        "During El Niño the Pacific jet stream tends to shift south in winter, steering more storms toward Southern "
        "California; NOAA's seasonal outlook reflects this.",
        "NOAA Climate Prediction Center official 3-month precipitation outlooks (GIS files)."),
    "socal_rain_so_far.py": (
        "During El Niño winters Southern California often, but not always, gets more rain than normal. Tracking rain "
        "since 1 October against past very strong El Niño winters shows how this season is actually going.",
        "NOAA NCEI GHCN-Daily station records, daily precipitation at Los Angeles (Downtown/USC) and San Diego "
        "(Lindbergh Field); normal = 1991–2020."),
    "anim_rain_race.py": (
        "During El Niño winters Southern California often, but not always, gets more rain than normal. Racing this "
        "season against past very strong El Niño winters shows how much of their rain came late in the season.",
        "NOAA NCEI GHCN-Daily station records, daily precipitation at Los Angeles (Downtown/USC) and San Diego "
        "(Lindbergh Field); normal = 1991–2020."),
    "anim_tropical_rain.py": (
        "Rain in the tropics releases heat into the atmosphere. When El Niño moves the heavy rain east, it changes "
        "the atmosphere's circulation around the world, which is how El Niño affects weather in places such as "
        "California.",
        "NOAA CPC CMORPH satellite rain estimates (Climate Data Record for 2015, interim record for 2026, 0.25° "
        "daily, averaged to 1°), via NOAA NCEI and NOAA CPC; normal from GPCP v2.3 monthly 1991–2020 mean (2.5°), "
        "NOAA PSL."),
    "anim_jet_stream.py": (
        "The Pacific jet stream steers winter storms. During strong El Niño winters it often strengthens and "
        "extends east toward California, which is the main reason Southern California tends to be wetter in "
        "those winters.",
        "Wind at 200 hPa: NCEP/NCAR Reanalysis 1 daily means (2.5°) for 1997/1998, 2015/2016 and the 1991–2020 "
        "monthly normal, NOAA PSL; NCEP GFS 00 UTC analyses (1°, interpolated to 2.5°) for the current winter, "
        "NOAA Open Data Dissemination. Over 1–17 March 2026, when both are available, the two agree to within "
        "about 1 m/s on average."),
    "socal_high_tides.py": (
        "El Niño raises sea level along the California coast by warming the water and changing winds and currents. "
        "Higher sea level brings ordinary high tides closer to the levels at which low-lying areas flood.",
        "NOAA CO-OPS (Tides and Currents) San Diego tide gauge 9410170: verified hourly heights since 1950, "
        "preliminary 6-minute data for recent weeks, tide predictions and NOAA's minor flooding level; ENSO phase "
        "from NOAA CPC RONI (December–February)."),
    "socal_precip_el_nino_winters.py": (
        "This shows how often strong El Niño winters have actually brought more rain to Southern California, and that "
        "some, such as 2015/2016, did not.",
        "NOAA NCEI nClimGrid monthly precipitation (~5 km), November–March totals; El Niño strength from NOAA CPC RONI "
        "(December–February)."),
    "socal_station_precip.py": (
        "Long station records show how rainfall at individual places has varied with El Niño and La Niña, including "
        "how dependable the El Niño signal is in each part of the region.",
        "NOAA NCEI GHCN-Daily station records (water years October–September); El Niño strength from NOAA CPC RONI "
        "(December–February)."),
}


# ---------------------------------------------------------------------------------------------
# Links to the public datasets, listed under each figure ("Get the data"). Each link was checked
# when added; NOAA occasionally moves pages, so re-check them if a link breaks.
# ---------------------------------------------------------------------------------------------
# Resolution of each dataset, shown under every figure that uses it.
DATASET_RESOLUTION = {
    "godas": "NCEP GODAS: 1° longitude × ⅓° latitude near the equator, 10 m depth levels, monthly",
    "oisst_monthly": "OISST v2.1: 0.25° grid, monthly",
    "oisst_daily": "OISST v2.1: 0.25° grid, daily",
    "oisst_daily_psl": "OISST v2.1: 0.25° grid, daily",
    "ersst": "ERSST v5: 2° grid, monthly",
    "globaltemp_grid": "NOAAGlobalTemp v6: 5° grid, monthly",
    "globaltemp_series": "Global temperature series: one global value per year",
    "roni": "RONI: one index value per overlapping 3-month season",
    "roni_outlook": "RONI outlook: one forecast per overlapping 3-month season, issued monthly",
    "roni_strengths": "Strength probabilities: one forecast per overlapping 3-month season, issued monthly",
    "nino_indices": "Niño indices: one regional average per month",
    "pmel_wwv": "Warm water volume: one basin-wide value per month",
    "tide_gauges": "Tide gauges: individual stations, daily",
    "ccmp": "CCMP v2.1: 0.25° grid, 6-hourly (daily means used)",
    "winds": "Blended Sea Winds v2: 0.25° grid, daily",
    "altimetry": "Blended altimetry: 0.25° grid, daily",
    "smap": "SMAP salinity: 0.25° grid, daily (cleaned and smoothed over 3° of longitude here)",
    "altimetry_dt": "Delayed-time altimetry: 0.25° grid, daily, 2012–2019",
    "tao": "TAO/TRITON buoys: 8 moorings on the equator, 10–15° of longitude apart, daily",
    "nclimgrid": "nClimGrid: about 5 km (1/24°) grid, monthly",
    "ghcn": "GHCN-Daily: individual stations, daily",
    "coops": "NOAA tide gauge: one station (San Diego), hourly",
    "cmorph": "CMORPH: 0.25° grid, daily (averaged to 1° here)",
    "gpcp": "GPCP v2.3: 2.5° grid, monthly 1991–2020 means",
    "ncep_r1": "NCEP/NCAR Reanalysis 1: 2.5° grid, daily means",
    "gfs": "GFS analysis: 1° grid, 00 UTC each day (interpolated to 2.5° here)",
    "cpc_outlook": "NOAA CPC outlooks: 3-month seasons, issued monthly",
    "cpc_gis": "NOAA CPC outlook maps: 3-month seasons, mapped as probability categories",
}
DATASETS = {
    "smap": ("SMAP sea surface salinity, near real time (NOAA CoastWatch ERDDAP)",
             "https://coastwatch.noaa.gov/erddap/griddap/noaacwSMAPsssDaily.html"),
    "altimetry_dt": ("Delayed-time satellite sea level, 2012–2019 (NOAA PIFSC ERDDAP)",
                     "https://oceanwatch.pifsc.noaa.gov/erddap/griddap/noaa_sla_dt.html"),
    "tao": ("TAO/TRITON daily moored buoys (NOAA PMEL, via NOAA CoastWatch ERDDAP)",
            "https://www.pmel.noaa.gov/tao/drupal/disdel/"),
    "godas": ("NCEP GODAS ocean reanalysis (NOAA PSL)", "https://psl.noaa.gov/data/gridded/data.godas.html"),
    "oisst_monthly": ("OISST v2.1 monthly (NOAA PSL)", "https://psl.noaa.gov/data/gridded/data.noaa.oisst.v2.highres.html"),
    "oisst_daily": ("OISST v2.1 daily (NOAA CoastWatch ERDDAP)",
                    "https://coastwatch.pfeg.noaa.gov/erddap/info/ncdcOisst21Agg_LonPM180/index.html"),
    "ersst": ("ERSST v5 (NOAA PSL)", "https://psl.noaa.gov/data/gridded/data.noaa.ersst.v5.html"),
    "globaltemp_grid": ("NOAAGlobalTemp v6 (NOAA PSL)", "https://psl.noaa.gov/data/gridded/data.noaaglobaltemp.html"),
    "globaltemp_series": ("Global temperature series (NOAA NCEI Climate at a Glance)",
                          "https://www.ncei.noaa.gov/access/monitoring/climate-at-a-glance/global/time-series"),
    "roni": ("Relative Oceanic Niño Index (NOAA CPC)", "https://www.cpc.ncep.noaa.gov/data/indices/RONI.ascii.txt"),
    "roni_outlook": ("Official RONI outlook (NOAA CPC)",
                     "https://www.cpc.ncep.noaa.gov/products/analysis_monitoring/enso/roni/outlook/"),
    "roni_strengths": ("El Niño strength probabilities (NOAA CPC)",
                       "https://www.cpc.ncep.noaa.gov/products/analysis_monitoring/enso/roni/strengths/"),
    "nino_indices": ("Monthly Niño region indices (NOAA CPC)", "https://www.cpc.ncep.noaa.gov/data/indices/sstoi.indices"),
    "pmel_wwv": ("Warm water volume index (NOAA PMEL)", "https://www.pmel.noaa.gov/tao/wwv/"),
    "tide_gauges": ("Daily tide-gauge sea level (University of Hawaii Sea Level Center)",
                    "https://uhslc.soest.hawaii.edu/datainfo/"),
    "oisst_daily_psl": ("OISST v2.1 daily (NOAA PSL)",
                        "https://psl.noaa.gov/data/gridded/data.noaa.oisst.v2.highres.html"),
    "ccmp": ("CCMP v2.1 near-real-time winds (Remote Sensing Systems, via NOAA PIFSC ERDDAP)",
             "https://oceanwatch.pifsc.noaa.gov/erddap/griddap/ccmp-daily-v2-1-NRT.html"),
    "winds": ("Blended Sea Winds v2 (NOAA NCEI)",
              "https://www.ncei.noaa.gov/products/blended-sea-winds"),
    "altimetry": ("Blended satellite sea level (NOAA CoastWatch ERDDAP)",
                  "https://coastwatch.noaa.gov/erddap/griddap/noaacwBLENDEDsshDaily.html"),
    "nclimgrid": ("nClimGrid monthly (NOAA NCEI)",
                  "https://www.ncei.noaa.gov/access/metadata/landing-page/bin/iso?id=gov.noaa.ncdc:C00332"),
    "ghcn": ("GHCN-Daily stations (NOAA NCEI)",
             "https://www.ncei.noaa.gov/products/land-based-station/global-historical-climatology-network-daily"),
    "cpc_outlook": ("Seasonal outlooks (NOAA CPC)",
                    "https://www.cpc.ncep.noaa.gov/products/predictions/long_range/seasonal.php"),
    "cpc_gis": ("Outlook GIS files (NOAA CPC)", "https://www.cpc.ncep.noaa.gov/products/GIS/GIS_DATA/"),
    "coops": ("San Diego tide gauge 9410170 (NOAA CO-OPS Tides and Currents)",
              "https://tidesandcurrents.noaa.gov/stationhome.html?id=9410170"),
    "cmorph": ("CMORPH daily rain estimates (NOAA NCEI)",
               "https://www.ncei.noaa.gov/products/climate-data-records/precipitation-cmorph"),
    "gpcp": ("GPCP v2.3 monthly precipitation (NOAA PSL)", "https://psl.noaa.gov/data/gridded/data.gpcp.html"),
    "ncep_r1": ("NCEP/NCAR Reanalysis 1 (NOAA PSL)", "https://psl.noaa.gov/data/gridded/data.ncep.reanalysis.html"),
    "gfs": ("NCEP GFS analyses (NOAA Open Data Dissemination)", "https://registry.opendata.aws/noaa-gfs-bdp-pds/"),
}
GODAS_FIGS = ["anim_3d.py", "interactive_3d_data.py", "anim_warm_water.py", "anim_warm_layers.py",
              "hovmoller_upper_ocean.py"]
FIGURE_DATA = {
    "anim_sst.py": ["oisst_monthly"],
    "anim_timeseries.py": ["ersst", "godas", "roni"],
    "interactive_data.py": ["ersst", "godas", "roni", "roni_outlook"],
    "event_ranking.py": ["roni", "roni_outlook"],
    "roni_vs_past_events.py": ["roni", "roni_outlook", "roni_strengths"],
    "global_temperature.py": ["globaltemp_series", "roni"],
    **{f: ["godas"] for f in GODAS_FIGS},
    "anim_kelvin.py": ["altimetry"],
    "interactive_sealevel_data.py": ["altimetry"],
    "surface_comparison.py": ["ersst", "globaltemp_grid"],
    "nino_regions.py": ["nino_indices"],
    "hovmoller_sst.py": ["ersst"],
    "el_nino_type.py": ["ersst", "roni"],
    "hovmoller_winds.py": ["winds", "ccmp"],
    "kelvin_speeds.py": ["altimetry", "roni"],
    "coastal_sea_level.py": ["tide_gauges"],
    "anim_coastal_sea_level.py": ["tide_gauges"],
    "coastal_kelvin_signal.py": ["altimetry"],
    "hovmoller_kelvin_events.py": ["tao", "altimetry", "altimetry_dt"],
    "kelvin_variables.py": ["altimetry", "tao", "smap"],
    "anim_marine_heatwaves.py": ["oisst_daily_psl"],
    "warm_water_before_onset.py": ["pmel_wwv", "roni"],
    "forecast_verification.py": ["roni_strengths", "roni"],
    "socal_summer_anomalies.py": ["nclimgrid"],
    "socal_station_heat.py": ["ghcn", "roni"],
    "socal_marine_heat.py": ["oisst_daily"],
    "socal_warming_since_1895.py": ["nclimgrid", "roni"],
    "socal_precip_outlook.py": ["cpc_outlook", "cpc_gis"],
    "socal_precip_el_nino_winters.py": ["nclimgrid", "roni"],
    "socal_station_precip.py": ["ghcn", "roni"],
    "socal_rain_so_far.py": ["ghcn"],
    "socal_high_tides.py": ["coops", "roni"],
    "anim_rain_race.py": ["ghcn"],
    "anim_tropical_rain.py": ["cmorph", "gpcp"],
    "anim_jet_stream.py": ["ncep_r1", "gfs"],
}


# Figures drawn in more than one version, with a switch above the figure on the page:
# script -> [(button label, extra command-line arguments)], the first being the default.
FIGURE_VARIANTS = {
    "anim_kelvin.py": [("cm", []), ("inches", ["--units", "in"])],
    "hovmoller_kelvin_events.py": [("Warm-layer depth", ["--var", "d20"]),
                                   ("Warm-layer depth: rate of change", ["--var", "d20", "--kind", "rate"]),
                                   ("Surface height", ["--var", "dyn"]),
                                   ("Surface height: rate of change", ["--var", "dyn", "--kind", "rate"]),
                                   ("Satellite sea level", ["--var", "ssh"]),
                                   ("Satellite sea level: rate of change", ["--var", "ssh", "--kind", "rate"])],
    "coastal_kelvin_signal.py": [(f"{n} {town}", ["--station", str(uid)]) for n, (uid, town) in enumerate(
        [(91, "La Libertad"), (87, "Quepos"), (569, "San Diego"), (551, "San Francisco"), (556, "Crescent City"),
         (592, "South Beach"), (558, "Neah Bay")], 1)],
}
# Label in front of a figure's version buttons (default "Units")
FIGURE_SWITCH_LABEL = {"coastal_kelvin_signal.py": "Tide gauge", "hovmoller_kelvin_events.py": "Show"}
