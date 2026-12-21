import { CAROL_TRACKS, type CarolTrackId } from '../audio/carolLyrics';
import type { GpuTier } from '../utils/webglSupport';

interface ColophonFooterProps {
  gpuTier: GpuTier;
  gpuRenderer?: string;
  activeTrackId: CarolTrackId;
}

export function ColophonFooter({
  gpuTier,
  gpuRenderer,
  activeTrackId,
}: ColophonFooterProps) {
  const activeTrack = CAROL_TRACKS.find((t) => t.id === activeTrackId) ?? CAROL_TRACKS[0];

  return (
    <footer className="colophon-footer" aria-label="Tư liệu lịch sử và ghi chú kỹ thuật">
      <div className="colophon-grid">
        <div>
          <h2 className="colophon-heading">Nguồn khảo cứu &amp; Lưu trữ Bảo tàng</h2>
          <p className="colophon-text">
            <em>Chronographus anni 354</em> (Niên biểu Filocalus, Rôma) · Biên niên sử Strasbourg
            (1605) · Tư liệu vùng Sápmi về <em>Rangifer tarandus</em> · Kiệt tác sơn dầu{' '}
            <em>Het Sint-Nicolaasfeest</em> của Jan Steen (1665–1668, Rijksmuseum Amsterdam,
            SK-A-385) · Đại phong cầm Thánh đường Sainte-Cécile d’Albi · Tổng phổ <em>Shchedryk</em>{' '}
            của Mykola Leontovych (1916–1919).
          </p>
        </div>

        <div>
          <h2 className="colophon-heading">Kiến trúc 3D WebGL &amp; Tối ưu 60 FPS</h2>
          <p className="colophon-text">
            Sân khấu Cung thánh 3D duy nhất với 5 đại hồng chung đúc đồng (Lathe PBR), 36 ống Đại
            phong cầm cộng hưởng phổ âm FFT trực tiếp, đổ bóng nướng một khung hình (Baked Contact
            Shadows), tự động dừng vòng lặp đồ họa khi cuộn khuất màn hình và bộ tuyết rơi Canvas2D
            pre-baked sprite mượt mà.
          </p>
          <p className="colophon-text">
            Trạng thái đồ họa:{' '}
            <span className="colophon-code">
              {gpuTier === 'none'
                ? '4K Exhibition Fallback'
                : `${gpuTier.toUpperCase()} WebGL PBR${gpuRenderer ? ` · ${gpuRenderer.slice(0, 32)}` : ''}`}
            </span>
          </p>
        </div>

        <div>
          <h2 className="colophon-heading">Thư viện Thanh âm Hợp xướng có lời</h2>
          <p className="colophon-text">
            Tích hợp sẵn các bản thu lưu trữ tại thư mục{' '}
            <span className="colophon-code">public/audio/</span>:{' '}
            <span className="colophon-code">carol-english-choir.mp3</span> (Hợp xướng tiếng Anh có
            lời), <span className="colophon-code">shchedryk-choir-vocals.ogg</span> (Hợp xướng
            Ukraina 1969 của M. Krechko),{' '}
            <span className="colophon-code">carol-symphonic-band.mp3</span> (USAF Heritage Band)
            cùng bộ tổng hợp tách 5 bè SATB &amp; Chuông đồng qua hồi âm giáo đường Web Audio API.
          </p>
          <p className="colophon-text">
            Bản thu đang chọn: <span className="colophon-code">{activeTrack.titleVi}</span>
          </p>
        </div>
      </div>

      <div className="colophon-bottom">
        <span>NOCTURNE &amp; LITURGY · OBSIDIAN HERITAGE &amp; 3D CATHEDRAL SANCTUARY</span>
        <span>TYPOGRAPHY: CORMORANT GARAMOND · NEWSREADER · BE VIETNAM PRO · JETBRAINS MONO</span>
      </div>
    </footer>
  );
}
