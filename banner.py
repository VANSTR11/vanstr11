import os

# Warna
R = '\033[91m'  # Merah
G = '\033[92m'  # Hijau
Y = '\033[93m'  # Kuning
B = '\033[94m'  # Biru
W = '\033[97m'  # Putih
N = '\033[0m'   # Reset

def banner():
    os.system('clear')
    print(f"""{R}
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⣤⣤⣤⣤⣤⣤⣤⣤⣄⡀⠀⠀⠀⠀⠀⠀⠀⠀ 
⠀⠀⠀⠀⠀⠀⠀⢰⣿⣿⣿⣷⠀⠀⠀⠀⠀⠀⠀  {G}╔═╗{W}MARLBORO FILTER{G}═╗
⠀⠀⠀⠀⠀⠀⠀⣾⣿⣿⣧⠀⠀⠀⠀⠀⠀  {G}║ {W}BATTERY {G}████████║
⠀⠀⠀⠀⠀⠀⢀⣿⣿⡀⠀⠀⠀⠀⠀  {G}╚════════════════╝
⠀⠀⠀⠀⠀⠀⢸⣿⣿⣿⣿⡇⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠈⣿⣿⠁⠀⠀⠀⠀⠀  {W}▓▓▓▓{Y}▓▓▓▓{W}▓▓▓▓{Y}▓▓▓▓
⠀⠀⠀⠀⠀⠀⠀⠙⢿⣿⣿⣿⣿⡿⠋⠀⠀⠀⠀⠀⠀  {W}▓▓▓▓{Y}▓▓▓▓{W}▓▓▓▓{Y}▓▓▓▓
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠛⠻⠿⠿⠛⠋⠁⠀⠀⠀⠀⠀⠀⠀⠀  {W}▓▓▓▓{Y}▓▓{W}▓▓▓▓{Y}▓▓▓▓
{R}▔▔▔▔▔▔▔▔▔▔▔▔▔
""")
    # GANTI NAMA_LU JADI NAMA ASLI LU
    os.system('figlet -f big "VANSTR"') 
    print(f"{R}▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁")
    print(f"{B}         • RIAU• salam satu • tembilahan •{N}")
    print(f"{R}▔▔▔▔▔{N}\n")

if __name__ == "__main__":
    banner()
