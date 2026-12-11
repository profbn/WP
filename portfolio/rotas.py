"""Simula a escolha de rotas com prefixos distintos. Uso: python3 rotas.py"""
from ipaddress import ip_address, ip_network


def selecionar(destino, tabela):
    ip = ip_address(destino)
    candidatas = [rede for rede in tabela if ip in rede]
    if not candidatas:
        return "sem rota"
    melhor = max(candidatas, key=lambda rede: rede.prefixlen)
    return tabela[melhor]


def testar(tabela, esperado):
    for destino, saida in esperado.items():
        resultado = selecionar(destino, tabela)
        print(f"{destino:16} -> {resultado}")
        if resultado != saida:
            raise RuntimeError(f"Esperado {saida} para {destino}")


if __name__ == "__main__":
    rotas = {ip_network("0.0.0.0/0"): "WAN",
             ip_network("10.20.0.0/16"): "VPN",
             ip_network("10.20.30.0/24"): "LAB"}
    print("Antes")
    testar(rotas, {"10.20.30.42": "LAB", "10.20.31.42": "VPN",
                   "192.0.2.8": "WAN"})
    # A rede do laboratório foi migrada para outro prefixo.
    del rotas[ip_network("10.20.30.0/24")]
    rotas[ip_network("172.20.30.0/24")] = "LAB"
    print("Depois")
    testar(rotas, {"10.20.30.42": "VPN", "10.20.31.42": "VPN",
                   "192.0.2.8": "WAN", "172.20.30.42": "LAB"})
