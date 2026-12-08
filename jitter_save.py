import csv
import time
import numpy as np
from pymavlink import mavutil
BAGLANTI = "udp:127.0.0.1:14550"
def attitude_kayit(iha,yazici,baslangic):
    while time.monotonic()-baslangic < 60:
        msg = iha.recv_match(type="ATTITUDE", blocking=True, timeout=1)
        if msg is not None:
            yazici.writerow([time.monotonic()])

def jitter(jitter_save):
    zaman = np.loadtxt(jitter_save, skiprows=1)
    fark_ms = np.diff(zaman)*1000
    print("Gecikme degerlerinin ortalamasi: " ,np.mean(fark_ms)) 
    print("Gecikme degerlerinin standart sapmasi: " ,np.std(fark_ms))
    print("Maksimum gecikme: " ,np.max(fark_ms))
def main():
    iha = mavutil.mavlink_connection(BAGLANTI)
    iha.wait_heartbeat()
    print("Baglandi: sistem", iha.target_system)
    with open("attitude_save.csv", mode="w", newline="") as dosya:
        yazici = csv.writer(dosya)
        yazici.writerow(["timestamp"])
        baslangic = time.monotonic()
        attitude_kayit(iha,yazici,baslangic)
    print("Kayit Tamamlandi.")   
    jitter("attitude_save.csv") 
if __name__ == "__main__":
    main()

     