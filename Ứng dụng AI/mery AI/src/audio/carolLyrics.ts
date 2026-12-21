export type CarolTrackId =
  | 'english-choir'
  | 'ukrainian-shchedryk'
  | 'symphonic-band'
  | 'interactive-stems';

export interface CarolTrackMeta {
  id: CarolTrackId;
  titleVi: string;
  subtitleVi: string;
  badge: string;
  url?: string;
  hasVocals: boolean;
}

export const CAROL_TRACKS: CarolTrackMeta[] = [
  {
    id: 'english-choir',
    titleVi: 'Carol of the Bells · Hợp xướng tiếng Anh',
    subtitleVi: 'Thu âm dàn hợp xướng hát trực tiếp có lời · “Hark! How the bells…”',
    badge: 'CÓ LỜI · CHOIR',
    url: '/audio/carol-english-choir.mp3',
    hasVocals: true,
  },
  {
    id: 'ukrainian-shchedryk',
    titleVi: 'Shchedryk · Hợp xướng Ukraina (1969)',
    subtitleVi: 'Dàn hợp xướng A Cappella nguyên bản tiếng Ukraina · Nhạc trưởng M. Krechko',
    badge: 'CÓ LỜI · NGUYÊN BẢN',
    url: '/audio/shchedryk-choir-vocals.ogg',
    hasVocals: true,
  },
  {
    id: 'symphonic-band',
    titleVi: 'Giao hưởng Hòa nhạc (USAF Heritage Band)',
    subtitleVi: 'Bản hòa tấu đại giao hưởng thính phòng độ phân giải cao',
    badge: 'GIAO HƯỞNG',
    url: '/audio/carol-symphonic-band.mp3',
    hasVocals: false,
  },
  {
    id: 'interactive-stems',
    titleVi: 'Chế độ Tách 5 Bè Đối Âm (Web Audio)',
    subtitleVi: 'Tự do Solo / Mute riêng từng bè Soprano, Alto, Tenor, Bass & Chuông đồng',
    badge: 'TÁCH 5 BÈ',
    hasVocals: false,
  },
];

export interface LyricCue {
  startSec: number;
  endSec: number;
  original: string;
  translationVi: string;
}

/**
 * Timestamps verified directly against public/audio/carol-english-choir.mp3
 */
export const ENGLISH_CAROL_LYRICS: LyricCue[] = [
  {
    startSec: 0,
    endSec: 4.3,
    original: '— Dàn hợp xướng lấy hơi giữa vòm giáo đường tĩnh lặng —',
    translationVi: 'Âm vang thánh đường mở ra trước nhịp chuông đầu tiên…',
  },
  {
    startSec: 4.3,
    endSec: 8.8,
    original: 'Hark! How the bells, sweet silver bells, all seem to say, “Throw cares away.”',
    translationVi: 'Lắng nghe tiếng chuông bạc ngân vang, khẽ nhủ lòng buông mọi âu lo.',
  },
  {
    startSec: 8.8,
    endSec: 13.2,
    original: 'Christmas is here, bringing good cheer, to young and old, meek and the bold.',
    translationVi: 'Giáng sinh đã về mang niềm hân hoan, tới người già trẻ, hiền hòa hay dũng cảm.',
  },
  {
    startSec: 13.2,
    endSec: 17.4,
    original: 'Ding, dong, ding, dong, that is their song, with joyful ring, all caroling.',
    translationVi: 'Đinh, đông, đinh, đông — khúc ca ngân nga, hòa nhịp chuông vui khắp nơi đồng ca.',
  },
  {
    startSec: 17.4,
    endSec: 21.8,
    original: 'One seems to hear words of good cheer, from everywhere, filling the air.',
    translationVi: 'Ngỡ như vang lên lời chúc an lành, từ muôn phương trời tràn ngập không gian.',
  },
  {
    startSec: 21.8,
    endSec: 26.0,
    original: 'Oh, how they pound, raising the sound, o’er hill and dale, telling their tale.',
    translationVi: 'Ôi tiếng chuông dồn dâng cao âm vang, vượt qua đồi thung kể câu chuyện đêm thánh.',
  },
  {
    startSec: 26.0,
    endSec: 30.2,
    original: 'Gaily they ring while people sing, songs of good cheer, Christmas is here!',
    translationVi: 'Rộn rã chuông ngân hòa tiếng người hát, khúc ca hân hoan: Giáng sinh đã về!',
  },
  {
    startSec: 30.2,
    endSec: 34.4,
    original: 'Merry, merry, merry, merry Christmas! Merry, merry, merry, merry Christmas!',
    translationVi: 'An lành, rộn ràng, Giáng sinh an lành! Chúc mừng mùa Giáng sinh an lành!',
  },
  {
    startSec: 34.4,
    endSec: 38.6,
    original: 'On, on they send, on without end, their joyful tone to every home.',
    translationVi: 'Âm vang nối dài không bao giờ dứt, gửi thanh âm hân hoan tới mọi mái nhà.',
  },
  {
    startSec: 38.6,
    endSec: 46.5,
    original: 'Hark! How the bells, sweet silver bells… Christmas is here, bringing good cheer.',
    translationVi: 'Lắng nghe tiếng chuông bạc ngân vang… Giáng sinh đã về mang trọn bình an.',
  },
  {
    startSec: 46.5,
    endSec: 54.0,
    original: 'Ding, dong, ding, dong, that is their song… words of good cheer filling the air.',
    translationVi: 'Đinh, đông, đinh, đông khúc ca hợp xướng… lời chúc an lành lan tỏa trong đêm.',
  },
  {
    startSec: 54.0,
    endSec: 63.0,
    original: 'Oh, how they pound, raising the sound! Gaily they ring while people sing!',
    translationVi: 'Cao trào bốn bè vang dội thánh đường! Tiếng chuông hòa cùng muôn giọng hợp xướng!',
  },
  {
    startSec: 63.0,
    endSec: 71.0,
    original: 'Merry, merry, merry, merry Christmas! On, on they send, on without end…',
    translationVi: 'Mùa Giáng sinh an lành lan tỏa mãi không ngừng nghỉ…',
  },
  {
    startSec: 71.0,
    endSec: 90.0,
    original: 'Their joyful tone to every home — Ding, dong, ding, dong!',
    translationVi: 'Gửi thanh âm an lành đến mọi mái ấm — Đinh, đông, đinh, đông!',
  },
];

/**
 * Timestamps verified directly against public/audio/shchedryk-choir-vocals.ogg (Krechko Choir, 1969)
 */
export const UKRAINIAN_SHCHEDRYK_LYRICS: LyricCue[] = [
  {
    startSec: 0,
    endSec: 7.8,
    original: 'Щедрик, щедрик, щедрівочка, прилетіла ластівочка…',
    translationVi: 'Khúc hát mùa hào phóng ngân lên, cánh chim én nhỏ đã bay về…',
  },
  {
    startSec: 7.8,
    endSec: 12.4,
    original: 'Стала собі щебетати, господаря викликати…',
    translationVi: 'Chim đậu bên hiên khẽ hót vang, gọi chủ nhà bước ra lắng nghe…',
  },
  {
    startSec: 12.4,
    endSec: 16.8,
    original: '«Вийди, вийди, господарю, подивися на кошару…»',
    translationVi: '“Hãy bước ra đi, người chủ nhà ơi, hãy nhìn ra bãi cỏ thanh bình…”',
  },
  {
    startSec: 16.8,
    endSec: 21.4,
    original: 'Там овечки покотились, а ягнички народились.',
    translationVi: 'Đàn cừu ngoài kia đã sinh sôi, bao chú cừu non chào đời giữa mùa mới.',
  },
  {
    startSec: 21.4,
    endSec: 29.8,
    original: 'В тебе товар весь хороший, будеш мати мірку грошей!',
    translationVi: 'Mùa màng gia sản đều trù phú, phúc lộc vẹn tròn đến với gia đình!',
  },
  {
    startSec: 29.8,
    endSec: 38.2,
    original: 'Хоч не гроші, то полова, в тебе жінка чорноброва.',
    translationVi: 'Dẫu tiền tài có là phù du, bên cạnh vẫn vẹn nguyên tình thân ấm áp.',
  },
  {
    startSec: 38.2,
    endSec: 85.0,
    original: 'Щедрик, щедрик, щедрівочка, прилетіла ластівочка…',
    translationVi: 'Khúc ca Shchedryk bốn nốt xoay tròn mãi vang vọng giữa đêm đông.',
  },
];

export function getActiveLyric(trackId: CarolTrackId, timeSec: number): LyricCue | null {
  const list =
    trackId === 'english-choir'
      ? ENGLISH_CAROL_LYRICS
      : trackId === 'ukrainian-shchedryk'
        ? UKRAINIAN_SHCHEDRYK_LYRICS
        : null;
  if (!list) return null;
  for (let i = list.length - 1; i >= 0; i--) {
    if (timeSec >= list[i].startSec) return list[i];
  }
  return list[0];
}
