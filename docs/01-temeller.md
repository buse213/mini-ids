# Aşama 1 – Temeller (1–2 hafta)

## Öğrenilecek Konular

| Gün | Konu | Bilmen gereken |
|-----|------|----------------|
| 1 | OSI & TCP/IP modeli | Katmanlar, her katmanda hangi protokol var |
| 2 | IP adresleme | IPv4, subnet mask, CIDR (/24), özel IP aralıkları |
| 3 | Port & TCP/UDP | TCP vs UDP farkı, yaygın portlar (22, 53, 80, 443) |
| 4 | TCP el sıkışması | SYN → SYN-ACK → ACK, bayraklar (FIN, RST) |
| 5 | ARP & DNS | IP→MAC çözümleme, alan adı çözümleme |
| 6–7 | Wireshark | Alıştırmalar (aşağıda) |

**Kaynaklar:** Cisco NetAcad "Networking Basics" (ücretsiz), Professor Messer Network+ videoları (YouTube), Wireshark resmi dokümanı.

## Wireshark Alıştırmaları

[Wireshark](https://www.wireshark.org/download.html)'ı kur, Wi-Fi arayüzünde yakalamayı başlat.

1. **TCP el sıkışması:** Filtre `tcp.flags.syn == 1`. Bir siteye gir, SYN / SYN-ACK / ACK üçlüsünü bul.
2. **DNS:** Filtre `dns`. Tarayıcıda yeni bir site aç, sorguyu ve cevaptaki IP'yi bul.
3. **ARP:** Filtre `arp`. "Who has 192.168.1.1?" isteğini ve cevabındaki MAC adresini bul.
4. **HTTP vs HTTPS:** `http` ile şifresiz trafikte içeriği gör; `tls` ile neden göremediğini açıkla.
5. **Ping:** Terminalde `ping 8.8.8.8`, filtre `icmp`. Echo request/reply çiftlerini incele.

## Kendini Test Et

- 192.168.1.0/24 ağında kaç kullanılabilir IP var?
- Port taraması Wireshark'ta nasıl görünür?
- ARP neden kimlik doğrulama yapmaz ve bu hangi saldırıya yol açar?

## Notlarım

<!-- Öğrendiklerini buraya yaz -->