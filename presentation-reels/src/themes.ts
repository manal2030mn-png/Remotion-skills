export type Theme = {
  id: 'desert' | 'space' | 'riyadh' | 'jeddah';
  oldLatin: string;
  oldQuestion: string;
  wordArt: string;
  bullets: string[];
  newTitle: string;
  newTag: string;
  newSub: string;
  stat: {value: number; unit: string; label: string; heading: string; body: string[]};
  cardsTitle: string;
  cards: {v: string; l: string}[];
  accent: string;
  accent2: string;
};

export const desert: Theme = {
  id: 'desert',
  oldLatin: 'Empty Quarter',
  oldQuestion: 'ما هو الربع الخالي؟',
  wordArt: 'الربع الخالي',
  bullets: ['أكبر صحراء رملية', 'تقع جنوب الجزيرة العربية', 'كثبان رملية عالية'],
  newTitle: 'الربع الخالي',
  newTag: 'THE EMPTY QUARTER',
  newSub: 'أكبر بحر رملي متصل في العالم',
  stat: {
    value: 650000,
    unit: 'كم²',
    label: 'المساحة التقريبية',
    heading: 'بحر من الرمال',
    body: ['تمتد كثبانه عبر أربع دول', 'وتتغير ملامحه مع كل ريح'],
  },
  cardsTitle: 'أرقام من قلب الصحراء',
  cards: [
    {v: '250م', l: 'ارتفاع الكثبان'},
    {v: '4', l: 'دول يمتد عبرها'},
    {v: '+50°', l: 'حرارة الصيف'},
  ],
  accent: '#ff8a3d',
  accent2: '#ffd08a',
};

export const space: Theme = {
  id: 'space',
  oldLatin: 'Solar System',
  oldQuestion: 'ما هو النظام الشمسي؟',
  wordArt: 'النظام الشمسي',
  bullets: ['الشمس في المركز', 'ثمانية كواكب', 'أقمار ومذنبات'],
  newTitle: 'النظام الشمسي',
  newTag: 'THE SOLAR SYSTEM',
  newSub: 'رحلة عبر ثمانية عوالم',
  stat: {
    value: 4600,
    unit: 'مليون سنة',
    label: 'عمر النظام الشمسي',
    heading: 'بداية كل شيء',
    body: ['تشكّل من سحابة غاز وغبار', 'ثم وُلدت الشمس والكواكب'],
  },
  cardsTitle: 'أرقام من الفضاء',
  cards: [
    {v: '8', l: 'كواكب'},
    {v: '1', l: 'نجم في المركز'},
    {v: '8 د', l: 'لوصول ضوء الشمس'},
  ],
  accent: '#7aa8ff',
  accent2: '#c9a8ff',
};

export const riyadh: Theme = {
  id: 'riyadh',
  oldLatin: 'Riyadh City',
  oldQuestion: 'ما هي الرياض؟',
  wordArt: 'مدينة الرياض',
  bullets: ['عاصمة المملكة', 'أبراج شاهقة', 'مدينة تكبر كل يوم'],
  newTitle: 'الرياض',
  newTag: 'RIYADH',
  newSub: 'العاصمة التي لا تنام',
  stat: {
    value: 7000000,
    unit: 'نسمة',
    label: 'عدد السكان تقريبًا',
    heading: 'قلب المملكة',
    body: ['مدينة تجمع الأصالة والحداثة', 'وأفقها يتغير كل عام'],
  },
  cardsTitle: 'أرقام من العاصمة',
  cards: [
    {v: '302م', l: 'برج المملكة'},
    {v: '267م', l: 'برج الفيصلية'},
    {v: '1932', l: 'عاصمة المملكة منذ'},
  ],
  accent: '#5b8cff',
  accent2: '#ffc46b',
};

export const jeddah: Theme = {
  id: 'jeddah',
  oldLatin: 'Jeddah City',
  oldQuestion: 'ما هي جدة؟',
  wordArt: 'مدينة جدة',
  bullets: ['على ساحل البحر الأحمر', 'نافورة الملك فهد', 'منطقة البلد التاريخية'],
  newTitle: 'جدة',
  newTag: 'JEDDAH',
  newSub: 'عروس البحر الأحمر',
  stat: {
    value: 312,
    unit: 'مترًا',
    label: 'ارتفاع نافورة الملك فهد',
    heading: 'بوابة الحرمين',
    body: ['مدينة على ضفاف البحر الأحمر', 'يلتقي فيها التاريخ بالبحر'],
  },
  cardsTitle: 'أرقام من جدة',
  cards: [
    {v: '312م', l: 'نافورة الملك فهد'},
    {v: '2014', l: 'البلد في اليونسكو'},
    {v: '+3.7', l: 'مليون نسمة'},
  ],
  accent: '#ff7a59',
  accent2: '#ffd08a',
};
