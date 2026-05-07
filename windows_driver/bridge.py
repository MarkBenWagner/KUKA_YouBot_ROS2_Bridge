import socket
import youbotpython
import time

# 1. A robot OBJEKTUM létrehozása (példányosítás)
# A konfig fájlt valószínűleg itt, a "születésnél" kéri a robot
try:
    bot = youbotpython.youbot("config/youBotArmConfig_fromKeisler.config", True)
    print("Robot objektum sikeresen létrehozva virtuális módban.")
except Exception as e:
    print(f"Hiba a létrehozásnál: {e}")
    # Ha nem találja a fájlt, ellenőrizd az útvonalat!
    exit()

# Most már hívhatod az indítást
bot.start_thread_and_init()
print("Vezérlő szál elindítva.")

# Kalibrálás (érdemes lefuttatni az elején)
bot.calibrate()
time.sleep(2)

# 3. Hálózat beállítása
UDP_IP = "0.0.0.0"
UDP_PORT = 5005
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind((UDP_IP, UDP_PORT))

print(f"Windows híd aktív: {UDP_IP}:{UDP_PORT}")

try:
    while True:
        data, addr = sock.recvfrom(1024)
        msg = data.decode()
        angles = [float(x) for x in msg.split(",")]
        
        # A mozgatást is a konkrét 'bot' objektumon hívjuk meg!
        bot.joint_position(angles, 0.0)
        
        print(f"Robot mozgatása ide: {angles}")
except Exception as e:
    print(f"Hiba a ciklusban: {e}")
finally:
    bot.stop_thread(True)
    sock.close()