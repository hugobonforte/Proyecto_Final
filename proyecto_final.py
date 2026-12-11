import asyncio
import random
import requests
import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

TEMAS_FOTOS = [
    "cambio climático",
    "Calentamiento global",
    "deforestación",
    "energía renovable",
    "descongelación de glaciares",
    "blanqueamiento de arrecifes",
    "incendios forestales",
    "turbinas eólicas",
    "paneles solares",
    "contaminación",
]

ECOFACTOS = [
    (
        "La concentración de CO2 en la atmósfera ha aumentado más de un "
        "50% desde el inicio de la Revolución Industrial, alcanzando "
        "niveles no vistos en millones de años."
    ),
    (
        "Los océanos absorben alrededor del 90% del exceso de calor "
        "atrapado por los gases de efecto invernadero, provocando su "
        "calentamiento y acidificación."
    ),
    (
        "La última década (2014-2023) fue la más cálida jamás registrada "
        "desde que comenzaron las mediciones globales en 1850."
    ),
    (
        "El dióxido de carbono (CO2) puede permanecer activo en la "
        "atmósfera entre 300 y 1,000 años antes de ser absorbido."
    ),
    (
        "La quema de carbón, petróleo y gas representa más del 75% de "
        "las emisiones mundiales de gases de efecto invernadero."
    ),
    (
        "Desde 1990, la Tierra ha perdido más de 420 millones de "
        "hectáreas de bosque por la deforestación, un área mayor que "
        "toda la Unión Europea."
    ),
    (
        "El nivel medio del mar a nivel global ha subido más de 20 "
        "centímetros desde 1880, y el ritmo actual es más del doble "
        "que en el siglo XX."
    ),
    (
        "Groenlandia pierde un promedio de 270,000 millones de toneladas "
        "de hielo cada año por el aumento de las temperaturas globales."
    ),
    (
        "Alrededor del 50% de los arrecifes de coral de aguas poco "
        "profundas del mundo ya han desaparecido debido al calentamiento "
        "y la acidificación."
    ),
    (
        "El gas metano (CH4) tiene un poder de calentamiento atmosférico "
        "más de 80 veces superior al del CO2 durante sus primeros 20 años."
    ),
    (
        "Se estima que cada año terminan en los océanos alrededor de "
        "11 millones de toneladas métricas de plástico, afectando a más "
        "de 800 especies marinas."
    ),
    (
        "Los suelos del planeta almacenan más carbono que la atmósfera "
        "y toda la vegetación terrestre juntas, pero la agricultura "
        "intensiva lo libera."
    ),
    (
        "El Ártico se está calentando casi cuatro veces más rápido que "
        "el promedio del resto del planeta."
    ),
    (
        "Más del 30% de la superficie terrestre mundial sufre algún "
        "grado de degradación o desertificación por el cambio climático "
        "y la sobreexplotación."
    ),
    (
        "Aproximadamente un tercio de todos los alimentos producidos en "
        "el mundo se desperdicia, generando cerca del 8% al 10% de las "
        "emisiones globales."
    ),
    (
        "Los manglares pueden capturar hasta cuatro veces más carbono "
        "por hectárea que las selvas tropicales y protegen las costas "
        "contra huracanes."
    ),
    (
        "El transporte mundial (autos, camiones, barcos y aviones) es "
        "responsable de casi una cuarta parte de las emisiones globales "
        "de CO2."
    ),
    (
        "Si se derritiera por completo la capa de hielo de la Antártida, "
        "el nivel global de los océanos subiría aproximadamente 58 "
        "metros."
    ),
    (
        "Las turberas cubren solo el 3% de la superficie terrestre, pero "
        "almacenan el doble de carbono que todos los bosques del mundo."
    ),
    (
        "La producción de una sola camiseta de algodón requiere unos "
        "2,700 litros de agua dulce, lo que bebe una persona en dos "
        "años y medio."
    ),
    (
        "El permafrost del hemisferio norte contiene cerca de 1.5 "
        "billones de toneladas de carbono congelado, el doble del que "
        "hay en la atmósfera."
    ),
    (
        "Más de 1 millón de especies de animales y plantas están en "
        "peligro de extinción debido a la pérdida de hábitat y el "
        "calentamiento global."
    ),
    (
        "La energía solar y la eólica ya son las fuentes de electricidad "
        "nueva más baratas en la mayor parte del mundo, superando al "
        "carbón y al gas."
    ),
    (
        "Reciclar una sola lata de aluminio ahorra suficiente energía "
        "como para mantener encendido un televisor durante tres horas."
    ),
    (
        "Las poblaciones mundiales de fauna silvestre se han reducido "
        "en un promedio del 69% desde 1970."
    ),
    (
        "El hielo marino del Ártico al final del verano se ha reducido "
        "en más de un 40% desde que comenzaron las observaciones por "
        "satélite en 1979."
    ),
    (
        "El sector de la construcción y los edificios representa casi "
        "el 40% de las emisiones mundiales de CO2 relacionadas con la "
        "energía."
    ),
    (
        "Una sola botella de plástico tarda alrededor de 450 años en "
        "descomponerse en el medio ambiente, fragmentándose en "
        "microplásticos."
    ),
    (
        "Los bosques absorben alrededor de 2,600 millones de toneladas "
        "de dióxido de carbono cada año, frenando casi un tercio de "
        "las emisiones."
    ),
    (
        "El aumento de 1.5 °C respecto a la era preindustrial es el "
        "límite crítico para evitar los peores impactos irreversibles "
        "del clima."
    ),
    (
        "La acidez de la superficie de los océanos ha aumentado un 30% "
        "desde el inicio de la Revolución Industrial debido a la "
        "absorción de CO2."
    ),
    (
        "Se necesitan aproximadamente 15,000 litros de agua para "
        "producir un solo kilogramo de carne de res."
    ),
    (
        "La Antártida pierde alrededor de 150,000 millones de toneladas "
        "de masa de hielo cada año, contribuyendo al aumento del nivel "
        "del mar."
    ),
    (
        "Más del 80% de las aguas residuales generadas en el mundo "
        "vuelven al ecosistema sin ser tratadas ni reutilizadas."
    ),
    (
        "El 75% de los cultivos alimentarios del mundo dependen de la "
        "polinización animal, principalmente de abejas y otros insectos."
    ),
    (
        "Producir aluminio reciclado requiere un 95% menos de energía "
        "que fabricarlo desde cero a partir de mineral de bauxita."
    ),
    (
        "Cada minuto se pierden en el mundo el equivalente a unos 27 "
        "campos de fútbol de superficie forestal."
    ),
    (
        "La industria de la moda es responsable de aproximadamente el "
        "10% de las emisiones globales de carbono, más que todos los "
        "vuelos internacionales."
    ),
    (
        "Los glaciares de los Andes tropicales han perdido más del 40% "
        "de su superficie en las últimas cuatro décadas."
    ),
    (
        "Un solo árbol adulto puede absorber hasta 22 kilogramos de "
        "dióxido de carbono al año y liberar suficiente oxígeno para "
        "dos personas."
    ),
    (
        "El fitoplancton marino produce entre el 50% y el 80% del "
        "oxígeno de la atmósfera terrestre y absorbe enormes cantidades "
        "de CO2."
    ),
    (
        "Menos del 10% de todo el plástico producido en la historia a "
        "nivel mundial ha sido reciclado."
    ),
    (
        "La temperatura media global ya ha subido alrededor de 1.1 °C "
        "a 1.2 °C en comparación con los niveles preindustriales."
    ),
    (
        "El óxido nitroso (N2O), emitido por fertilizantes agrícolas, "
        "tiene un potencial de calentamiento casi 300 veces mayor que "
        "el CO2."
    ),
    (
        "Cerca de 2,000 millones de personas en el mundo carecen de "
        "acceso a servicios de agua potable gestionados de forma segura."
    ),
    (
        "La fabricación de cemento por sí sola genera alrededor del 8% "
        "de las emisiones globales de dióxido de carbono."
    ),
    (
        "Las olas de calor marinas se han vuelto 20 veces más frecuentes "
        "debido al calentamiento global provocado por el ser humano."
    ),
    (
        "Solo el 2.5% del agua de la Tierra es agua dulce, y casi el "
        "70% de ella está congelada en glaciares y casquetes polares."
    ),
    (
        "Reciclar una tonelada de papel salva aproximadamente 17 "
        "árboles adultos y ahorra más de 26,000 litros de agua."
    ),
    (
        "El 99% de la población mundial respira aire que supera los "
        "límites de calidad recomendados por la Organización Mundial "
        "de la Salud."
    ),
    (
        "Las praderas marinas cubren menos del 0.2% del fondo oceánico, "
        "pero almacenan hasta el 10% del carbono enterrado en los "
        "océanos."
    ),
    (
        "La pérdida de hielo marino reflejante hace que el océano "
        "oscuro absorba más radiación solar, acelerando el calentamiento "
        "(efecto albedo)."
    ),
    (
        "Se estima que para el año 2050 podría haber más plástico que "
        "peces en el océano por peso si no se frena la contaminación."
    ),
    (
        "La ganadería mundial representa alrededor del 14.5% de todas "
        "las emisiones antropogénicas de gases de efecto invernadero."
    ),
    (
        "Los humedales están desapareciendo tres veces más rápido que "
        "los bosques, habiéndose perdido más del 35% desde 1970."
    ),
    (
        "El vidrio es 100% reciclable y puede reutilizarse infinitas "
        "veces sin perder su pureza ni calidad."
    ),
    (
        "La energía del Sol que llega a la Tierra en una sola hora es "
        "suficiente para cubrir el consumo energético mundial de un año."
    ),
    (
        "El nivel de CO2 atmosférico actual supera las 420 partes por "
        "millón (ppm), frente a las 280 ppm previas a la era industrial."
    ),
    (
        "Cerca del 40% de las especies de insectos del planeta están "
        "disminuyendo y un tercio se encuentra en peligro de extinción."
    ),
    (
        "Una fuga en un grifo que gotea una vez por segundo puede "
        "desperdiciar más de 11,000 litros de agua al año."
    ),
    (
        "Los incendios forestales extremos se han vuelto más frecuentes "
        "y duraderos debido a las sequías prolongadas y altas "
        "temperaturas."
    ),
    (
        "El 70% de toda el agua dulce extraída en el mundo se destina "
        "a la agricultura y la producción de alimentos."
    ),
    (
        "Las ciudades ocupan solo el 3% de la superficie terrestre, "
        "pero consumen el 78% de la energía mundial y producen más "
        "del 60% del CO2."
    ),
    (
        "Una sola carga de lavadora con ropa sintética como poliéster "
        "puede liberar cientos de miles de microfibras plásticas al "
        "agua."
    ),
    (
        "El Protocolo de Montreal de 1987 logró eliminar el 99% de "
        "las sustancias que agotaban la capa de ozono."
    ),
    (
        "Se estima que el cambio climático podría desplazar a más de "
        "200 millones de personas dentro de sus propios países para "
        "el año 2050."
    ),
    (
        "Los arrecifes de coral albergan aproximadamente al 25% de "
        "toda la vida marina, a pesar de cubrir menos del 1% del fondo "
        "oceánico."
    ),
    (
        "Apagar las luces innecesarias y cambiar a bombillas LED reduce "
        "el consumo energético de iluminación hasta en un 80%."
    ),
    (
        "El carbón es el combustible fósil más contaminante: produce "
        "casi el doble de CO2 por unidad de energía que el gas natural."
    ),
    (
        "Cada año se generan más de 60 millones de toneladas de basura "
        "electrónica (e-waste), y menos de una cuarta parte se recicla."
    ),
    (
        "El deshielo del permafrost libera gases de efecto invernadero "
        "y desestabiliza edificios, carreteras y oleoductos en el Ártico."
    ),
    (
        "La Amazonía almacena entre 150,000 y 200,000 millones de "
        "toneladas de carbono en sus árboles y suelos."
    ),
    (
        "Los fenómenos de El Niño son cada vez más intensos debido al "
        "calentamiento de base de los océanos."
    ),
    (
        "El transporte marítimo internacional representa casi el 3% "
        "de las emisiones globales de gases de efecto invernadero."
    ),
    (
        "Un automóvil de gasolina promedio emite alrededor de 4.6 "
        "toneladas métricas de dióxido de carbono al año."
    ),
    (
        "Cada cinco segundos se erosiona en el mundo el equivalente a "
        "un campo de fútbol de suelo fértil."
    ),
    (
        "Las baterías de iones de litio han reducido el costo de "
        "almacenamiento eléctrico en más de un 85% en la última década."
    ),
    (
        "El 60% de los primates del mundo están amenazados de extinción "
        "por la deforestación y la caza."
    ),
    (
        "Una sola pila de botón puede contaminar hasta 600,000 litros "
        "de agua si se desecha incorrectamente."
    ),
    (
        "Los bosques de algas marinas (kelp) pueden crecer hasta 60 "
        "centímetros por día y capturan carbono 20 veces más rápido."
    ),
    (
        "La desertificación afecta directamente a más de 1,500 "
        "millones de personas que dependen de tierras degradadas."
    ),
    (
        "El reciclaje de acero ahorra alrededor del 74% de la energía "
        "necesaria para producirlo a partir de materias primas vírgenes."
    ),
    (
        "El 90% de los desastres naturales registrados en las últimas "
        "décadas están relacionados con el clima y el agua."
    ),
    (
        "El hollín depositado sobre la nieve y el hielo oscurece su "
        "superficie y acelera su derretimiento al absorber más calor."
    ),
    (
        "Un vuelo comercial de ida y vuelta entre América y Europa "
        "genera entre 1.5 y 2 toneladas de CO2 por pasajero."
    ),
    (
        "Los ecosistemas terrestres y marinos absorben juntos poco más "
        "de la mitad de todas las emisiones humanas de CO2 cada año."
    ),
    (
        "La sobrepesca ha llevado a que más de un tercio de las "
        "poblaciones de peces marinos se exploten de forma insostenible."
    ),
    (
        "Las turbinas eólicas modernas generan en una rotación de sus "
        "aspas electricidad suficiente para un hogar durante un día."
    ),
    (
        "Los parques urbanos y áreas verdes pueden reducir la "
        "temperatura de las ciudades entre 1 °C y 4 °C."
    ),
    (
        "El 80% de la biodiversidad terrestre del mundo habita en los "
        "bosques."
    ),
    (
        "La producción de un solo par de jeans requiere alrededor de "
        "7,500 litros de agua desde el cultivo del algodón hasta el "
        "teñido."
    ),
    (
        "Las sequías han aumentado en frecuencia y duración un 29% "
        "desde el año 2000 en comparación con décadas anteriores."
    ),
    (
        "El océano Austral (alrededor de la Antártida) absorbe cerca "
        "del 40% de todo el CO2 capturado por los océanos del planeta."
    ),
    (
        "La contaminación acústica submarina generada por barcos "
        "interfiere con la comunicación y caza de ballenas y delfines."
    ),
    (
        "Plantar árboles nativos en lugar de monocultivos captura más "
        "carbono a largo plazo y restaura la biodiversidad local."
    ),
    (
        "El sector agrícola y el cambio de uso de suelo representan "
        "cerca del 22% de las emisiones globales de gases de efecto "
        "invernadero."
    ),
    (
        "Cada grado centígrado de calentamiento atmosférico permite "
        "que el aire retenga un 7% más de vapor de agua, intensificando "
        "las lluvias."
    ),
    (
        "Los techos verdes y jardines verticales ayudan a aislar las "
        "viviendas y reducen el uso de aire acondicionado hasta un 25%."
    ),
    (
        "Más del 40% de la población mundial vive a menos de 100 km "
        "de la costa, en zonas vulnerables al aumento del nivel del mar."
    ),
    (
        "La transición hacia energías renovables y eficiencia energética "
        "podría lograr más del 90% de las reducciones de CO2 necesarias."
    ),
]

EXPLICACIONES = [
    (
        "¿Qué es el CO2 (Dióxido de carbono)?",
        "Es un gas incoloro presente de forma natural en la atmósfera, "
        "pero que se libera en exceso al quemar petróleo, carbón y gas. "
        "Actúa como una manta que atrapa el calor del Sol.",
    ),
    (
        "¿Qué es el Efecto Invernadero?",
        "Es un fenómeno natural donde ciertos gases retienen parte del "
        "calor del Sol. El problema actual es que las actividades "
        "humanas aumentaron demasiado esos gases y sobrecalientan la "
        "Tierra.",
    ),
    (
        "¿Qué es la Huella de Carbono?",
        "Es la cantidad total de gases de efecto invernadero que genera "
        "una persona, empresa o producto al usar electricidad, viajar "
        "en auto o fabricar cosas.",
    ),
    (
        "¿Qué es el Permafrost?",
        "Es una capa de suelo o roca que permanece congelada durante "
        "al menos dos años en regiones como el Ártico. Al derretirse, "
        "libera enormes cantidades de metano y CO2.",
    ),
    (
        "¿Qué son los Microplásticos?",
        "Son fragmentos diminutos de plástico de menos de 5 milímetros "
        "que provienen de botellas, bolsas o ropa sintética y terminan "
        "en los océanos y animales marinos.",
    ),
    (
        "¿Qué es la Acidificación de los Océanos?",
        "Ocurre cuando el mar absorbe demasiado CO2 de la atmósfera, "
        "volviendo el agua más ácida y debilitando las conchas y "
        "esqueletos de corales y almejas.",
    ),
    (
        "¿Qué es el Efecto Albedo?",
        "Es la capacidad de una superficie para reflejar la luz solar. "
        "El hielo blanco refleja el calor al espacio, pero al derretirse "
        "el océano oscuro absorbe más calor.",
    ),
    (
        "¿Qué son las Energías Renovables?",
        "Son fuentes de energía limpias obtenidas de recursos que no "
        "se agotan, como la luz del Sol (solar), el viento (eólica) o "
        "el agua en movimiento (hidráulica).",
    ),
    (
        "¿Qué es el Blanqueamiento de Coral?",
        "Sucede cuando el agua del mar se calienta demasiado y los "
        "corales expulsan las algas microscópicas que les dan color y "
        "alimento, pudiendo morir si el calor sigue.",
    ),
    (
        "¿Qué es el Gas Metano (CH4)?",
        "Es un gas de efecto invernadero muy potente emitido por la "
        "ganadería, basureros y extracción de gas. Aunque dura menos "
        "en el aire que el CO2, atrapa muchísimo más calor.",
    ),
    (
        "¿Qué es la Capa de Ozono?",
        "Es una franja de gas en la estratosfera que protege a los "
        "seres vivos de los rayos ultravioleta (UV) dañinos del Sol.",
    ),
    (
        "¿Qué son los Combustibles Fósiles?",
        "Son fuentes de energía como el carbón, petróleo y gas natural "
        "formadas hace millones de años. Al quemarlos liberan CO2 "
        "acumulado a la atmósfera.",
    ),
    (
        "¿Qué es la Deforestación?",
        "Es la tala o quema masiva de bosques y selvas para agricultura "
        "o ciudades, lo que reduce la absorción de CO2 y destruye el "
        "hogar de miles de especies.",
    ),
    (
        "¿Qué es la Biodiversidad?",
        "Es la variedad de todas las formas de vida en la Tierra "
        "(animales, plantas, hongos y microorganismos) y los ecosistemas "
        "donde habitan.",
    ),
    (
        "¿Qué es el Desarrollo Sostenible?",
        "Es satisfacer nuestras necesidades actuales de energía, comida "
        "y transporte sin destruir los recursos naturales de las "
        "futuras generaciones.",
    ),
]

usados = []
explicaciones_usadas = []


@bot.event
async def on_ready():
    print(f"Conectado como {bot.user}")


@bot.command()
async def eco(ctx):
    if len(usados) == len(ECOFACTOS):
        usados.clear()
    if len(explicaciones_usadas) == len(EXPLICACIONES):
        explicaciones_usadas.clear()

    tipo = random.choice(["facto", "explicacion"])

    if tipo == "facto":
        disponibles = [d for d in ECOFACTOS if d not in usados]
        mensaje_elegido = random.choice(disponibles)
        usados.append(mensaje_elegido)

        embed = discord.Embed(
            title="EcoFacto",
            description=mensaje_elegido,
            color=discord.Color.green(),
        )
    else:
        disponibles = [
            e for e in EXPLICACIONES if e not in explicaciones_usadas
        ]
        titulo_exp, texto_exp = random.choice(disponibles)
        explicaciones_usadas.append((titulo_exp, texto_exp))

        embed = discord.Embed(
            title=f"EcoConcepto: {titulo_exp}",
            description=texto_exp,
            color=discord.Color.blue(),
        )

    headers = {"User-Agent": "BotClimaDiscord/1.0"}
    tema = random.choice(TEMAS_FOTOS)
    url_api = "https://commons.wikimedia.org/w/api.php"
    params = {
        "action": "query",
        "generator": "search",
        "gsrsearch": f"filetype:bitmap {tema}",
        "gsrnamespace": 6,
        "gsrlimit": 20,
        "prop": "imageinfo",
        "iiprop": "url",
        "format": "json",
    }
    res = requests.get(url_api, params=params, headers=headers).json()
    paginas = list(res.get("query", {}).get("pages", {}).values())
    foto_url = random.choice(paginas)["imageinfo"][0]["url"]

    embed.set_image(url=foto_url)
    await ctx.send(embed=embed)


PREGUNTAS_QUIZ = [
    {
        "pregunta": (
            "¿Cuál es el principal gas de efecto invernadero emitido "
            "por las actividades humanas?"
        ),
        "opciones": [
            "A) Oxígeno (O2)",
            "B) Dióxido de carbono (CO2)",
            "C) Nitrógeno (N2)",
        ],
        "correcta": "B",
    },
    {
        "pregunta": (
            "¿Qué porcentaje del exceso de calor atrapado por los gases "
            "de efecto invernadero absorben los océanos?"
        ),
        "opciones": [
            "A) Alrededor del 90%",
            "B) Alrededor del 20%",
            "C) Alrededor del 5%",
        ],
        "correcta": "A",
    },
    {
        "pregunta": (
            "¿Cuántos años tarda aproximadamente en descomponerse una "
            "sola botella de plástico en el medio ambiente?"
        ),
        "opciones": ["A) 50 años", "B) 150 años", "C) 450 años"],
        "correcta": "C",
    },
    {
        "pregunta": (
            "¿Qué región del planeta se está calentando casi cuatro "
            "veces más rápido que el promedio mundial?"
        ),
        "opciones": [
            "A) El Ártico",
            "B) El desierto del Sahara",
            "C) El océano Índico",
        ],
        "correcta": "A",
    },
    {
        "pregunta": (
            "¿Cuánto subiría aproximadamente el nivel global del mar si "
            "se derritiera por completo la capa de hielo de la Antártida?"
        ),
        "opciones": ["A) 5 metros", "B) 20 metros", "C) 58 metros"],
        "correcta": "C",
    },
    {
        "pregunta": (
            "¿Qué porcentaje de la energía necesaria se ahorra al "
            "reciclar aluminio comparado con fabricarlo desde cero?"
        ),
        "opciones": ["A) 30%", "B) 65%", "C) 95%"],
        "correcta": "C",
    },
    {
        "pregunta": (
            "¿Cuál de estos gases tiene un poder de calentamiento más de "
            "80 veces superior al del CO2 durante sus primeros 20 años?"
        ),
        "opciones": [
            "A) Metano (CH4)",
            "B) Vapor de agua",
            "C) Helio (He)",
        ],
        "correcta": "A",
    },
    {
        "pregunta": (
            "¿Qué porcentaje de los cultivos alimentarios del mundo "
            "dependen de la polinización animal (como las abejas)?"
        ),
        "opciones": ["A) 25%", "B) 50%", "C) 75%"],
        "correcta": "C",
    },
    {
        "pregunta": (
            "¿Cuál es el límite de aumento de temperatura global "
            "establecido para evitar los peores impactos irreversibles?"
        ),
        "opciones": ["A) 1.5 °C", "B) 4.0 °C", "C) 6.5 °C"],
        "correcta": "A",
    },
    {
        "pregunta": (
            "¿Qué ecosistema costero puede capturar hasta cuatro veces "
            "más carbono por hectárea que las selvas tropicales?"
        ),
        "opciones": [
            "A) Los arrecifes",
            "B) Los manglares",
            "C) Las dunas de arena",
        ],
        "correcta": "B",
    },
    {
        "pregunta": (
            "¿Cuántos litros de agua dulce se necesitan aproximadamente "
            "para producir 1 kilogramo de carne de res?"
        ),
        "opciones": [
            "A) 1,200 litros",
            "B) 5,000 litros",
            "C) 15,000 litros",
        ],
        "correcta": "C",
    },
    {
        "pregunta": "¿Qué porcentaje de toda el agua de la Tierra es dulce?",
        "opciones": [
            "A) Solo el 2.5%",
            "B) El 15%",
            "C) El 35%",
        ],
        "correcta": "A",
    },
    {
        "pregunta": (
            "¿Qué fenómeno ocurre cuando el hielo blanco se derrite y "
            "deja expuesto el océano oscuro, absorbiendo más calor?"
        ),
        "opciones": [
            "A) Efecto Invernadero",
            "B) Efecto Albedo",
            "C) Efecto Coriolis",
        ],
        "correcta": "B",
    },
    {
        "pregunta": (
            "¿Cuántos árboles adultos salva aproximadamente el reciclaje "
            "de una tonelada de papel?"
        ),
        "opciones": ["A) 3 árboles", "B) 17 árboles", "C) 50 árboles"],
        "correcta": "B",
    },
    {
        "pregunta": (
            "¿Qué porcentaje de la biodiversidad terrestre del mundo "
            "habita en los bosques?"
        ),
        "opciones": ["A) 40%", "B) 60%", "C) 80%"],
        "correcta": "C",
    },
    {
        "pregunta": (
            "¿Qué porcentaje del oxígeno de la atmósfera terrestre es "
            "producido por el fitoplancton marino?"
        ),
        "opciones": [
            "A) Entre 10% y 15%",
            "B) Entre 50% y 80%",
            "C) Menos del 5%",
        ],
        "correcta": "B",
    },
    {
        "pregunta": (
            "¿Cuántos litros de agua puede contaminar una sola pila de "
            "botón si llega al agua subterránea?"
        ),
        "opciones": [
            "A) 1,000 litros",
            "B) 50,000 litros",
            "C) 600,000 litros",
        ],
        "correcta": "C",
    },
    {
        "pregunta": (
            "¿Qué tratado internacional de 1987 logró eliminar el 99% "
            "de las sustancias que destruían la capa de ozono?"
        ),
        "opciones": [
            "A) Protocolo de Montreal",
            "B) Acuerdo de Kioto",
            "C) Tratado de Versalles",
        ],
        "correcta": "A",
    },
    {
        "pregunta": (
            "¿Qué porcentaje de la energía mundial consumen las ciudades, "
            "pese a ocupar solo el 3% de la superficie terrestre?"
        ),
        "opciones": ["A) 25%", "B) 50%", "C) 78%"],
        "correcta": "C",
    },
    {
        "pregunta": (
            "¿Cuál es el combustible fósil más contaminante al quemarse "
            "para generar electricidad?"
        ),
        "opciones": [
            "A) Gas natural",
            "B) Carbón",
            "C) Hidrógeno verde",
        ],
        "correcta": "B",
    },
]

quiz_usados = []


@bot.command()
async def quiz(ctx):
    if len(quiz_usados) == len(PREGUNTAS_QUIZ):
        quiz_usados.clear()

    disponibles = [q for q in PREGUNTAS_QUIZ if q not in quiz_usados]
    pregunta_actual = random.choice(disponibles)
    quiz_usados.append(pregunta_actual)

    texto_opciones = "\n".join(pregunta_actual["opciones"])
    desc = (
        f"{pregunta_actual['pregunta']}\n\n"
        f"{texto_opciones}\n\n"
        "*Escribe A, B o C (tienes 30 segundos)*"
    )
    embed = discord.Embed(
        title="EcoQuiz",
        description=desc,
        color=discord.Color.gold(),
    )
    await ctx.send(embed=embed)

    def check(mensaje):
        return (
            mensaje.author == ctx.author
            and mensaje.channel == ctx.channel
            and mensaje.content.strip().upper() in ["A", "B", "C"]
        )

    try:
        respuesta = await bot.wait_for("message", timeout=30.0, check=check)
        letra = respuesta.content.strip().upper()

        if letra == pregunta_actual["correcta"]:
            await ctx.send(f"Correcto {ctx.author.mention}")
        else:
            correcta = pregunta_actual["correcta"]
            await ctx.send(
                f"Incorrecto, la respuesta correcta era {correcta}."
            )
    except asyncio.TimeoutError:
        correcta = pregunta_actual["correcta"]
        await ctx.send(
            f"Se acabó el tiempo, la respuesta correcta era {correcta}."
        )


bot.run(
    ""
    ""
)
