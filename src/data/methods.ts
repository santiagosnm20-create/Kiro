// Datos centralizados de los metodos de preparacion de cafe.
// Cada metodo tiene una guia detallada paso a paso que se renderiza
// en la pagina dinamica /metodos/[slug].

export interface BrewStep {
  title: string;
  detail: string;
}

export interface BrewMethod {
  slug: string;
  name: string;
  tagline: string;
  time: string;
  grind: string;
  difficulty: number; // 1 a 5
  ratio: string;
  temp: string;
  yield: string;
  detail: string; // resumen corto que se muestra en la tarjeta
  description: string; // descripcion para la tarjeta
  intro: string; // parrafo introductorio en la pagina de detalle
  image: string; // imagen de tarjeta
  heroImage: string; // imagen grande para la cabecera del tutorial
  equipment: string[];
  steps: BrewStep[];
  tips: string[];
  history: string;
  recommendedFor: string; // perfil de cafe recomendado
}

const W = '?w=800&q=80';
const H = '?w=1600&q=80';

export const methods: BrewMethod[] = [
  {
    slug: 'v60-pour-over',
    name: 'V60 Pour Over',
    tagline: 'Claridad y notas brillantes en cada gota',
    time: '3-4 min',
    grind: 'Medio-Fino',
    difficulty: 3,
    ratio: '1:15',
    temp: '92-94 °C',
    yield: '1 taza (250 ml)',
    detail: 'Agua a 93°C, ratio 1:15',
    description:
      'El metodo preferido de los baristas. Produce una taza limpia y brillante que resalta las notas florales y afrutadas del cafe de origen.',
    intro:
      'El V60 es el metodo de goteo por excelencia. Su cono en forma de V con 60 grados de inclinacion y sus ranuras en espiral permiten un flujo de agua constante que produce una taza extraordinariamente limpia, donde brillan las notas mas delicadas del grano. Es el favorito de los baristas de especialidad por el control total que ofrece sobre la extraccion.',
    image: 'https://images.unsplash.com/photo-1495474472287-4d71bcdd2085' + W,
    heroImage: 'https://images.unsplash.com/photo-1495474472287-4d71bcdd2085' + H,
    equipment: [
      'Dripper V60 (ceramica, vidrio o plastico)',
      'Filtros de papel V60',
      'Bascula digital con temporizador',
      'Molino de cafe (preferiblemente de muela)',
      'Hervidor de cuello de ganso',
      '15 g de cafe de especialidad',
      '250 g de agua filtrada',
    ],
    steps: [
      { title: 'Calienta el agua', detail: 'Lleva el agua filtrada a 92-94 °C. Si no tienes termometro, deja reposar el agua hirviendo unos 30-45 segundos.' },
      { title: 'Enjuaga el filtro', detail: 'Coloca el filtro en el V60 y vierte agua caliente para eliminar el sabor a papel y precalentar el dripper y la taza. Desecha esa agua.' },
      { title: 'Muele y agrega el cafe', detail: 'Muele 15 g de cafe a textura medio-fina (como sal de mesa). Agregalo al filtro y crea un pequeno crater en el centro.' },
      { title: 'Bloom (preinfusion)', detail: 'Inicia el temporizador y vierte 45 g de agua (el doble del peso del cafe). Espera 30-45 segundos mientras el cafe libera CO2 y se hincha.' },
      { title: 'Primer vertido', detail: 'Vierte en espiral desde el centro hacia afuera hasta llegar a 150 g de agua total. Manten un flujo lento y constante.' },
      { title: 'Segundo vertido', detail: 'Cuando el nivel baje, completa hasta los 250 g de agua. Evita verter directamente sobre el filtro.' },
      { title: 'Deja drenar', detail: 'La extraccion completa debe terminar entre los 3:00 y 3:30 minutos. La cama de cafe debe quedar plana y uniforme.' },
      { title: 'Sirve y disfruta', detail: 'Remueve suavemente, sirve y aprecia las notas brillantes. Deja enfriar un poco para descubrir mas matices.' },
    ],
    tips: [
      'Un tiempo de extraccion muy rapido (menos de 2:30) suele indicar molienda muy gruesa; muy lento (mas de 4:00), molienda muy fina.',
      'Vierte siempre en movimientos circulares y evita tocar las paredes del filtro.',
      'Usa agua filtrada: el 98% de tu taza es agua y su mineralidad afecta el sabor.',
    ],
    history:
      'El V60 fue creado por la empresa japonesa Hario en 2004. Su nombre viene de la "V" del cono y los 60 grados de su angulo. Rapidamente se convirtio en un icono del cafe de tercera ola en todo el mundo.',
    recommendedFor: 'Cafes de origen unico con perfiles florales, citricos y afrutados, como el Sudan Rume, el Bourbon Sidra, el Gesha y nuestros lotes naturales.',
  },
  {
    slug: 'chemex',
    name: 'Chemex',
    tagline: 'Elegancia y un cuerpo sedoso e impecable',
    time: '4-5 min',
    grind: 'Medio-Grueso',
    difficulty: 2,
    ratio: '1:16',
    temp: '92-94 °C',
    yield: '2 tazas (500 ml)',
    detail: 'Agua a 92°C, ratio 1:16',
    description:
      'Elegancia en su forma mas pura. El filtro grueso produce un cafe sedoso y delicado, perfecto para apreciar cafes de alta calidad.',
    intro:
      'La Chemex es tan hermosa que forma parte de la coleccion permanente del MoMA en Nueva York. Su grueso filtro de papel patentado retiene la mayor parte de los aceites y particulas, produciendo una taza excepcionalmente limpia, brillante y sin amargor. Ideal para compartir.',
    image: 'https://images.unsplash.com/photo-1517701604599-bb29b565090c' + W,
    heroImage: 'https://images.unsplash.com/photo-1517701604599-bb29b565090c' + H,
    equipment: [
      'Jarra Chemex (3, 6 u 8 tazas)',
      'Filtros Chemex (mas gruesos que los normales)',
      'Bascula digital con temporizador',
      'Hervidor de cuello de ganso',
      'Molino de cafe',
      '30 g de cafe de especialidad',
      '500 g de agua filtrada',
    ],
    steps: [
      { title: 'Prepara el filtro', detail: 'Abre el filtro Chemex de modo que el lado de tres capas quede contra el pico de la jarra. Esto evita que se selle el flujo de aire.' },
      { title: 'Enjuaga', detail: 'Vierte agua caliente sobre el filtro para enjuagarlo y precalentar la jarra. Desecha el agua sin retirar el filtro.' },
      { title: 'Agrega el cafe', detail: 'Muele 30 g de cafe a textura medio-gruesa (como azucar de mar). Anadelo al filtro y nivela la superficie.' },
      { title: 'Bloom', detail: 'Inicia el cronometro y vierte 60 g de agua. Espera 45 segundos para liberar los gases.' },
      { title: 'Vertidos por etapas', detail: 'Vierte en espirales lentas en intervalos, agregando agua cada vez que el nivel baje, hasta alcanzar 500 g.' },
      { title: 'Drenado final', detail: 'El proceso completo dura entre 4:00 y 5:00 minutos. Retira el filtro cuando termine de gotear.' },
      { title: 'Sirve', detail: 'Gira suavemente la jarra para homogeneizar y sirve. La Chemex mantiene el cafe caliente por mas tiempo.' },
    ],
    tips: [
      'El filtro grueso drena mas lento: usa una molienda un poco mas gruesa que en el V60.',
      'Coloca siempre las tres capas del filtro hacia el pico vertedor.',
      'Es perfecta para preparar para dos o mas personas manteniendo la calidad.',
    ],
    history:
      'La Chemex fue inventada en 1941 por el quimico aleman Peter Schlumbohm, quien aplico principios de laboratorio al diseno. Su forma de reloj de arena en vidrio borosilicato es un clasico atemporal.',
    recommendedFor: 'Cafes lavados, limpios y delicados con notas dulces, como nuestros lotes Honey y el Blend Bourbon.',
  },
  {
    slug: 'aeropress',
    name: 'AeroPress',
    tagline: 'Versatilidad total: del espresso al cold brew',
    time: '1-2 min',
    grind: 'Fino-Medio',
    difficulty: 2,
    ratio: '1:12',
    temp: '85-92 °C',
    yield: '1 taza concentrada',
    detail: 'Agua a 85-92°C, ratio 1:12',
    description:
      'Versatilidad incomparable. Desde un espresso concentrado hasta un cold brew rapido, el AeroPress se adapta a tu gusto.',
    intro:
      'Inventada por un ingeniero, la AeroPress combina inmersion y presion para producir una taza intensa, suave y con muy baja acidez en menos de dos minutos. Es practicamente indestructible, facil de limpiar y perfecta para viajar. Existen cientos de recetas, incluido un campeonato mundial dedicado a ella.',
    image: 'https://images.unsplash.com/photo-1516224498413-84ecf3a1e7fd' + W,
    heroImage: 'https://images.unsplash.com/photo-1516224498413-84ecf3a1e7fd' + H,
    equipment: [
      'AeroPress (camara, embolo y tapa)',
      'Filtros de papel AeroPress (o filtro metalico)',
      'Bascula digital',
      'Molino de cafe',
      'Hervidor',
      '17 g de cafe de especialidad',
      '200 g de agua filtrada',
    ],
    steps: [
      { title: 'Arma la AeroPress', detail: 'Coloca el filtro en la tapa, enjuagalo con agua caliente y enrosca la tapa en la camara. Coloca todo sobre tu taza o jarra.' },
      { title: 'Agrega el cafe', detail: 'Muele 17 g de cafe a textura fino-media. Agregalo a la camara y nivela.' },
      { title: 'Vierte el agua', detail: 'Inicia el cronometro y vierte 200 g de agua a 85-92 °C. Asegurate de mojar todo el cafe.' },
      { title: 'Revuelve', detail: 'Remueve suavemente durante 10 segundos con la paleta para una extraccion uniforme.' },
      { title: 'Reposo', detail: 'Coloca el embolo apenas apoyado para sellar y deja reposar hasta el segundo 1:00-1:30.' },
      { title: 'Presiona', detail: 'Presiona lenta y constantemente durante 20-30 segundos hasta escuchar un siseo. Detente al oirlo.' },
      { title: 'Diluye al gusto', detail: 'Obtendras un concentrado: agrega agua caliente para un cafe estilo americano o leche para un latte.' },
    ],
    tips: [
      'Prueba el metodo invertido para tener mas control sobre el tiempo de inmersion.',
      'Con agua mas fria (80-85 °C) obtienes una taza mas dulce y menos amarga.',
      'Es ideal para viajes: liviana, plastica e irrompible.',
    ],
    history:
      'La AeroPress fue inventada en 2005 por Alan Adler, ingeniero de Stanford y creador del frisbee Aerobie. Buscaba una sola taza rapida y sin amargor, y termino creando un fenomeno mundial.',
    recommendedFor: 'Casi cualquier cafe; brilla con granos de cuerpo medio y notas a chocolate y caramelo como nuestros lotes Honey y naturales.',
  },
  {
    slug: 'french-press',
    name: 'French Press',
    tagline: 'Cuerpo robusto y textura aterciopelada',
    time: '4 min',
    grind: 'Grueso',
    difficulty: 1,
    ratio: '1:14',
    temp: '93-96 °C',
    yield: '3-4 tazas',
    detail: 'Agua a 96°C, ratio 1:14',
    description:
      'El clasico por excelencia. Inmersion total que produce un cafe con cuerpo robusto y textura aterciopelada con aceites naturales.',
    intro:
      'La prensa francesa es el metodo de inmersion mas accesible y consistente. Al no usar filtro de papel, conserva los aceites naturales del cafe, regalando una taza con mucho cuerpo, redonda y aromatica. Es perfecta para quienes se inician y para quienes disfrutan un cafe intenso.',
    image: 'https://images.unsplash.com/photo-1572119865084-43c285814d63' + W,
    heroImage: 'https://images.unsplash.com/photo-1572119865084-43c285814d63' + H,
    equipment: [
      'Prensa francesa',
      'Bascula digital con temporizador',
      'Molino de cafe',
      'Hervidor',
      'Cuchara de madera o silicona',
      '30 g de cafe de especialidad',
      '420 g de agua filtrada',
    ],
    steps: [
      { title: 'Precalienta', detail: 'Vierte agua caliente en la prensa vacia para precalentarla y luego desechala.' },
      { title: 'Agrega el cafe', detail: 'Muele 30 g de cafe a textura gruesa (como migas de pan). Agregalo a la prensa.' },
      { title: 'Vierte el agua', detail: 'Inicia el cronometro y vierte 420 g de agua a 93-96 °C asegurando que todo el cafe quede sumergido.' },
      { title: 'Forma la costra', detail: 'A los 4 minutos se forma una costra en la superficie. Rompela revolviendo suavemente; la mayoria del cafe se hundira.' },
      { title: 'Retira la espuma', detail: 'Con dos cucharas retira la espuma y los posos que flotan para una taza mas limpia.' },
      { title: 'Presiona', detail: 'Coloca el embolo y presiona lenta y suavemente hasta el fondo.' },
      { title: 'Sirve enseguida', detail: 'Sirve de inmediato para evitar la sobreextraccion. No dejes el cafe en contacto con los posos.' },
    ],
    tips: [
      'Sirve todo el cafe al terminar; si lo dejas reposando se amarga rapidamente.',
      'Una molienda demasiado fina deja muchos sedimentos y tapa el filtro metalico.',
      'Retirar la espuma superficial mejora notablemente la limpieza de la taza.',
    ],
    history:
      'Aunque se popularizo en Francia, la primera patente del diseno moderno fue registrada por los italianos Attilio Calimani y Giulio Moneta en 1929. Hoy es uno de los metodos mas usados del mundo.',
    recommendedFor: 'Cafes de cuerpo alto con notas a frutos secos, cacao y especias, como el Maragogype, el Regional Nueces y el Galleta Mantequilla.',
  },
  {
    slug: 'sifon',
    name: 'Sifon',
    tagline: 'Ciencia y teatro en una taza cristalina',
    time: '5-6 min',
    grind: 'Medio',
    difficulty: 5,
    ratio: '1:15',
    temp: '93-95 °C',
    yield: '2 tazas',
    detail: 'Agua a 94°C, ratio 1:15',
    description:
      'Ciencia y arte unidos. Este metodo teatral utiliza la presion del vapor para crear un cafe excepcionalmente limpio y aromatico.',
    intro:
      'El sifon (o syphon) es el metodo mas espectacular del mundo del cafe. Funciona por presion de vapor y vacio: el agua sube a la camara superior, se mezcla con el cafe y al apagar el fuego regresa filtrada por efecto de succion. El resultado es una taza limpia, aromatica y casi etérea. Requiere practica, pero el espectaculo vale la pena.',
    image: 'https://images.unsplash.com/photo-1442512595331-e89e73853f31' + W,
    heroImage: 'https://images.unsplash.com/photo-1442512595331-e89e73853f31' + H,
    equipment: [
      'Cafetera de sifon (camara superior e inferior)',
      'Fuente de calor (quemador de halogeno, gas o alcohol)',
      'Filtro de tela, papel o metal para sifon',
      'Bascula y temporizador',
      'Molino de cafe',
      'Paleta de bambu para revolver',
      '24 g de cafe / 360 g de agua',
    ],
    steps: [
      { title: 'Prepara el filtro', detail: 'Coloca el filtro en la camara superior y asegura la cadena con el gancho en el tubo central.' },
      { title: 'Agua caliente abajo', detail: 'Llena la camara inferior con 360 g de agua caliente para acelerar el proceso y enciende la fuente de calor.' },
      { title: 'Ensambla', detail: 'Coloca la camara superior en angulo hasta que el agua hierva, luego asegurala derecha. El agua subira por la presion del vapor.' },
      { title: 'Agrega el cafe', detail: 'Cuando casi toda el agua este arriba, agrega 24 g de cafe molido medio y revuelve suavemente para sumergirlo.' },
      { title: 'Extraccion', detail: 'Deja extraer entre 60 y 90 segundos, dando un par de movimientos suaves para homogeneizar.' },
      { title: 'Apaga el fuego', detail: 'Retira la fuente de calor. El vacio generado succionara el cafe filtrado hacia la camara inferior.' },
      { title: 'Sirve', detail: 'Retira la camara superior con cuidado y sirve el cafe limpio y aromatico de la camara inferior.' },
    ],
    tips: [
      'Controla la intensidad del calor para mantener una ebullicion suave y constante.',
      'Manipula con cuidado: el equipo y el agua alcanzan temperaturas muy altas.',
      'El filtro de tela realza el cuerpo; el de papel, la limpieza.',
    ],
    history:
      'El sifon nacio en Europa en la decada de 1830 y fue perfeccionado en Japon, donde se elevo a un arte ceremonial. Hoy es protagonista de cafeterias de especialidad por su impacto visual.',
    recommendedFor: 'Cafes complejos y aromaticos de alta puntuacion donde quieras apreciar cada matiz, como el Sudan Rume, el Bourbon Sidra y nuestros Gesha.',
  },
  {
    slug: 'cold-brew',
    name: 'Cold Brew',
    tagline: 'Dulzor suave y baja acidez por extraccion en frio',
    time: '12-24 hrs',
    grind: 'Extra Grueso',
    difficulty: 1,
    ratio: '1:8',
    temp: 'Agua fria',
    yield: 'Concentrado (varias porciones)',
    detail: 'Agua fria, ratio 1:8',
    description:
      'Paciencia recompensada. La extraccion en frio produce un concentrado suave, dulce y con baja acidez, ideal para los dias calurosos.',
    intro:
      'El cold brew se prepara sin calor: el cafe se infusiona en agua fria durante muchas horas. Esto extrae azucares y compuestos dulces dejando atras gran parte de la acidez y el amargor. El resultado es un concentrado suave y naturalmente dulce que puedes diluir con agua, leche o hielo. Perfecto para el clima calido y para preparar con anticipacion.',
    image: 'https://images.unsplash.com/photo-1461023058943-07fcbe16d735' + W,
    heroImage: 'https://images.unsplash.com/photo-1461023058943-07fcbe16d735' + H,
    equipment: [
      'Frasco grande o jarra (o cafetera de cold brew dedicada)',
      'Filtro de tela, colador fino o filtro de papel',
      'Bascula',
      'Molino de cafe',
      '100 g de cafe de especialidad',
      '800 g de agua fria filtrada',
    ],
    steps: [
      { title: 'Muele grueso', detail: 'Muele 100 g de cafe a textura extra gruesa para evitar exceso de sedimentos y sobreextraccion.' },
      { title: 'Mezcla', detail: 'Coloca el cafe en el frasco y agrega 800 g de agua fria filtrada. Revuelve para mojar todo el cafe.' },
      { title: 'Infusiona', detail: 'Tapa y deja reposar de 12 a 24 horas en la nevera o a temperatura ambiente. Mas tiempo = mas intenso.' },
      { title: 'Filtra', detail: 'Cuela el concentrado a traves de un filtro de tela o papel. Puedes filtrar dos veces para mayor limpieza.' },
      { title: 'Almacena', detail: 'Guarda el concentrado en la nevera; se conserva en buen estado hasta por una semana.' },
      { title: 'Sirve', detail: 'Diluye el concentrado con agua o leche (1:1 o al gusto), agrega hielo y disfruta.' },
    ],
    tips: [
      'Una infusion de 16-18 horas suele ser el punto dulce para la mayoria de los cafes.',
      'Sirve sobre mucho hielo y experimenta con leche, agua tonica o un toque de citricos.',
      'El concentrado rinde para varios dias: ideal para preparar una vez por semana.',
    ],
    history:
      'La extraccion en frio tiene raices en el cafe "kyoto" japones y en metodos tradicionales de varios paises. Se popularizo globalmente en la ultima decada como una alternativa refrescante y suave.',
    recommendedFor: 'Cafes dulces y achocolatados o de proceso innovador; nuestros lotes Maracuya y Galleta Mantequilla funcionan de maravilla en frio.',
  },
];

export function getMethod(slug: string): BrewMethod | undefined {
  return methods.find((m) => m.slug === slug);
}
