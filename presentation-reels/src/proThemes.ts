import {ProTheme} from './ProDeck';

export const riyadhPro: ProTheme = {
  id: 'riyadh',
  title: 'الرياض',
  latin: 'RIYADH  ·  2027',
  tagline: 'العاصمة التي لا تنام',
  hero: 'riyadh_hero.jpg',
  heroCut: 'riyadh_cut.png',
  heroTitleTop: 250,
  titleSize: 330,
  titleSplit: {right: 'الر', left: 'ياض', gap: 290, center: 958},
  s2: {
    img: 'riyadh_night.jpg',
    value: 7000000,
    suffix: '+',
    label: 'نسمة يعيشون في العاصمة',
    heading: 'قلب المملكة النابض',
    body: 'مدينة تتجدد كل يوم، تجمع الأعمال والثقافة والترفيه في أفق واحد.',
  },
  s3: {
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

export const jeddahPro: ProTheme = {
  id: 'jeddah',
  title: 'جدة',
  latin: 'JEDDAH  ·  2027',
  tagline: 'عروس البحر الأحمر',
  hero: 'jeddah_hero.jpg',
  heroCut: 'jeddah_cut.png',
  heroTitleTop: 50,
  titleSize: 330,
  s2: {
    img: 'jeddah_fountain.jpg',
    value: 312,
    suffix: 'م',
    label: 'ارتفاع نافورة الملك فهد',
    heading: 'أعلى نافورة في العالم',
    body: 'تنطلق مياهها فوق البحر الأحمر لتصبح أيقونة سماء جدة.',
  },
  s3: {
    img: 'jeddah_corniche.jpg',
    heading: 'الكورنيش',
    body: 'واجهة بحرية تمتد على ساحل البحر الأحمر، وتنبض بالحياة كل مساء.',
    cards: [
      {v: '+3.7', l: 'مليون نسمة'},
      {v: '2014', l: 'البلد باليونسكو'},
      {v: '312م', l: 'النافورة'},
    ],
  },
  accent: '#ff8a5c',
};
