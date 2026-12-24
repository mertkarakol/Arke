# Arke — Personal Fork (`mertkarakol/Arke`)

**English** · [Türkçe](#türkçe)

> [!IMPORTANT]
> This is an **unofficial personal fork** of [Koimsurai/Arke](https://github.com/Koimsurai/Arke), not affiliated with or endorsed by the upstream project.
> Licensed under **[AGPL-3.0-only](LICENSE)**.

## Latest Fork Release

| | |
| --- | --- |
| **Release** | [`latest-fork` — `0.15.0-fork.2` (Windows x64, pre-release)](https://github.com/mertkarakol/Arke/releases/tag/latest-fork) |
| **Upstream base** | [`Koimsurai/Arke` `v0.15.0`](https://github.com/Koimsurai/Arke/releases/tag/v0.15.0) |
| **Build commit** | [`b5cdc6e5`](https://github.com/mertkarakol/Arke/tree/b5cdc6e53a51cd4a5163f2e94e3f5983d364abe6) (`my-patches`) |
| **SHA-256 (`arke.exe`)** | `e1ac5f154be9e728404d9f9f213dad0c11fbc299e79b4d8b5444f087915f9ae3` |
| **Signature** | Unsigned (built locally without code-signing key password) |
| **Verification** | `verify-fork-patches.py` (OK), `access_tests` (18/18 passed), `home` tests (106/106 passed), Home background menu UI tests (2/2 passed) |

## What's Added in This Fork

Compared to upstream `Koimsurai/Arke` `v0.15.0`, this fork includes:

- **Home background context menu (`0.15.0-fork.2`)** — right-clicking the empty background of Home ("This PC") opens an Arke-styled menu with **Refresh** (`F5`), section visibility toggles (with checkmarks), **Map network drive…**, and **Settings** (`home.rs`, `home_page.rs`, `sidebar.rs`, `sidebar/menu.rs`, `sidebar/actions.rs`).
- **Turkish (`tr`) localization** — registered Turkish (`Türkçe`) language entry and translations across all 10 locale YAML files (`2,005 / 2,225` keys; `220` newly added `v0.15.0` keys currently fall back to English).
- **Turkish menu access keys** — resolved menu access key collisions and updated `access_tests`.
- **Auto-updates disabled by default** — `update_auto: false` so upstream updates do not silently overwrite fork builds.
- **Narrow split-pane UI fixes** — prevented overflow and clipping in narrow split-pane windows (`top_bar.rs`, `status_chip.rs`, `list.rs`).
- **Window bounds safeguard** — ignored degenerate saved window bounds on save and restore (`window_place.rs`, `session_save.rs`).
- **Short date format adjustment** — dropped the trailing dot in yearless short date patterns (`shell.rs`).
- **Fork maintenance tooling** — `scripts/update-local.ps1` (in-place updater preserving `%APPDATA%\Arke`), `scripts/verify-fork-patches.py` (patch, locale, and `.gitignore` `*.pfx` warning checks), and `*.pfx` in `.gitignore`.

## Download & Update

Download `arke-windows-x64.zip` from [`latest-fork`](https://github.com/mertkarakol/Arke/releases/tag/latest-fork) and extract it. It contains:

- `arke.exe` — portable Windows x64 executable (unsigned in `0.15.0-fork.2`)
- `update-local.ps1` — in-place updater (verifies SHA-256, backs up previous `arke.exe` to `.bak`, clears the download mark, keeps `%APPDATA%\Arke` settings/tabs/workspaces intact)
- `arke.exe.sha256` — SHA-256 checksum

You can run `arke.exe` directly, or update an existing installation in place:

```powershell
.\update-local.ps1 -InstallDir "$env:LOCALAPPDATA\Arke" -Relaunch
```

## Windows SmartScreen Note

This build (`0.15.0-fork.2`) is **unsigned** (upstream official releases are also unsigned). On first launch, Windows SmartScreen may prompt. You can:

- Right-click `arke.exe` → **Properties** → check **Unblock** (or click **More info** → **Run anyway**), or
- Run `update-local.ps1` (removes the download mark automatically).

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
| **Release** | [`latest-fork` — `0.15.0-fork.2` (Windows x64, pre-release)](https://github.com/mertkarakol/Arke/releases/tag/latest-fork) |
| **Temel alınan upstream sürüm** | [`Koimsurai/Arke` `v0.15.0`](https://github.com/Koimsurai/Arke/releases/tag/v0.15.0) |
| **Derleme commit'i** | [`b5cdc6e5`](https://github.com/mertkarakol/Arke/tree/b5cdc6e53a51cd4a5163f2e94e3f5983d364abe6) (`my-patches`) |
| **SHA-256 (`arke.exe`)** | `e1ac5f154be9e728404d9f9f213dad0c11fbc299e79b4d8b5444f087915f9ae3` |
| **İmza** | İmzasız (yerelde imzalama şifresi olmadan derlendi) |
| **Doğrulama** | `verify-fork-patches.py` (OK), `access_tests` (18/18 geçti), `home` testleri (106/106 geçti), Giriş sağ tık menüsü UI testleri (2/2 geçti) |

## Bu Fork'ta Orijinal Arke'ye Ek Olarak Neler Var?

Orijinal `Koimsurai/Arke` `v0.15.0` sürümüne ek olarak bu fork şunları içerir:

- **Giriş (Home) boş alan sağ tık menüsü (`0.15.0-fork.2`)** — Giriş ekranının boş alanına sağ tıklandığında ("Bu Bilgisayar" mantığıyla) Arke tasarımına uygun **Yenile** (`F5`), onay işaretli bölüm göster/gizle seçenekleri, **Ağ sürücüsüne bağlan…** ve **Ayarlar** menüsü açılır (`home.rs`, `home_page.rs`, `sidebar.rs`, `sidebar/menu.rs`, `sidebar/actions.rs`).
- **Türkçe (`tr`) dil desteği** — Türkçe (`Türkçe`) dil kaydı ve 10 yerelleştirme YAML dosyasındaki çeviriler (`2.005 / 2.225` anahtar; `v0.15.0` ile yeni gelen `220` anahtar şimdilik İngilizce olarak gösterilir).
- **Türkçe menü erişim tuşları** — menü erişim tuşu çakışmaları giderildi ve `access_tests` güncellendi.
- **Otomatik güncelleme varsayılan olarak kapalı** — fork derlemelerinin upstream sürümleri tarafından sessizce ezilmemesi için `update_auto: false`.
- **Dar bölünmüş pencere (split-pane) UI düzeltmeleri** — dar pencerelerde taşma ve kırpılma sorunları giderildi (`top_bar.rs`, `status_chip.rs`, `list.rs`).
- **Pencere boyutu/konumu koruması** — bozuk/sıfırlanmış pencere sınırlarının kaydedilmesi ve geri yüklenmesi engellendi (`window_place.rs`, `session_save.rs`).
- **Kısa tarih biçimi düzeltmesi** — yıl içermeyen kısa tarih biçimlerinin sonundaki nokta kaldırıldı (`shell.rs`).
- **Fork bakım araçları** — `%APPDATA%\Arke` ayarlarını koruyarak güncelleme yapan `scripts/update-local.ps1`, yama/çeviri ve `.gitignore` `*.pfx` öneri kontrolü yapan `scripts/verify-fork-patches.py` ile `.gitignore` içine `*.pfx` kuralı.

## İndirme ve Güncelleme

[`latest-fork`](https://github.com/mertkarakol/Arke/releases/tag/latest-fork) sayfasından `arke-windows-x64.zip` paketini indirip çıkartın. Paket içeriği:

- `arke.exe` — taşınabilir (portable) Windows x64 uygulaması (`0.15.0-fork.2` imzasız)
- `update-local.ps1` — yerinde güncelleyici (SHA-256 doğrular, önceki `arke.exe` dosyasını `.bak` olarak yedekler, indirme engelini kaldırır, `%APPDATA%\Arke` altındaki ayar/sekme/çalışma alanlarını korur)
- `arke.exe.sha256` — SHA-256 doğrulama özeti

`arke.exe` dosyasını doğrudan çalıştırabilir ya da mevcut kurulumu ayarlarınızı kaybetmeden güncelleyebilirsiniz:

```powershell
.\update-local.ps1 -InstallDir "$env:LOCALAPPDATA\Arke" -Relaunch
```

## Windows SmartScreen Notu

Bu derleme (`0.15.0-fork.2`) **imzasızdır** (orijinal Arke sürümleri de imzasızdır). İlk çalıştırmada SmartScreen uyarısı çıkabilir:

- `arke.exe` → Sağ tık → **Özellikler** → **Engellemeyi kaldır** işaretleyebilir (veya **Ek bilgi** → **Yine de çalıştır** diyebilirsiniz), ya da
- `update-local.ps1` çalıştırabilirsiniz (indirme işaretini otomatik kaldırır).
