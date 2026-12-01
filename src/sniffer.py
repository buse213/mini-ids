from scapy.all import sniff


def paket_isle(paket):
    print(paket.summary())


sniff(count=10, prn=paket_isle)