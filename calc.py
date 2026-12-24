import ipaddress

def calcular_cidr(cidr_input: str) -> None:
    try:
        # ip_interface permite ingresar una IP de host con su prefijo (ej. 192.168.1.15/24)
        interfaz = ipaddress.ip_interface(cidr_input.strip())
        red = interfaz.network
    except ValueError as e:
        print(f"Error: '{cidr_input}' no es una dirección CIDR válida ({e}).")
        return

    print("\n--- Resultados CIDR ---")
    print(f"IP ingresada       : {interfaz.ip}")
    print(f"Versión            : IPv{red.version}")
    print(f"Dirección de red   : {red.network_address}/{red.prefixlen}")
    print(f"Máscara de subred  : {red.netmask}")
    print(f"Máscara wildcard   : {red.hostmask}")

    if red.version == 4:
        print(f"Broadcast          : {red.broadcast_address}")

        # Cálculo de hosts utilizables considerando /31 (RFC 3021) y /32
        if red.prefixlen == 32:
            hosts_utiles = 1
            rango = f"{red.network_address} (host único)"
        elif red.prefixlen == 31:
            hosts_utiles = 2
            rango = f"{red.network_address} - {red.broadcast_address} (enlace punto a punto)"
        else:
            hosts_utiles = red.num_addresses - 2
            rango = f"{red.network_address + 1} - {red.broadcast_address - 1}"

        print(f"Rango utilizable   : {rango}")
        print(f"Total direcciones  : {red.num_addresses:,}")
        print(f"Hosts utilizables  : {hosts_utiles:,}")
    else:
        print(f"Última dirección   : {red.broadcast_address}")
        print(f"Total direcciones  : {red.num_addresses:,}")

    tipo = "Privada" if red.is_private else "Pública"
    print(f"Tipo de red        : {tipo}")
    print("-----------------------\n")


if __name__ == "__main__":
    print("Calculadora CIDR (escribe 'salir' para terminar)")
    while True:
        entrada = input("Ingresa una dirección CIDR (ej. 192.168.10.5/24): ")
        if entrada.lower() in ("salir", "exit", "q"):
            break
        calcular_cidr(entrada)
