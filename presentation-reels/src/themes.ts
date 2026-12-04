export type Theme = {
  id: 'desert' | 'space';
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
