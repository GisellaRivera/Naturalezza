import random

def gen_mejorar():
    gen_mejorar = ["Para mejorar la calidad del aire, puedes plantar árboles, usar transporte público y reducir el uso de plásticos.",
                     "Recicla y reutiliza materiales siempre que sea posible para disminuir la contaminación.",
                        "Utiliza productos ecológicos y evita el uso de productos químicos dañinos para el medio ambiente.",
                        "Apoya y participa en campañas de limpieza de espacios naturales en tu comunidad.",
                        "Infórmate y educa a otros sobre la importancia de cuidar el medio ambiente y reducir la contaminación."]
    
    return random.choice(gen_mejorar)
def gen_basura():
    gen_basura = ["La basura (como envases & residuos) puede contaminar el suelo, el agua y el aire, haciendo de que los animales se enfermen o mueran.",
                     "El plástico es uno de los principales contaminantes y puede tardar cientos de años en descomponerse, haciendo que el agua y sus habitantes se vean en mal estado.",
                        "La quema de basura libera gases toxicos al aire, ayudando a la contaminación atmosférica y problemas respiratorios.",
                        "La acumulación de basura en áreas urbanas puede atraer plagas y generar malos olores, afectando la calidad de vida de los habitantes.",
                        "Es importante reducir, reutilizar y reciclar para reducir la cantidad de basura que generamos y su impacto en el medio ambiente."]
    
    return random.choice(gen_basura)
def manualidades():
    manualidad = random.randint(1, 4)
    if manualidad == 1:
        return "Una posible manualidad que podrías hacer con plástico sería: Decoraciones Coloridas!"
    elif manualidad == 2:
        return "Una posible manualidad que podrías hacer con plástico sería: Barcos para cruzar los 'Mares'!"
    elif manualidad == 3:
        return "Una posible manualidad que podrías hacer con plástico sería: Animales preciosos y/o chistosos!"
    
    