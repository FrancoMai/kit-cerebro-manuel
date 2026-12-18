// 5 anuncios de la tanda (regla D12): 3 problema-solucion + 2 prospeccion.
// Textos en polaco (mercado PL). Explicacion en espanol: ../guion-anuncios.md
// Tiempos en segundos. Video vertical 1080x1920, 30 fps.

export type Escena = {
  clip?: string;
  img?: string;
  desde: number;
  dura: number;
  texto?: string;
};

export type Anuncio = {id: string; escenas: Escena[]};

const clip = (f: string) => `clips/${f}`;
const img = (f: string) => `img/${f}`;
const PORTADA = 'Nuggetsy z kurczaka z ukrytymi warzywami';

export const anuncios: Anuncio[] = [
  {
    id: 'PS1-dolor',
    escenas: [
      {clip: clip('cocina-madre.mp4'), desde: 0, dura: 3, texto: 'Szósta czterdzieści pięć. Lunchbox na jutro.'},
      {clip: clip('lunchbox-ninos.mp4'), desde: 3, dura: 7, texto: 'Warzywa wracają w pudełku. Znowu.'},
      {img: img('pagina-baza.png'), desde: 10, dura: 6, texto: PORTADA},
      {img: img('pagina-pasos.png'), desde: 16, dura: 9, texto: 'Kurczak, który dziecko zna. Warzywo w środku.'},
      {clip: clip('pollo-desgarrar.mp4'), desde: 25, dura: 5, texto: 'Mielony kurczak, marchewka, bułka tarta.'},
      {clip: clip('zanahoria.mp4'), desde: 30, dura: 5, texto: 'Zobacz przepisy.'},
    ],
  },
  {
    id: 'PS2-absolucion',
    escenas: [
      {clip: clip('bebidas-ninos.mp4'), desde: 0, dura: 4, texto: 'Nie jesteś złym rodzicem.'},
      {clip: clip('escuela-almuerzo.mp4'), desde: 4, dura: 6, texto: 'Nikt nie dał Ci gotowego planu na lunchbox.'},
      {img: img('pagina-baza.png'), desde: 10, dura: 6, texto: PORTADA},
      {img: img('pagina-baza.png'), desde: 16, dura: 9, texto: '30 przepisów w 5 bazach.'},
      {clip: clip('zanahoria-precision.mp4'), desde: 25, dura: 5, texto: 'Warzywa w środku, krok po kroku.'},
      {clip: clip('zanahoria.mp4'), desde: 30, dura: 5, texto: 'Zobacz przepisy.'},
    ],
  },
  {
    id: 'PS3-curiosidad',
    escenas: [
      {clip: clip('platter.mp4'), desde: 0, dura: 3, texto: 'Ten sam kurczak.'},
      {clip: clip('pollo-desgarrar.mp4'), desde: 3, dura: 5, texto: 'Tym razem w środku są warzywa.'},
      {img: img('pagina-receta.png'), desde: 8, dura: 10, texto: 'Składniki, czas i temperatura w airfryerze.'},
      {img: img('pagina-baza.png'), desde: 18, dura: 8, texto: PORTADA},
      {clip: clip('alitas.mp4'), desde: 26, dura: 6, texto: 'Gotowe w airfryerze.'},
      {clip: clip('zanahoria.mp4'), desde: 32, dura: 3, texto: 'Zobacz przepisy.'},
    ],
  },
  {
    id: 'PR1-historia',
    escenas: [
      {clip: clip('cocina-madre.mp4'), desde: 0, dura: 8, texto: 'Myślisz, że wystarczy schować warzywa?'},
      {clip: clip('escuela-almuerzo.mp4'), desde: 8, dura: 12, texto: 'Puree, zupy, kawałki. Raz tak, raz nie.'},
      {clip: clip('verdura-cortar.mp4'), desde: 20, dura: 8, texto: 'Dalej szukasz, z kuchni na kuchnię.'},
      {clip: clip('lunchbox-ninos.mp4'), desde: 28, dura: 10, texto: 'Brakuje gotowego przepisu, nie porad.'},
      {img: img('pagina-receta.png'), desde: 38, dura: 12, texto: 'Składniki, 3 kroki, czas i temperatura.'},
      {img: img('pagina-baza.png'), desde: 50, dura: 8, texto: PORTADA + '. Zobacz przepisy.'},
    ],
  },
  {
    id: 'PR2-historia',
    escenas: [
      {clip: clip('freir.mp4'), desde: 0, dura: 6, texto: 'Nuggetsy w airfryerze? Raz spalone, raz surowe.'},
      {clip: clip('alitas.mp4'), desde: 6, dura: 12, texto: 'Gotowe mrożonki, potem próby na oko.'},
      {clip: clip('platter.mp4'), desde: 18, dura: 10, texto: 'Za każdym razem coś nie tak.'},
      {img: img('pagina-pasos.png'), desde: 28, dura: 12, texto: 'Bo nikt nie podał czasu dla Twojego kosza.'},
      {img: img('pagina-receta.png'), desde: 40, dura: 8, texto: 'Każdy przepis ma czas i temperaturę do airfryera.'},
      {img: img('pagina-baza.png'), desde: 48, dura: 7, texto: PORTADA + '. Zobacz przepisy.'},
    ],
  },
];
