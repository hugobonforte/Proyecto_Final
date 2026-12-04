import random
import requests
import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

TEMAS_FOTOS = [
    "climate change",
    "global warming",
    "deforestation",
    "renewable energy",
    "melting glacier",
    "coral bleaching",
    "forest fire",
    "wind turbine",
    "solar panel",
    "pollution",
]

ECOFACTOS = [
    "La concentración de CO2 en la atmósfera ha aumentado más de un 50% desde el inicio de la Revolución Industrial, alcanzando niveles no vistos en millones de años.",
    "Los océanos absorben alrededor del 90% del exceso de calor atrapado por los gases de efecto invernadero, provocando su calentamiento y acidificación.",
    "La última década (2014-2023) fue la más cálida jamás registrada desde que comenzaron las mediciones globales en 1850.",
    "El dióxido de carbono (CO2) puede permanecer activo en la atmósfera entre 300 y 1,000 años antes de ser absorbido por completo.",
    "La quema de carbón, petróleo y gas representa más del 75% de las emisiones mundiales de gases de efecto invernadero.",
    "Desde 1990, la Tierra ha perdido más de 420 millones de hectáreas de bosque debido a la deforestación, un área mayor que toda la Unión Europea.",
    "El nivel medio del mar a nivel global ha subido más de 20 centímetros desde 1880, y el ritmo actual de subida es más del doble que en el siglo XX.",
    "Groenlandia pierde un promedio de 270,000 millones de toneladas de hielo cada año por el aumento de las temperaturas globales.",
    "Alrededor del 50% de los arrecifes de coral de aguas poco profundas del mundo ya han desaparecido debido al calentamiento y la acidificación de los océanos.",
    "El gas metano (CH4) tiene un poder de calentamiento atmosférico más de 80 veces superior al del CO2 durante sus primeros 20 años en la atmósfera.",
    "Se estima que cada año terminan en los océanos alrededor de 11 millones de toneladas métricas de plástico, afectando a más de 800 especies marinas.",
    "Los suelos del planeta almacenan más carbono que la atmósfera y toda la vegetación terrestre juntas, pero la agricultura intensiva lo libera rápidamente.",
    "El Ártico se está calentando casi cuatro veces más rápido que el promedio del resto del planeta.",
    "Más del 30% de la superficie terrestre mundial sufre algún grado de degradación o desertificación por el cambio climático y la sobreexplotación.",
    "Aproximadamente un tercio de todos los alimentos producidos en el mundo se desperdicia, lo que genera cerca del 8% al 10% de las emisiones globales de gases de efecto invernadero.",
    "Los manglares pueden capturar hasta cuatro veces más carbono por hectárea que las selvas tropicales terrestres y protegen las costas contra huracanes.",
    "El transporte mundial (autos, camiones, barcos y aviones) es responsable de casi una cuarta parte de las emisiones globales de CO2 relacionadas con la energía.",
    "Si se derritiera por completo la capa de hielo de la Antártida, el nivel global de los océanos subiría aproximadamente 58 metros.",
    "Las turberas (humedales ricos en materia orgánica) cubren solo el 3% de la superficie terrestre, pero almacenan el doble de carbono que todos los bosques del mundo.",
    "La producción de una sola camiseta de algodón requiere alrededor de 2,700 litros de agua dulce, equivalente a lo que bebe una persona en dos años y medio.",
    "El permafrost del hemisferio norte contiene cerca de 1.5 billones de toneladas de carbono congelado, el doble de lo que hay actualmente en la atmósfera.",
    "Más de 1 millón de especies de animales y plantas están en peligro de extinción en las próximas décadas debido a la pérdida de hábitat y el calentamiento global.",
    "La energía solar y la eólica ya son las fuentes de electricidad nueva más baratas en la mayor parte del mundo, superando al carbón y al gas.",
    "Reciclar una sola lata de aluminio ahorra suficiente energía como para mantener encendido un televisor durante tres horas.",
    "Las poblaciones mundiales de fauna silvestre (mamíferos, aves, anfibios, reptiles y peces) se han reducido en un promedio del 69% desde 1970.",
    "El hielo marino del Ártico al final del verano se ha reducido en más de un 40% desde que comenzaron las observaciones por satélite en 1979.",
    "El sector de la construcción y los edificios representa casi el 40% de las emisiones mundiales de CO2 relacionadas con la energía y los procesos industriales.",
    "Una sola botella de plástico tarda alrededor de 450 años en descomponerse en el medio ambiente, fragmentándose en microplásticos.",
    "Los bosques absorben alrededor de 2,600 millones de toneladas de dióxido de carbono cada año, frenando casi un tercio de las emisiones humanas.",
    "El aumento de 1.5 °C respecto a la era preindustrial es el límite crítico establecido por los científicos para evitar los peores impactos irreversibles del clima.",
    "La acidez de la superficie de los océanos ha aumentado un 30% desde el inicio de la Revolución Industrial debido a la absorción de CO2.",
    "Se necesitan aproximadamente 15,000 litros de agua para producir un solo kilogramo de carne de res.",
    "La Antártida pierde alrededor de 150,000 millones de toneladas de masa de hielo cada año, contribuyendo directamente al aumento del nivel del mar.",
    "Más del 80% de las aguas residuales generadas en el mundo vuelven al ecosistema sin ser tratadas ni reutilizadas.",
    "El 75% de los cultivos alimentarios del mundo dependen en alguna medida de la polinización animal, principalmente de abejas y otros insectos.",
    "Producir aluminio reciclado requiere un 95% menos de energía que fabricarlo desde cero a partir de mineral de bauxita.",
    "Cada minuto se pierden en el mundo el equivalente a unos 27 campos de fútbol de superficie forestal.",
    "La industria de la moda es responsable de aproximadamente el 10% de las emisiones globales de carbono, más que todos los vuelos internacionales y el transporte marítimo juntos.",
    "Los glaciares de los Andes tropicales han perdido más del 40% de su superficie en las últimas cuatro décadas.",
    "Un solo árbol adulto puede absorber hasta 22 kilogramos de dióxido de carbono al año y liberar suficiente oxígeno para dos personas.",
    "El fitoplancton marino produce entre el 50% y el 80% del oxígeno de la atmósfera terrestre y absorbe enormes cantidades de CO2.",
    "Menos del 10% de todo el plástico producido en la historia a nivel mundial ha sido reciclado.",
    "La temperatura media global ya ha subido alrededor de 1.1 °C a 1.2 °C en comparación con los niveles preindustriales de finales del siglo XIX.",
    "El óxido nitroso (N2O), emitido principalmente por fertilizantes agrícolas, tiene un potencial de calentamiento casi 300 veces mayor que el CO2.",
    "Cerca de 2,000 millones de personas en el mundo carecen de acceso a servicios de agua potable gestionados de forma segura.",
    "La fabricación de cemento por sí sola genera alrededor del 8% de las emisiones globales de dióxido de carbono.",
    "Las olas de calor marinas se han vuelto 20 veces más frecuentes debido al calentamiento global provocado por el ser humano.",
    "Solo el 2.5% del agua de la Tierra es agua dulce, y casi el 70% de ella está congelada en glaciares y casquetes polares.",
    "Reciclar una tonelada de papel salva aproximadamente 17 árboles adultos y ahorra más de 26,000 litros de agua.",
    "El 99% de la población mundial respira aire que supera los límites de calidad recomendados por la Organización Mundial de la Salud.",
    "Las praderas marinas cubren menos del 0.2% del fondo oceánico, pero almacenan hasta el 10% del carbono enterrado en los océanos cada año.",
    "La pérdida de hielo marino reflejante hace que el océano oscuro absorba más radiación solar, acelerando aún más el calentamiento (efecto albedo).",
    "Se estima que para el año 2050 podría haber más plástico que peces en el océano por peso si no se frena la contaminación.",
    "La ganadería mundial representa alrededor del 14.5% de todas las emisiones antropogénicas de gases de efecto invernadero.",
    "Los humedales están desapareciendo tres veces más rápido que los bosques, habiéndose perdido más del 35% desde 1970.",
    "El vidrio es 100% reciclable y puede reutilizarse infinitas veces sin perder su pureza ni calidad.",
    "La energía del Sol que llega a la Tierra en una sola hora es suficiente para cubrir el consumo energético mundial de todo un año.",
    "El nivel de CO2 atmosférico actual supera las 420 partes por millón (ppm), frente a las 280 ppm previas a la era industrial.",
    "Cerca del 40% de las especies de insectos del planeta están disminuyendo y un tercio se encuentra en peligro de extinción.",
    "Una fuga en un grifo que gotea una vez por segundo puede desperdiciar más de 11,000 litros de agua al año.",
    "Los incendios forestales extremos se han vuelto más frecuentes y duraderos debido a las sequías prolongadas y las temperaturas más altas.",
    "El 70% de toda el agua dulce extraída en el mundo se destina a la agricultura y la producción de alimentos.",
    "Las ciudades ocupan solo el 3% de la superficie terrestre, pero consumen el 78% de la energía mundial y producen más del 60% de las emisiones de gases de efecto invernadero.",
    "Una sola carga de lavadora con ropa sintética como poliéster puede liberar cientos de miles de microfibras plásticas al agua.",
    "El tratado del Protocolo de Montreal de 1987 logró eliminar el 99% de las sustancias que agotaban la capa de ozono, permitiendo su recuperación gradual.",
    "Se estima que el cambio climático podría desplazar a más de 200 millones de personas dentro de sus propios países para el año 2050.",
    "Los arrecifes de coral albergan aproximadamente al 25% de toda la vida marina, a pesar de cubrir menos del 1% del fondo oceánico.",
    "Apagar las luces innecesarias y cambiar a bombillas LED reduce el consumo energético de iluminación hasta en un 80%.",
    "El carbón es el combustible fósil más contaminante: produce casi el doble de CO2 por unidad de energía que el gas natural.",
    "Cada año se generan en el mundo más de 60 millones de toneladas de basura electrónica (e-waste), y menos de una cuarta parte se recicla adecuadamente.",
    "El deshielo del permafrost no solo libera gases de efecto invernadero, sino que también desestabiliza edificios, carreteras y oleoductos en el Ártico.",
    "La Amazonía almacena entre 150,000 y 200,000 millones de toneladas de carbono en sus árboles y suelos.",
    "Los fenómenos de El Niño son cada vez más intensos debido al calentamiento de base de los océanos.",
    "El transporte marítimo internacional representa casi el 3% de las emisiones globales de gases de efecto invernadero.",
    "Un automóvil de gasolina promedio emite alrededor de 4.6 toneladas métricas de dióxido de carbono al año.",
    "La erosión del suelo amenaza la producción mundial de alimentos: cada cinco segundos se erosiona el equivalente a un campo de fútbol de suelo fértil.",
    "Las baterías de iones de litio y las energías limpias han reducido el costo de almacenamiento eléctrico en más de un 85% en la última década.",
    "El 60% de los primates del mundo están amenazados de extinción por la deforestación y la caza.",
    "Una sola pila de botón puede contaminar hasta 600,000 litros de agua si se desecha incorrectamente y llega a los mantos freáticos.",
    "Los bosques de algas marinas (kelp) pueden crecer hasta 60 centímetros por día y capturan carbono hasta 20 veces más rápido que los bosques terrestres.",
    "La desertificación afecta directamente a más de 1,500 millones de personas que dependen de tierras degradadas para sobrevivir.",
    "El reciclaje de acero ahorra alrededor del 74% de la energía necesaria para producirlo a partir de materias primas vírgenes.",
    "El 90% de los desastres naturales registrados en las últimas décadas están relacionados con el clima y el agua (inundaciones, tormentas, sequías).",
    "El black carbon (hollín) depositado sobre la nieve y el hielo oscurece su superficie y acelera su derretimiento al absorber más calor.",
    "Un vuelo comercial de ida y vuelta entre América y Europa genera aproximadamente entre 1.5 y 2 toneladas de CO2 por pasajero.",
    "Los ecosistemas terrestres y marinos absorben juntos poco más de la mitad de todas las emisiones humanas de CO2 cada año.",
    "La sobrepesca ha llevado a que más de un tercio de las poblaciones mundiales de peces marinos se exploten a niveles biológicamente insostenibles.",
    "Las turbinas eólicas modernas pueden generar en una sola rotación de sus aspas suficiente electricidad para abastecer un hogar durante todo un día.",
    "Los parques urbanos y las áreas verdes pueden reducir la temperatura de las ciudades entre 1 °C y 4 °C, mitigando el efecto de isla de calor.",
    "El 80% de la biodiversidad terrestre del mundo habita en los bosques.",
    "La producción de un solo par de jeans requiere alrededor de 7,500 litros de agua desde el cultivo del algodón hasta el teñido final.",
    "Las sequías han aumentado en frecuencia y duración un 29% desde el año 2000 en comparación con las dos décadas anteriores.",
    "El océano Austral (alrededor de la Antártida) absorbe cerca del 40% de todo el CO2 capturado por los océanos del planeta.",
    "La contaminación acústica submarina generada por barcos y sonares interfiere con la comunicación, orientación y caza de ballenas y delfines.",
    "Plantar árboles nativos en lugar de monocultivos captura más carbono a largo plazo y restaura la biodiversidad local.",
    "El sector agrícola y el cambio de uso de suelo representan cerca del 22% de las emisiones globales de gases de efecto invernadero.",
    "Cada grado centígrado de calentamiento atmosférico permite que el aire retenga un 7% más de vapor de agua, intensificando las lluvias torrenciales.",
    "Los techos verdes y jardines verticales en edificios ayudan a aislar térmicamente las viviendas y reducen el uso de aire acondicionado hasta en un 25%.",
    "Más del 40% de la población mundial vive a menos de 100 kilómetros de la costa, en zonas vulnerables al aumento del nivel del mar y marejadas.",
    "La transición hacia energías renovables y eficiencia energética podría lograr más del 90% de las reducciones de CO2 necesarias para frenar el calentamiento global.",
]

EXPLICACIONES = [
    ("¿Qué es el CO2 (Dióxido de carbono)?", "Es un gas incoloro presente de forma natural en la atmósfera, pero que se libera en exceso al quemar combustibles fósiles como petróleo, carbón y gas. Actúa como una manta que atrapa el calor del Sol y calienta el planeta."),
    ("¿Qué es el Efecto Invernadero?", "Es un fenómeno natural donde ciertos gases de la atmósfera retienen parte del calor del Sol para mantener la Tierra habitable. El problema actual es que las actividades humanas aumentaron demasiado esos gases y están sobrecalentando el planeta."),
    ("¿Qué es la Huella de Carbono?", "Es la cantidad total de gases de efecto invernadero que genera una persona, empresa o producto de forma directa o indirecta (por ejemplo, al usar electricidad, viajar en auto o comprar ropa nueva)."),
    ("¿Qué es el Permafrost?", "Es una capa de suelo, roca o sedimento que permanece congelada de forma continua durante al menos dos años en regiones muy frías como el Ártico. Al derretirse, libera enormes cantidades de metano y CO2 atrapados."),
    ("¿Qué son los Microplásticos?", "Son fragmentos diminutos de plástico de menos de 5 milímetros que provienen de la degradación de botellas, bolsas o ropa sintética. Terminan en los océanos, en los animales marinos e incluso en el agua que bebemos."),
    ("¿Qué es la Acidificación de los Océanos?", "Ocurre cuando el mar absorbe demasiado dióxido de carbono de la atmósfera, provocando una reacción química que vuelve el agua más ácida y debilita las conchas y esqueletos de corales, almejas y otros organismos marinos."),
    ("¿Qué es el Efecto Albedo?", "Es la capacidad de una superficie para reflejar la luz solar. El hielo y la nieve blancos reflejan casi todo el calor hacia el espacio, pero al derretirse dejan expuesto el océano oscuro, que absorbe más calor y acelera el deshielo."),
    ("¿Qué son las Energías Renovables?", "Son fuentes de energía limpias obtenidas de recursos naturales que no se agotan, como la luz del Sol (solar), el viento (eólica), el agua en movimiento (hidráulica) o el calor interno de la Tierra (geotérmica)."),
    ("¿Qué es el Blanqueamiento de Coral?", "Sucede cuando el agua del océano se calienta demasiado y los corales expulsan las algas microscópicas que viven dentro de ellos y les dan color y alimento. Si el calor dura mucho, el coral muere."),
    ("¿Qué es el Gas Metano (CH4)?", "Es un gas de efecto invernadero muy potente emitido por la ganadería, los vertederos de basura, los humedales y la extracción de gas natural. Aunque dura menos tiempo en el aire que el CO2, atrapa muchísimo más calor."),
    ("¿Qué es la Capa de Ozono?", "Es una franja de gas en la estratosfera que actúa como escudo protegiendo a los seres vivos de los rayos ultravioleta (UV) dañinos del Sol. No es lo mismo que el cambio climático, aunque ambos afectan la atmósfera."),
    ("¿Qué son los Combustibles Fósiles?", "Son fuentes de energía como el carbón, el petróleo y el gas natural que se formaron hace millones de años a partir de restos de plantas y animales enterrados. Al quemarlos para generar energía liberan CO2 acumulado."),
    ("¿Qué es la Deforestación?", "Es la tala o quema masiva de bosques y selvas para usar la tierra en agricultura, ganadería o ciudades. Reduce la capacidad del planeta para absorber CO2 y destruye el hogar de miles de especies."),
    ("¿Qué es la Biodiversidad?", "Es la variedad de todas las formas de vida en la Tierra (animales, plantas, hongos y microorganismos) y los ecosistemas donde habitan. Cada especie cumple un papel clave para mantener el equilibrio natural."),
    ("¿Qué es el Desarrollo Sostenible?", "Es satisfacer nuestras necesidades actuales (energía, comida, transporte) sin destruir los recursos naturales ni comprometer el bienestar de las futuras generaciones."),
]

usados = []
explicaciones_usadas = []


@bot.event
async def on_ready():
    print(f"Conectado como {bot.user}")


@bot.command()
async def ecofacto(ctx):
    if len(usados) == len(ECOFACTOS):
        usados.clear()
    if len(explicaciones_usadas) == len(EXPLICACIONES):
        explicaciones_usadas.clear()

    tipo = random.choice(["facto", "explicacion"])

    if tipo == "facto":
        disponibles = [dato for dato in ECOFACTOS if dato not in usados]
        mensaje_elegido = random.choice(disponibles)
        usados.append(mensaje_elegido)

        embed = discord.Embed(
            title="🌍 EcoFacto Científico",
            description=mensaje_elegido,
            color=discord.Color.green(),
        )
    else:
        disponibles = [exp for exp in EXPLICACIONES if exp not in explicaciones_usadas]
        titulo_exp, texto_exp = random.choice(disponibles)
        explicaciones_usadas.append((titulo_exp, texto_exp))

        embed = discord.Embed(
            title=f"📘 EcoConcepto: {titulo_exp}",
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


bot.run("TU_TOKEN")
