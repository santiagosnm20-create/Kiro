// Datos centralizados de los cafes Be Critical Coffee.
//
// NOTA IMPORTANTE: Be Critical Coffee es una marca real de cafe de especialidad
// colombiano fundada por medicos (enfoque en "salud y ciencia"), con granos de
// puntaje SCA mayor a 82 puntos y origen 100% colombiano. Su catalogo y precios
// exactos se gestionan por Instagram/WhatsApp y no fueron accesibles publicamente,
// por lo que los nombres, lotes y precios (en pesos colombianos, bolsa de 250 g)
// aqui listados son REPRESENTATIVOS y faciles de editar. Reemplaza estos valores
// por los oficiales cuando los tengas a la mano.

export interface CoffeeProduct {
  slug: string;
  name: string;
  origin: string;
  region: string;
  flag: string;
  notes: string;
  tastingNotes: string[];
  roast: number; // 1 a 4
  roastLabel: string;
  price: string;
  weight: string;
  process: string;
  variety: string;
  altitude: string;
  scaScore: number;
  acidity: string; // bajo / medio / alto
  body: string;
  badge: string | null;
  image: string;
  heroImage: string;
  description: string;
  longDescription: string;
  recommendedMethods: string[]; // slugs de methods.ts
  producer: string;
}

const W = '?w=800&q=80';
const H = '?w=1600&q=80';

export const products: CoffeeProduct[] = [
  {
    slug: 'huila-supremo',
    name: 'Huila Supremo',
    origin: 'Colombia',
    region: 'Pitalito, Huila',
    flag: '🇨🇴',
    notes: 'Panela, naranja, chocolate con leche',
    tastingNotes: ['Panela', 'Naranja dulce', 'Chocolate con leche', 'Final acaramelado'],
    roast: 2,
    roastLabel: 'Medio',
    price: '$38.000',
    weight: '250 g en grano',
    process: 'Lavado',
    variety: 'Caturra, Castillo',
    altitude: '1.650 - 1.850 msnm',
    scaScore: 84,
    acidity: 'Media',
    body: 'Medio',
    badge: 'Mas vendido',
    image: 'https://images.unsplash.com/photo-1559056199-641a0ac8b55e' + W,
    heroImage: 'https://images.unsplash.com/photo-1559056199-641a0ac8b55e' + H,
    description: 'Nuestro cafe insignia del Huila: dulce, equilibrado y reconfortante.',
    longDescription:
      'Cultivado en las laderas de Pitalito, una de las regiones cafeteras mas premiadas de Colombia, este lote lavado ofrece un perfil dulce y equilibrado. Su dulzor a panela se entrelaza con una acidez citrica suave de naranja y un cuerpo redondo achocolatado. Es el cafe perfecto para el dia a dia y para quienes empiezan a explorar el cafe de especialidad.',
    recommendedMethods: ['v60-pour-over', 'chemex', 'french-press'],
    producer: 'Caficultores asociados de Pitalito',
  },
  {
    slug: 'narino-altura',
    name: 'Narino Altura',
    origin: 'Colombia',
    region: 'La Union, Narino',
    flag: '🇨🇴',
    notes: 'Frutos rojos, caramelo, citricos',
    tastingNotes: ['Frutos rojos', 'Caramelo', 'Mandarina', 'Acidez vibrante'],
    roast: 1,
    roastLabel: 'Ligero',
    price: '$44.000',
    weight: '250 g en grano',
    process: 'Lavado',
    variety: 'Caturra',
    altitude: '1.900 - 2.300 msnm',
    scaScore: 86,
    acidity: 'Alta',
    body: 'Ligero-Medio',
    badge: 'Gran altura',
    image: 'https://images.unsplash.com/photo-1453614512568-c4024d13c247' + W,
    heroImage: 'https://images.unsplash.com/photo-1453614512568-c4024d13c247' + H,
    description: 'Cafe de alta montana con acidez vibrante y notas a frutos rojos.',
    longDescription:
      'Narino produce algunos de los cafes de mayor altitud del planeta. Las noches frias y los dias soleados ralentizan la maduracion del grano, concentrando azucares y desarrollando una acidez brillante y compleja. Este lote destaca por sus notas a frutos rojos y citricos, con un dulzor a caramelo que equilibra su vivacidad. Una joya para los amantes de las tazas limpias y aromaticas.',
    recommendedMethods: ['v60-pour-over', 'chemex', 'sifon'],
    producer: 'Pequenos productores de La Union',
  },
  {
    slug: 'tolima-honey',
    name: 'Tolima Honey',
    origin: 'Colombia',
    region: 'Planadas, Tolima',
    flag: '🇨🇴',
    notes: 'Miel, durazno, almendra',
    tastingNotes: ['Miel', 'Durazno', 'Almendra', 'Dulzor prolongado'],
    roast: 2,
    roastLabel: 'Medio',
    price: '$42.000',
    weight: '250 g en grano',
    process: 'Honey (semilavado)',
    variety: 'Pink Bourbon',
    altitude: '1.700 - 1.950 msnm',
    scaScore: 85,
    acidity: 'Media',
    body: 'Medio-Jugoso',
    badge: 'Proceso Honey',
    image: 'https://images.unsplash.com/photo-1611854779393-1b2da9d400fe' + W,
    heroImage: 'https://images.unsplash.com/photo-1611854779393-1b2da9d400fe' + H,
    description: 'Proceso honey que realza un dulzor jugoso y notas a miel y durazno.',
    longDescription:
      'En el proceso honey, parte del mucilago dulce del fruto se conserva durante el secado, lo que aporta un dulzor profundo y una textura jugosa. Este Pink Bourbon de Planadas combina notas a miel y durazno con un fondo de almendra y una acidez delicada. Un cafe sedoso y aromatico que demuestra el potencial de los procesos cuidadosos.',
    recommendedMethods: ['chemex', 'v60-pour-over', 'aeropress'],
    producer: 'Finca familiar en Planadas',
  },
  {
    slug: 'cauca-volcanico',
    name: 'Cauca Volcanico',
    origin: 'Colombia',
    region: 'Inza, Cauca',
    flag: '🇨🇴',
    notes: 'Cacao, mora, nuez',
    tastingNotes: ['Cacao', 'Mora', 'Nuez', 'Final largo'],
    roast: 3,
    roastLabel: 'Medio-Oscuro',
    price: '$40.000',
    weight: '250 g en grano',
    process: 'Lavado',
    variety: 'Castillo, Colombia',
    altitude: '1.750 - 2.000 msnm',
    scaScore: 84,
    acidity: 'Media-Baja',
    body: 'Alto',
    badge: null,
    image: 'https://images.unsplash.com/photo-1587734195503-904fca47e0e9' + W,
    heroImage: 'https://images.unsplash.com/photo-1587734195503-904fca47e0e9' + H,
    description: 'Suelos volcanicos que aportan cuerpo, cacao y un final prolongado.',
    longDescription:
      'Los suelos volcanicos del Cauca, ricos en minerales, dan origen a cafes con gran cuerpo y profundidad. Este lote ofrece un perfil achocolatado con notas a mora y un toque de nuez, con una acidez contenida y un final largo y envolvente. Ideal para quienes prefieren tazas intensas y reconfortantes.',
    recommendedMethods: ['french-press', 'aeropress', 'chemex'],
    producer: 'Asociacion de caficultores de Inza',
  },
  {
    slug: 'sierra-nevada-natural',
    name: 'Sierra Nevada Natural',
    origin: 'Colombia',
    region: 'Sierra Nevada, Magdalena',
    flag: '🇨🇴',
    notes: 'Frutas tropicales, vino tinto, panela',
    tastingNotes: ['Frutas tropicales', 'Vino tinto', 'Panela', 'Cuerpo exuberante'],
    roast: 2,
    roastLabel: 'Medio',
    price: '$52.000',
    weight: '250 g en grano',
    process: 'Natural',
    variety: 'Bourbon, Tipica',
    altitude: '1.200 - 1.600 msnm',
    scaScore: 87,
    acidity: 'Media',
    body: 'Alto-Jugoso',
    badge: 'Edicion especial',
    image: 'https://images.unsplash.com/photo-1524350876685-274059332603' + W,
    heroImage: 'https://images.unsplash.com/photo-1524350876685-274059332603' + H,
    description: 'Proceso natural intenso con explosion de frutas tropicales.',
    longDescription:
      'Secado con la cereza entera bajo el sol de la Sierra Nevada, este cafe natural concentra una intensa dulzura frutal. En taza despliega notas a frutas tropicales maduras, vino tinto y panela, con un cuerpo exuberante y jugoso. Es nuestra edicion especial de mayor puntaje SCA: un cafe expresivo y memorable para ocasiones especiales.',
    recommendedMethods: ['v60-pour-over', 'sifon', 'aeropress'],
    producer: 'Comunidades de la Sierra Nevada',
  },
  {
    slug: 'descafeinado-suave',
    name: 'Descafeinado Suave',
    origin: 'Colombia',
    region: 'Eje Cafetero',
    flag: '🇨🇴',
    notes: 'Chocolate, caramelo, suave acidez',
    tastingNotes: ['Chocolate', 'Caramelo', 'Panela', 'Acidez suave'],
    roast: 3,
    roastLabel: 'Medio-Oscuro',
    price: '$46.000',
    weight: '250 g en grano',
    process: 'Descafeinado con azucar de cana (EA)',
    variety: 'Castillo, Caturra',
    altitude: '1.500 - 1.800 msnm',
    scaScore: 83,
    acidity: 'Baja',
    body: 'Medio',
    badge: 'Sin cafeina',
    image: 'https://images.unsplash.com/photo-1498804103079-a6351b050096' + W,
    heroImage: 'https://images.unsplash.com/photo-1498804103079-a6351b050096' + H,
    description: 'Descafeinado natural con azucar de cana: todo el sabor, sin cafeina.',
    longDescription:
      'Fiel a nuestro enfoque de salud y ciencia, este descafeinado utiliza el metodo de azucar de cana (Etil Acetato), un proceso natural y respetuoso que conserva el caracter del grano colombiano. El resultado es una taza dulce y achocolatada, de baja acidez y cuerpo medio, perfecta para disfrutar a cualquier hora del dia sin renunciar al sabor. Conserva mas del 99,9% libre de cafeina.',
    recommendedMethods: ['french-press', 'aeropress', 'cold-brew'],
    producer: 'Caficultores del Eje Cafetero',
  },
];

export function getProduct(slug: string): CoffeeProduct | undefined {
  return products.find((p) => p.slug === slug);
}
