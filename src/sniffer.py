from scapy.all import sniff, IP, TCP, UDP


def paket_isle(paket):
    if IP not in paket:
        return

    kaynak_ip = paket[IP].src
    hedef_ip = paket[IP].dst

    if TCP in paket:
        print(f"TCP  {kaynak_ip}:{paket[TCP].sport} -> {hedef_ip}:{paket[TCP].dport}")
    elif UDP in paket:
        print(f"UDP  {kaynak_ip}:{paket[UDP].sport} -> {hedef_ip}:{paket[UDP].dport}")


sniff(count=20, prn=paket_isle)