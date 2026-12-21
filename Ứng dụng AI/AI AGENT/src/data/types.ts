export type Locale = 'vi' | 'en' | 'fr';

export type ContinentKey = 'all' | 'europe' | 'asia' | 'americas' | 'oceania';

export type AnatomyPartId = 'coat' | 'belt' | 'lantern' | 'sleigh' | 'pack';

export type CultureId =
  | 'vietnam'
  | 'germany'
  | 'france'
  | 'uk'
  | 'italy'
  | 'norway'
  | 'japan'
  | 'philippines'
  | 'mexico'
  | 'australia';

export interface LocalizedText {
  vi: string;
  en: string;
  fr: string;
}

export interface ChronicleEra {
  id: string;
  roman: string;
  plateCode: string;
  yearRange: string;
  coords: string;
  location: LocalizedText;
  eyebrow: LocalizedText;
  title: LocalizedText;
  lead: LocalizedText;
  body: LocalizedText;
  quote: LocalizedText;
  sourceNote: LocalizedText;
  plateCaption: LocalizedText;
  artifactTag: LocalizedText;
}

export interface CulturalStratum {
  id: 'nicholas' | 'father-christmas' | 'modern-santa';
  numeral: string;
  period: string;
  coords: string;
  region: LocalizedText;
  name: LocalizedText;
  subtitle: LocalizedText;
  robeColorHex: string;
  robeColorName: LocalizedText;
  summary: LocalizedText;
  keyTransformation: LocalizedText;
  historicalAnchor: LocalizedText;
  emblems: {
    vi: string[];
    en: string[];
    fr: string[];
  };
}

export interface AnatomyHotspot {
  id: AnatomyPartId;
  indexCode: string;
  yearOrigin: string;
  title: LocalizedText;
  materialSpec: LocalizedText;
  lineage: LocalizedText;
  description: LocalizedText;
  historicalNote: LocalizedText;
  craftDetail: LocalizedText;
}

export interface WorldTradition {
  id: CultureId;
  continent: Exclude<ContinentKey, 'all'>;
  lat: number;
  lon: number;
  coordsLabel: string;
  country: LocalizedText;
  cityFocus: LocalizedText;
  greeting: string;
  pronunciation: string;
  dateNote: LocalizedText;
  ritualTitle: LocalizedText;
  ritualDescription: LocalizedText;
  culinaryAndSymbol: LocalizedText;
  timbreLabel: LocalizedText;
  scaleNotes: string;
}

export interface UiCopy {
  docTitle: string;
  mastheadKicker: string;
  mastheadTitle: string;
  mastheadSubtitle: string;
  mastheadLead: string;
  issueMeta: string;
  scrollPrompt: string;
  navChronicle: string;
  navSanta: string;
  navAtlas: string;
  audioOn: string;
  audioOff: string;
  audioLabel: string;
  audioHint: string;
  chronicleEyebrow: string;
  chronicleHeading: string;
  chronicleIntro: string;
  vitrineLabel: string;
  cameraLabel: string;
  strataEyebrow: string;
  strataHeading: string;
  strataIntro: string;
  strataTransformationLabel: string;
  strataAnchorLabel: string;
  strataPaletteLabel: string;
  anatomyEyebrow: string;
  anatomyHeading: string;
  anatomyInstruction: string;
  anatomyDragHint: string;
  anatomyResetView: string;
  anatomyOriginLabel: string;
  anatomyMaterialLabel: string;
  anatomyLineageLabel: string;
  anatomyCraftLabel: string;
  atlasEyebrow: string;
  atlasHeading: string;
  atlasIntro: string;
  continentLabels: Record<ContinentKey, string>;
  greetingLabel: string;
  ritualLabel: string;
  symbolLabel: string;
  hearTimbreBtn: string;
  playingTimbreBtn: string;
  colophonTitle: string;
  colophonCraft: string;
  colophonNote: string;
  backToTop: string;
}
