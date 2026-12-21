export interface MaterialSwatch {
  id: string;
  nameVi: string;
  nameEn: string;
  hex: string;
  finish: string;
  roughness: number;
  metalness: number;
}

export const MATERIAL_BIBLE_SWATCHES: Record<string, MaterialSwatch> = {
  walnut: {
    id: 'walnut',
    nameVi: 'Gỗ óc chó chạm khắc',
    nameEn: 'Carved Dark Walnut',
    hex: '#2e2017',
    finish: 'Matte oiled timber',
    roughness: 0.78,
    metalness: 0.04,
  },
  ebony: {
    id: 'ebony',
    nameVi: 'Gỗ mun hun khói',
    nameEn: 'Smoked Cathedral Ebony',
    hex: '#161311',
    finish: 'Hand-rubbed satin',
    roughness: 0.64,
    metalness: 0.06,
  },
  brass: {
    id: 'brass',
    nameVi: 'Đồng thau cổ đánh xước',
    nameEn: 'Brushed Antique Brass',
    hex: '#b98f46',
    finish: 'Anisotropic satin metal',
    roughness: 0.34,
    metalness: 0.88,
  },
  limestone: {
    id: 'limestone',
    nameVi: 'Đá vôi giáo đường cổ',
    nameEn: 'Aged Carved Limestone',
    hex: '#928878',
    finish: 'Chiseled porous stone',
    roughness: 0.91,
    metalness: 0.02,
  },
  beeswax: {
    id: 'beeswax',
    nameVi: 'Sáp ong nguyên chất',
    nameEn: 'Translucent Beeswax',
    hex: '#e7cc98',
    finish: 'Warm subsurface wax',
    roughness: 0.42,
    metalness: 0.0,
  },
  woolFelt: {
    id: 'woolFelt',
    nameVi: 'Dạ len đỏ nhựa ruồi',
    nameEn: 'Holly Crimson Wool Felt',
    hex: '#642123',
    finish: 'Dense woven wool',
    roughness: 0.95,
    metalness: 0.0,
  },
  winterPine: {
    id: 'winterPine',
    nameVi: 'Lá kim vân sam mùa đông',
    nameEn: 'Frosted Alpine Spruce',
    hex: '#1d3427',
    finish: 'Waxy botanical needles',
    roughness: 0.72,
    metalness: 0.02,
  },
  forgedIron: {
    id: 'forgedIron',
    nameVi: 'Sắt rèn thủ công',
    nameEn: 'Hand-Forged Iron',
    hex: '#252629',
    finish: 'Hammered dark patina',
    roughness: 0.56,
    metalness: 0.82,
  },
};
