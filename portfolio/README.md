# Antonio Bento da Costa Neto

**Analista de Redes e Infraestrutura · Suporte N2 · Telecomunicações**  
Fortaleza, CE · [LinkedIn](https://www.linkedin.com/in/bntv/) · [GitHub](https://github.com/profbn)

Trabalho com incidentes de conectividade em redes IP e ambientes de distribuição de TV. Na MAXITV, acompanho a disponibilidade de links de fibra óptica, valido mudanças de infraestrutura e apoio equipes de campo. Na SONDA, atuei no suporte N2 a redes corporativas com roteamento dinâmico, switching, NAT e VPN.

Também sou professor de Informática. Uso laboratórios para ensinar a investigar falhas, testar hipóteses e explicar o resultado para quem abriu o chamado.

## Laboratório N2 • A VPN conecta, mas uma filial fica inacessível

**Cenário simulado** — Após a criação de uma rede local de laboratório, um usuário perde acesso a `10.20.30.42`. O destino `10.20.31.42` continua funcionando pelo mesmo túnel. O que diferencia os dois caminhos?

| Prefixo | Saída | Função |
|---|---|---|
| `0.0.0.0/0` | WAN | Rota padrão |
| `10.20.0.0/16` | VPN | Filiais |
| `10.20.30.0/24` | LAB | Rede local sobreposta |

**Diagnóstico.** Os dois endereços pertencem ao /16. Apenas o primeiro também pertence ao /24. Dentro da mesma tabela, a rota mais específica vence. O tráfego para a primeira filial segue para o laboratório antes de chegar ao túnel.

**Como verificar no Linux.** Em um ambiente com essa topologia, compare a interface e o próximo salto retornados pelos dois comandos.

```bash
ip route get 10.20.30.42
ip route get 10.20.31.42
```

**Correção simulada.** Após reservar um bloco livre no cenário, o laboratório migra para `172.20.30.0/24`. A rota sobreposta é retirada. Para validar a mudança, verifico as duas filiais, a rota padrão e o novo destino local.

| Destino de teste | Antes | Depois |
|---|---|---|
| 10.20.30.42 | LAB | VPN |
| 10.20.31.42 | VPN | VPN |
| 192.0.2.8 | WAN | WAN |
| 172.20.30.42 | — | LAB |

[**Abrir o simulador em Python**](./rotas.py) · Baixe o arquivo e execute `python3 rotas.py`. O programa confere sete decisões de roteamento em memória, sem alterar a rede do computador. Ele testa a seleção de rotas. Em produção, ainda seria preciso validar o caminho de retorno e o acesso à aplicação com o usuário.

## Projetos selecionados

| Projeto | O que explorar |
|---|---|
| [Infraestrutura WordPress com Docker](https://github.com/profbn/WP/tree/main) | Integração entre aplicação e MariaDB, administração com phpMyAdmin e automação com WP-CLI. |
| [Tema institucional para EEEPs](https://github.com/profbn/eeep-tema) | Recursos de alto contraste e ajuste do tamanho do texto para leitores com diferentes necessidades. |
| [Laboratórios de HTML e CSS](https://github.com/profbn/html_css) | Documentação para estudantes organizada em 20 semanas, com exercícios e projeto final. |

## Formação e certificações

- Tecnólogo em Redes de Computadores e bacharel em Sistemas de Informação.
- Especializações em Segurança de Redes de Computadores e Arquitetura e Projetos de Cloud Computing.
- ITIL Foundation Certificate in IT Service Management e EXIN Information Security Foundation (ISO/IEC 27001).

[Conversar pelo LinkedIn](https://www.linkedin.com/in/bntv/)
