import {Pro2Theme} from './ProDeck2';

export const riyadh2: Pro2Theme = {
  title: 'الرياض',
  titleSize: 330,
  titleTop: 250,
  titleSplit: {right: 'الر', left: 'ياض', gap: 290, center: 958},
  zoomOrigin: '50% 12%',
  latin: 'RIYADH  ·  2027',
  tagline: 'العاصمة التي لا تنام',
  hero: 'riyadh_hero.jpg',
  heroCut: 'riyadh_cut.png',
  s2: {
    img: 'r_aerial.jpg',
    value: 7000000,
    suffix: '+',
    label: 'نسمة يعيشون في العاصمة',
    heading: 'قلب المملكة النابض',
    body: 'مدينة تتجدد كل يوم، تجمع الأعمال والثقافة والترفيه في أفق واحد.',
  },
  gallery: [
    {img: 'r_kingdom.jpg', label: 'برج المملكة'},
    {img: 'r_faisaliah.jpg', label: 'برج الفيصلية'},
    {img: 'r_kafd.jpg', label: 'المركز المالي'},
    {img: 'r_edge.jpg', label: 'حافة العالم'},
  ],
  s4: {
    img: 'riyadh_diriyah.jpg',
    heading: 'الدرعية',
    body: 'مهد الدولة السعودية الأولى، وحي الطريف مسجّل في قائمة اليونسكو.',
    cards: [
      {v: '302م', l: 'برج المملكة'},
      {v: '1932', l: 'عاصمة منذ'},
      {v: '2010', l: 'الطريف باليونسكو'},
    ],
  },
  accent: '#ffb347',
};

export const jeddah2: Pro2Theme = {
  title: 'جدة',
  titleSize: 330,
  titleTop: 50,
  zoomOrigin: '50% 55%',
  latin: 'JEDDAH  ·  2027',
  tagline: 'عروس البحر الأحمر',
  hero: 'jeddah_hero.jpg',
  heroCut: 'jeddah_cut.png',
  s2: {
    img: 'j_fountain.jpg',
    value: 312,
    suffix: 'م',
    label: 'ارتفاع نافورة الملك فهد',
    heading: 'أعلى نافورة في العالم',
    body: 'تنطلق مياهها فوق البحر الأحمر لتصبح أيقونة سماء جدة.',
  },
  gallery: [
    {img: 'j_balad.jpg', label: 'جدة التاريخية'},
    {img: 'jeddah_mosque.jpg', label: 'مسجد الرحمة'},
    {img: 'j_corniche.jpg', label: 'الكورنيش'},
    {img: 'j_skyline.jpg', label: 'أفق جدة'},
  ],
  s4: {
    img: 'j_sea.jpg',
    heading: 'البحر الأحمر',
    body: 'مياه فيروزية وشعاب مرجانية على امتداد ساحل جدة.',
    cards: [
      {v: '+3.7', l: 'مليون نسمة'},
      {v: '2014', l: 'البلد باليونسكو'},
      {v: '312م', l: 'النافورة'},
    ],
  },
  accent: '#ff8a5c',
};
