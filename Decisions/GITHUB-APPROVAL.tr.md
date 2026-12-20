# GitHub hesabıyla Konsey onayı

**Durum:** İş akışı önerisidir. Üyenin oyunu belirli bir metin sürümüne bağlar; üyelik veya yetki vermez, hukuki elektronik imza iddiası taşımaz. Önceki kararlar değiştirilmez.

## Oy verme

1. Karar için bir GitHub değişiklik talebi (PR) açılır. Oy başlamadan karar numarası, kapsam, dondurulmuş metnin commit kimliği, oy kullanmaya yetkili GitHub hesapları (kullanıcı adı ve sayısal hesap kimliği) ve karar eşiği kayda alınır. GitHub hesabı tek başına yetki vermez; üyelik ve yetki ayrıca doğrulanır. Oy birliği gereken kararda her yetkili üye açıkça olumlu oy vermelidir.
2. Üye kendi hesabıyla, dondurulmuş önerinin **Files changed → Review changes** bölümünden **Approve** (onay) veya **Request changes** (bu sürüme onay yok) seçer ve karar numarasını belirtir. Çekimserlik açıkça kaydedilir; sessizlik oy değildir. Yapay zekâ, bot, başka bir kişi veya ortak hesap insan adına oy kullanamaz.
3. Karar dosyasına yapıştırılan yazıyı değil, GitHub’daki gerçek incelemeyi kontrol et. İnceleyen hesabın kalıcı kimliği yetkili hesapla, incelemenin `commit_id` alanı dondurulmuş metinle eşleşmeli. Oy geri çekilmiş veya geçersiz kılınmış olmamalı. Oy bağlantısını, inceleme kimliğini, durumunu ve tarihini kaydet. Yorum, emoji, birleştirme veya test başarısı onay değildir. Metin değişirse yeni oy gerekir; oy kanıtını ayrı kayda alarak dondurulmuş metni değiştirme. Çelişen veya belirsiz oy varsa saymadan önce hesap sahibinden netleştirme iste.

### Oy verecek kişi PR’ı açmışsa

GitHub, PR sahibinin kendi PR’ını onaylamasına izin vermez. Öneriyi oy kullanmayan, ayrı ve yetkili bir hesap açabilir. Bu mümkün değilse ve **Konseyin yürürlükteki oylama kuralı açıkça izin veriyorsa**, üye ayrı bir oy commit’ini kendi hesabıyla ve kendi anahtarıyla imzalar. `Votes/<karar-no>/<github-kullanıcı-adı>.md` dosyasında karar numarası, dondurulmuş metnin commit kimliği ve açık oy bulunur. İmzanın üyeye önceden ve bağımsız olarak bağlanan anahtara ait olduğunu doğrula ve oy commit’ini karara bağla. GitHub’ın servis anahtarıyla oluşturduğu `web-flow` imzası veya başka birinin adına yaptığı commit bu alternatif için yeterli değildir. Bu yöntem, GitHub’ın zorunlu PR incelemesinin yerine geçmez ve dal korumasını atlatmaz; şart sağlanamıyorsa karar bekler.

## Tek karar kaydı

`Decisions/` altında her karar için tek kayıt tutulur. Dondurulmuş metin bağlantısı, karar eşiği, paylaşımı uygun hesap bilgileri, oy kanıtı bağlantıları ve sonuç yazılır. [Kanıt şablonunu](GITHUB-VOTE-EVIDENCE.md) kullan. Gerçek kanıt doğrulanmadan kaydı kapatma. E-posta, anahtar, özel yetki belgeleri ve kurul içi yazışmaları yayımlama; gereken özel kanıtı sadece yetkili kişilere aç. Önceki bir sohbet onayını geriye dönük GitHub oyu gibi gösterme.

### Doğrulama iş akışı

Salt okunur [oy doğrulayıcısı ve politika kurulumu](VotePolicies/README.md), ana dalda önceden kayda alınan kararın GitHub oylarını kontrol eder. İmza atmaz, yetkileri değiştirmez, yayın yapmaz.

Kaynaklar: [PR inceleme](https://docs.github.com/en/pull-requests/how-tos/review-pull-requests/reviewing-proposed-changes-in-a-pull-request) · [İnceleme API’si](https://docs.github.com/en/rest/pulls/reviews) · [Commit imza doğrulaması](https://docs.github.com/en/authentication/managing-commit-signature-verification/about-commit-signature-verification).
