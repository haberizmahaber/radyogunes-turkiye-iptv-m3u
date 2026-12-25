# Radyo Güneş 94.8 FM — Türkiye IPTV & Radio M3U

[![HLS kontrolü](https://github.com/haberizmahaber/radyogunes-turkiye-iptv-m3u/actions/workflows/check-streams.yml/badge.svg)](https://github.com/haberizmahaber/radyogunes-turkiye-iptv-m3u/actions/workflows/check-streams.yml)

## Türkçe

Radyo Güneş 94.8 FM (İnegöl, Bursa, Türkiye) tarafından sunulan resmî açık yayın adreslerinin M3U listeleridir. Yayınları yeniden aktarmıyoruz; listeler doğrudan yayıncının kendi HLS sunucusuna bağlantı verir.

| Yayın | M3U listesi | Doğrudan HLS |
| --- | --- | --- |
| Görüntülü radyo (müzik) | [turkiye.m3u](https://raw.githubusercontent.com/haberizmahaber/radyogunes-turkiye-iptv-m3u/main/turkiye.m3u) | [H264/AAC HLS](https://hls.radyogunes.com/live-video/visual.m3u8) |
| Sesli radyo | [radio.m3u](https://raw.githubusercontent.com/haberizmahaber/radyogunes-turkiye-iptv-m3u/main/radio.m3u) | [AAC HLS](https://hls.radyogunes.com/live-audio/radio.m3u8) |

- Resmî web sitesi: https://www.radyogunes.com/
- Resmî logo: https://www.radyogunes.com/radiodns/logos/gunes-fm-600x600.png
- Yayın dili: Türkçe
- FM: 94.8 MHz
- Bölge: İnegöl, Bursa
- Kategori: Müzik
- IPTV-ORG kanal kimliği: `RadyoGunes.tr` · Görüntülü yayın kimliği: `RadyoGunes.tr@SD` ([onaylanan veri tabanı kaydı](https://github.com/iptv-org/database/issues/41328)). Yayın bağlantısı için ayrı IPTV-ORG stream başvurusu gereklidir.

M3U listesi adresini IPTV oynatıcınıza ekleyin. Bu depo ücretli yayın, erişim anahtarı veya yeniden yayın içermez.

## English

Official public IPTV and radio playlists for Radyo Güneş 94.8 FM, İnegöl, Bursa, Türkiye. The playlists link directly to the broadcaster's own HLS endpoints. Visual radio includes the station logo and live audio. Use the playlists above in an IPTV player. The IPTV-ORG database entry is approved: channel ID `RadyoGunes.tr`, visual feed ID `RadyoGunes.tr@SD`. The audio-only playlist is kept separate because it is not the registered SD visual feed. Inclusion in IPTV-ORG's stream playlist requires a separate stream request.

## Otomatik kontrol / Stream health

The daily GitHub Actions check reads each HLS media playlist and samples one MPEG-TS segment, then checks whether the media sequence advances. It does not download or retransmit complete broadcasts, store audio/video, change the playlists, or upload data to the broadcast server. A failed check is a monitoring signal, not proof that the station is offline for all listeners. Scheduled checks may be delayed by GitHub.

Bu depo sadece yayın bağlantılarını ve kontrol kodunu sunar; yayınların, müziğin ve logonun telif haklarını değiştirmez.
