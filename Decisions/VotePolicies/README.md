# Trusted vote policies / Yetkili oy kayıtları

This directory is intentionally empty of live voting policies. The example below is not a voter registry. / Bu dizinde gerçek oy politikası yoktur. Örnek, yetki kaydı değildir.

1. An authorized registrar records the proposal PR, frozen SHA, eligible accounts, and opening time on trusted `main` in `<DECISION-ID>.json`. Do this before accepting votes; do not take the roster from the proposal branch. Confirm the separate Council authorization for every roster entry. / Yetkili kayıt sorumlusu PR’ı, dondurulmuş metni, yetkili hesapları ve açılış zamanını oy başlamadan ana dala kaydeder; oy verilen daldan üye listesi alınmaz.
2. Each member reviews the exact commit from their own account. Optional explicit abstention or withdrawal is an exact GitHub review comment: `ABSTAIN <DECISION-ID> <SHA>` or `WITHDRAW <DECISION-ID> <SHA>`. / Üye kendi hesabıyla oy verir. Açık çekimserlik veya geri çekme, belirtilen biçimde inceleme yorumudur.
3. From **Actions → Verify GitHub Council votes → Run workflow**, use the default branch and the decision ID. Review the result and retain the workflow run link and the verified review links in the single decision record. The workflow only reads. / Actions’tan ana dalı ve karar numarasını seç. Çalıştırma bağlantısı ve doğrulanan oy bağlantıları tek karar kaydına alınır. Araç sadece okur.
4. Keep the PR open while checking. If head, policy, membership, or votes change before acting, verify again. A successful check is a snapshot of GitHub-recorded votes, not a legal signature, a grant of authority, or automatic publication. / İşlemden önce metin, yetki, kural veya oy değişirse yeniden doğrula. Başarılı kontrol anlık kanıttır; hukuki imza, yetki veya otomatik yayın değildir.
5. This checker does not validate the exceptional member-signed vote commit. If that route has separately been adopted, handle it through its explicit manual verification process; do not mark it as having passed this checker. / İmzalı ayrı oy commit’i bu otomatik kontrolün parçası değildir. Usul ayrıca kabul edildiyse kendi doğrulaması yapılır.

Synthetic example / Temsili örnek:

```json
{
  "schema": 1,
  "decision_id": "COUNCIL-EXAMPLE",
  "pull_request": 25,
  "proposal_sha": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
  "threshold": "unanimous",
  "opens_at": "2026-12-20T10:00:00Z",
  "voters": [{"id": 101, "login": "example-alice"}]
}
```
