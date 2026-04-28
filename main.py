import socket
import json
import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime

COMMON_PORTS = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    143: "IMAP",
    443: "HTTPS",
    3306: "MySQL",
    8080: "HTTP-ALT"
}

print("""
==================================
   PY PORT SCANNER v1.0
   Educational Cyber Tool
==================================
""")


def scan_port(ip, port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5)
        result = sock.connect_ex((ip, port))
        sock.close()

        if result == 0:
            return port, COMMON_PORTS.get(port, "UNKNOWN")
    except:
        pass
    return None


def scan_target(ip, start_port, end_port):
    open_ports = []

    print(f"\n[+] Escaneando {ip}")
    print(f"[+] Rango: {start_port}-{end_port}")
    print(f"[+] Inicio: {datetime.now()}\n")

    with ThreadPoolExecutor(max_workers=100) as executor:
        results = executor.map(
            lambda p: scan_port(ip, p),
            range(start_port, end_port + 1)
        )

        for r in results:
            if r:
                port, service = r
                print(f"[ABIERTO] {port} -> {service}")
                open_ports.append({"port": port, "service": service})

    return open_ports


def risk_level(count):
    if count == 0:
        return "BAJO"
    elif count <= 5:
        return "MEDIO"
    else:
        return "ALTO"


def save_txt(ip, open_ports, start, end):
    filename = f"scan_{ip.replace('.', '_')}.txt"

    with open(filename, "w") as f:
        f.write("NETWORK SCANNER REPORT\n")
        f.write("======================\n")
        f.write(f"IP: {ip}\n")
        f.write(f"Rango: {start}-{end}\n")
        f.write(f"Fecha: {datetime.now()}\n\n")

        if open_ports:
            for p in open_ports:
                f.write(f"{p['port']} - {p['service']}\n")
        else:
            f.write("No open ports found\n")

        f.write(f"\nRisk: {risk_level(len(open_ports))}\n")

    print(f"\n[+] TXT guardado: {filename}")


def save_json(ip, open_ports, start, end):
    data = {
        "ip": ip,
        "range": f"{start}-{end}",
        "date": str(datetime.now()),
        "open_ports": open_ports,
        "risk": risk_level(len(open_ports))
    }

    filename = f"scan_{ip.replace('.', '_')}.json"

    with open(filename, "w") as f:
        json.dump(data, f, indent=4)

    print(f"[+] JSON guardado: {filename}")


def summary(open_ports):
    print("\n======================")
    print(f"Puertos abiertos: {len(open_ports)}")
    print(f"Nivel de riesgo: {risk_level(len(open_ports))}")
    print("======================\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Python Port Scanner")

    parser.add_argument("ip", help="IP o dominio objetivo")
    parser.add_argument("--start", type=int, default=1)
    parser.add_argument("--end", type=int, default=1024)

    args = parser.parse_args()

    results = scan_target(args.ip, args.start, args.end)

    save_txt(args.ip, results, args.start, args.end)
    save_json(args.ip, results, args.start, args.end)

    summary(results)

    print("[+] Escaneo terminado")