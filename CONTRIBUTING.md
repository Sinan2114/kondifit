# KondiFit’e katkı

Kullanım kılavuzunu daha erişilebilir hâle getirmeye ve uygulama metinlerini çevirmeye yardımcı olabilirsin. [Açık görevler](https://github.com/Sinan2114/kondifit/issues) arasından birini seç.

## Kişi başına bir açık görev

1. Görevin yorumlarını ve bağlı PR’ları kontrol et. Birisi çalışıyorsa başka bir görev seç.
2. Başlamadan önce görev başlığına hangi değişikliği yapacağını yaz. Görevi üstlendiğin onaylanınca çalışmaya başla.
3. Her görev için tek bir PR aç. İlk görevin tamamlanınca başka bir görev seçebilirsin. Devam edemeyeceksen başlığa haber ver ki başka biri üstlenebilsin.

## Değişikliğini gönder

Depoyu hesabına kopyala (Fork), bir dal aç ve değişikliğini yap. `main` dalına PR açarken görev numarasını ve nasıl denediğini yaz. Kişisel sağlık verilerini paylaşma.

- **Kılavuz** için sayfa metinlerini `src/pages/` altında, etkileşimleri `assets/site.js` dosyasında düzenle. Sayfa metnini değiştirdiysen `python3 src/build.py` ile HTML’yi yeniden üret. Kılavuzu klavye ve telefon genişliğinde de dene.
- **Çeviri** için görevde belirtilen CSV dosyasının yalnızca hedef dil sütununu doldur. `%@` gibi yer tutucuları koru.

## English

Choose an [open issue](https://github.com/Sinan2114/kondifit/issues). Please take **one open task at a time**. Check existing comments and linked pull requests, then comment on the issue with your intended change. Wait for confirmation before starting. If you need to step away, let us know so someone else can take over.

Fork the repository and open one pull request per task against `main`. Link the issue and explain how you tested the change. Use sample data only. For translations, edit only the target language column and preserve placeholders such as `%@`. For guide text, edit `src/pages/` and run `python3 src/build.py`. For guide interactions, edit `assets/site.js` and check keyboard access and a narrow screen.
