# Arke — Personal Fork (`mertkarakol/Arke`)

**English** · [Türkçe](#türkçe)

> [!IMPORTANT]
> This is an **unofficial personal fork** of [Koimsurai/Arke](https://github.com/Koimsurai/Arke), not affiliated with or endorsed by the upstream project.
> Licensed under **[AGPL-3.0-only](LICENSE)**.

## Latest Fork Release

| | |
| --- | --- |
| **Release** | [`latest-fork` (Windows x64, pre-release)](https://github.com/mertkarakol/Arke/releases/tag/latest-fork) |
| **Upstream base** | [`Koimsurai/Arke` `v0.15.0`](https://github.com/Koimsurai/Arke/releases/tag/v0.15.0) |
| **Build commit** | [`300e09af`](https://github.com/mertkarakol/Arke/tree/300e09af6b2097e963c8329b6689f2983d3bff76) (`my-patches`) |
| **SHA-256 (`arke.exe`)** | `888dd283e7047790084bf4f05e5563801b1818ad93f9b815f36097fe831af269` |
| **Signature** | Self-signed Authenticode SHA-256 (`CN=Arke Local Build (mertkarakol)`, Thumbprint: `E9056A517E2922A759BA54610744E9B685BED230`) |
| **Verification** | `verify-fork-patches.py` (OK), `cargo xtask i18n check` (OK), `access_tests` (18/18 passed) |

## What's Added in This Fork

Compared to upstream `Koimsurai/Arke` `v0.15.0`, this fork includes:

- **Turkish (`tr`) localization** — registered Turkish (`Türkçe`) language entry and translations across all 10 locale YAML files (`2,005 / 2,225` keys; `220` newly added `v0.15.0` keys currently fall back to English).
- **Turkish menu access keys** — resolved menu access key collisions and updated `access_tests`.
- **Auto-updates disabled by default** — `update_auto: false` so upstream updates do not silently overwrite fork builds.
- **Narrow split-pane UI fixes** — prevented overflow and clipping in narrow split-pane windows (`top_bar.rs`, `status_chip.rs`, `list.rs`).
- **Window bounds safeguard** — ignored degenerate saved window bounds on save and restore (`window_place.rs`, `session_save.rs`).
- **Short date format adjustment** — dropped the trailing dot in yearless short date patterns (`shell.rs`).
- **Fork maintenance tooling** — `scripts/update-local.ps1` (in-place updater preserving `%APPDATA%\Arke`), `scripts/verify-fork-patches.py` (patch, locale, and `.gitignore` `*.pfx` warning checks), and `*.pfx` in `.gitignore`.

## Download & Update

Download `arke-windows-x64.zip` from [`latest-fork`](https://github.com/mertkarakol/Arke/releases/tag/latest-fork) and extract it. It contains:

- `arke.exe` — signed portable executable
- `update-local.ps1` — signed in-place updater (verifies SHA-256, backs up previous `arke.exe` to `.bak`, clears the download mark, keeps `%APPDATA%\Arke` settings/tabs/workspaces intact)
- `arke.exe.sha256` — SHA-256 checksum
- `arke-codesign.cer` — **public** certificate only (no private key is ever included or committed)

You can run `arke.exe` directly, or update an existing installation in place:

```powershell
.\update-local.ps1 -InstallDir "$env:LOCALAPPDATA\Arke" -Relaunch
```

## Windows SmartScreen Note

This build is signed with a **self-signed** certificate (upstream official releases are unsigned). Because a self-signed certificate is not automatically trusted on other PCs, SmartScreen may prompt on first run. You can:

- Right-click `arke.exe` → **Properties** → check **Unblock** (or click **More info** → **Run anyway**),
- Run `update-local.ps1` (removes the download mark automatically), or
- Optionally trust the included public `arke-codesign.cer` certificate after verifying the release.

---

<a id="türkçe"></a>

# Arke — Kişisel Fork (`mertkarakol/Arke`)

[English](#arke--personal-fork-mertkarakolarke) · **Türkçe**

> [!IMPORTANT]
> Bu depo, [Koimsurai/Arke](https://github.com/Koimsurai/Arke) projesinin **resmi olmayan kişisel bir fork'udur**; orijinal geliştiriciyle bağlantısı yoktur veya onun tarafından onaylanmamıştır.
> **[AGPL-3.0-only](LICENSE)** lisansı altında sunulmaktadır.

## Son Fork Sürümü

| | |
| --- | --- |
| **Release** | [`latest-fork` (Windows x64, pre-release)](https://github.com/mertkarakol/Arke/releases/tag/latest-fork) |
| **Temel alınan upstream sürüm** | [`Koimsurai/Arke` `v0.15.0`](https://github.com/Koimsurai/Arke/releases/tag/v0.15.0) |
| **Derleme commit'i** | [`300e09af`](https://github.com/mertkarakol/Arke/tree/300e09af6b2097e963c8329b6689f2983d3bff76) (`my-patches`) |
| **SHA-256 (`arke.exe`)** | `888dd283e7047790084bf4f05e5563801b1818ad93f9b815f36097fe831af269` |
| **İmza** | Kendinden imzalı Authenticode SHA-256 (`CN=Arke Local Build (mertkarakol)`, Thumbprint: `E9056A517E2922A759BA54610744E9B685BED230`) |
| **Doğrulama** | `verify-fork-patches.py` (OK), `cargo xtask i18n check` (OK), `access_tests` (18/18 geçti) |

## Bu Fork'ta Orijinal Arke'ye Ek Olarak Neler Var?

Orijinal `Koimsurai/Arke` `v0.15.0` sürümüne ek olarak bu fork şunları içerir:

- **Türkçe (`tr`) dil desteği** — Türkçe (`Türkçe`) dil kaydı ve 10 yerelleştirme YAML dosyasındaki çeviriler (`2.005 / 2.225` anahtar; `v0.15.0` ile yeni gelen `220` anahtar şimdilik İngilizce olarak gösterilir).
- **Türkçe menü erişim tuşları** — menü erişim tuşu çakışmaları giderildi ve `access_tests` güncellendi.
- **Otomatik güncelleme varsayılan olarak kapalı** — fork derlemelerinin upstream sürümleri tarafından sessizce ezilmemesi için `update_auto: false`.
- **Dar bölünmüş pencere (split-pane) UI düzeltmeleri** — dar pencerelerde taşma ve kırpılma sorunları giderildi (`top_bar.rs`, `status_chip.rs`, `list.rs`).
- **Pencere boyutu/konumu koruması** — bozuk/sıfırlanmış pencere sınırlarının kaydedilmesi ve geri yüklenmesi engellendi (`window_place.rs`, `session_save.rs`).
- **Kısa tarih biçimi düzeltmesi** — yıl içermeyen kısa tarih biçimlerinin sonundaki nokta kaldırıldı (`shell.rs`).
- **Fork bakım araçları** — `%APPDATA%\Arke` ayarlarını koruyarak güncelleme yapan `scripts/update-local.ps1`, yama/çeviri ve `.gitignore` `*.pfx` öneri kontrolü yapan `scripts/verify-fork-patches.py` ile `.gitignore` içine `*.pfx` kuralı.

## İndirme ve Güncelleme

[`latest-fork`](https://github.com/mertkarakol/Arke/releases/tag/latest-fork) sayfasından `arke-windows-x64.zip` paketini indirip çıkartın. Paket içeriği:

- `arke.exe` — imzalı taşınabilir (portable) uygulama
- `update-local.ps1` — imzalı yerinde güncelleyici (SHA-256 doğrular, önceki `arke.exe` dosyasını `.bak` olarak yedekler, indirme engelini kaldırır, `%APPDATA%\Arke` altındaki ayar/sekme/çalışma alanlarını korur)
- `arke.exe.sha256` — SHA-256 doğrulama özeti
- `arke-codesign.cer` — **yalnızca açık** sertifika (özel `.pfx` anahtarı hiçbir zaman pakete veya repoya eklenmez)

`arke.exe` dosyasını doğrudan çalıştırabilir ya da mevcut kurulumu ayarlarınızı kaybetmeden güncelleyebilirsiniz:

```powershell
.\update-local.ps1 -InstallDir "$env:LOCALAPPDATA\Arke" -Relaunch
```

## Windows SmartScreen Notu

Bu derleme **kendinden imzalı (self-signed)** bir sertifikayla imzalanmıştır (orijinal Arke sürümleri de imzasızdır). Başka bilgisayarlarda Windows bu sertifikayı otomatik olarak güvenilir tanımayacağından ilk çalıştırmada SmartScreen uyarısı çıkabilir:

- `arke.exe` → Sağ tık → **Özellikler** → **Engellemeyi kaldır** işaretleyebilir (veya **Ek bilgi** → **Yine de çalıştır** diyebilirsiniz),
- `update-local.ps1` çalıştırabilirsiniz (indirme işaretini otomatik kaldırır),
- İsterseniz sürümü doğruladıktan sonra paketteki açık `arke-codesign.cer` sertifikasını güvenilen sertifikalara ekleyebilirsiniz.
